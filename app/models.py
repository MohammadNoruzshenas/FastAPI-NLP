from pydantic import BaseModel
from typing import List, Dict, Union

class AnalyzeRequest(BaseModel):
    text: str

class SentimentResponse(BaseModel):
    polarity: float
    subjectivity: float
    label: str  # positive, negative, neutral

class EntityResponse(BaseModel):
    text: str
    label: str
    explanation: str = None  # Optional: Description of the label (PERSON, ORG, etc.)

class EntitiesResponse(BaseModel):
    entities: List[EntityResponse]

class LanguageResponse(BaseModel):
    language: str
    confidence: float = 0.0 # TextBlob's detect_language doesn't provide confidence, but we'll include structure for future

class SummaryResponse(BaseModel):
    summary: str
