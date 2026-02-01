from fastapi import FastAPI, HTTPException
from app.models import AnalyzeRequest, SentimentResponse, EntitiesResponse, LanguageResponse
from app.nlp_service import nlp_engine

app = FastAPI(
    title="Smart NLP Analyzer",
    description="A powerful API for text analysis using spaCy and TextBlob.",
    version="1.0.0"
)

@app.get("/")
def read_root():
    return {"message": "Welcome to Smart NLP Analyzer API. Visit /docs for Swagger UI."}

@app.post("/analyze/sentiment", response_model=SentimentResponse)
def analyze_sentiment(request: AnalyzeRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty.")
    return nlp_engine.analyze_sentiment(request.text)

@app.post("/analyze/entities", response_model=EntitiesResponse)
def extract_entities(request: AnalyzeRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty.")
    return nlp_engine.extract_entities(request.text)

@app.post("/analyze/language", response_model=LanguageResponse)
def detect_language(request: AnalyzeRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty.")
    return nlp_engine.detect_language(request.text)
