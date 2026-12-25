from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
import joblib
import numpy as np
from pathlib import Path

from .utils import clean_text
from .schemas import TextRequest, AnalysisResponse

# -------------------------------------------------
# Load models once at startup
# -------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent
MODELS_DIR = BASE_DIR / "model"
FRONTEND_DIR = BASE_DIR / "frontend"

try:
    lang_pipe = joblib.load(MODELS_DIR / "language_model.pkl")
    sent_pipe = joblib.load(MODELS_DIR / "sentiment_model.pkl")
    print("Models loaded successfully")
except Exception as e:
    print(f"Failed to load models: {e}")
    lang_pipe = sent_pipe = None

# -------------------------------------------------
# FastAPI app
# -------------------------------------------------
app = FastAPI(
    title="Multilingual Language + Sentiment Analyzer",
    description="Detect language and sentiment of text in 20+ languages",
    version="1.0.0"
)

# Allow frontend to call the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve static files (HTML, CSS, JS)
app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")


@app.get("/")
def home():
    return FileResponse(FRONTEND_DIR / "index.html")


@app.post("/analyze", response_model=AnalysisResponse)
def analyze(request: TextRequest):
    if lang_pipe is None or sent_pipe is None:
        raise HTTPException(status_code=500, detail="Models not loaded")

    cleaned = clean_text(request.text)
    if not cleaned:
        return AnalysisResponse(
            text=request.text,
            language="",
            sentiment="",
            confidence=0.0,
            error="Empty text after cleaning"
        )

    try:
        # Language detection
        lang = lang_pipe.predict([cleaned])[0]

        # Sentiment prediction
        probs = sent_pipe.predict_proba([cleaned])[0]
        idx = int(np.argmax(probs))
        sentiment = sent_pipe.classes_[idx]
        confidence = round(float(probs[idx]) * 100, 1)

        return AnalysisResponse(
            text=request.text,
            language=lang.upper(),
            sentiment=sentiment,
            confidence=confidence
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/health")
def health():
    return {
        "status": "ok",
        "models_loaded": lang_pipe is not None and sent_pipe is not None
    }