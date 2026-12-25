from pydantic import BaseModel, Field
from typing import Optional

class TextRequest(BaseModel):
    text: str = Field(..., min_length=1, example="I love this product!")

class AnalysisResponse(BaseModel):
    text: str
    language: str
    sentiment: str
    confidence: float
    error: Optional[str] = None