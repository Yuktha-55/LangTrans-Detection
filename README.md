# Multilingual Language and Sentiment Analyzer

This web app accepts a piece of text and uses two pre-trained scikit-learn models to identify its language and classify its sentiment. The API description advertises language detection for 20+ languages. Sentiment labels are determined by the sentiment model.

This project detects language; it does **not** translate text.

## Features

- Detects the language of submitted text.
- Predicts sentiment and returns a confidence percentage for that sentiment prediction.
- Provides a browser interface and a REST API.
- Cleans text before prediction by normalizing Unicode, removing URLs and HTML-like tags, and collapsing repeated whitespace. The original text is returned in the API response.

## Frontend

The frontend is the browser-based interface in `frontend/`:

- `index.html` contains the text area, Analyze button, and result fields.
- `style.css` provides the dark, responsive layout and sentiment badge styles.
- `script.js` sends the text to the backend's `POST /analyze` endpoint and displays the response or an error.

FastAPI serves the page at `/` and these frontend files under `/static`. You can use the interface by opening the app's local URL in a browser; no separate frontend server is required.

## Run locally on Windows

Open PowerShell in the project folder and run:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload --port 8080
```

Then open <http://127.0.0.1:8080>. The commands use the virtual environment's Python directly, so activation is optional. If port 8080 is already in use, change `8080` to another available port.

## API

### `POST /analyze`

Send JSON containing a non-empty `text` value:

```json
{
  "text": "I love this product!"
}
```

The response contains the original text, the predicted language (uppercased), the sentiment label, the sentiment confidence percentage (0–100), and an optional error message:

```json
{
  "text": "I love this product!",
  "language": "<detected language>",
  "sentiment": "<predicted sentiment>",
  "confidence": 0.0,
  "error": null
}
```

If the text contains only content removed during cleaning, the response includes an error message instead of predictions. Invalid request data, unavailable models, or prediction failures can produce an HTTP error.

### Other endpoints

- `GET /` — serves the web interface.
- `GET /health` — reports API status and whether both models loaded.
- `GET /docs` — opens FastAPI's interactive API documentation.

## Project structure

```text
app/
  main.py       FastAPI app, model loading, and API endpoints
  schemas.py    Request and response data models
  utils.py      Text cleaning
frontend/
  index.html    Page structure
  style.css     Page styling
  script.js     API request and results display
model/
  *.pkl         Pre-trained language and sentiment models
  *.ipynb       Model notebooks
requirements.txt
```

## Dependencies

The Python dependencies are listed in `requirements.txt`: FastAPI and Uvicorn for the web app, plus Joblib, NumPy, and scikit-learn for loading and using the models.
