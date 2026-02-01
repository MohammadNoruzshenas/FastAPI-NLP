from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_read_main():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to Smart NLP Analyzer API. Visit /docs for Swagger UI."}

def test_analyze_sentiment():
    response = client.post("/analyze/sentiment", json={"text": "I love this API!"})
    assert response.status_code == 200
    data = response.json()
    assert data["label"] == "Assessment: Positive"
    assert data["polarity"] > 0

def test_extract_entities():
    response = client.post("/analyze/entities", json={"text": "Apple is looking at buying U.K. startup for $1 billion"})
    assert response.status_code == 200
    data = response.json()
    assert "entities" in data
    # Check if at least one entity is found (Apple or U.K. or money)
    assert len(data["entities"]) > 0

def test_detect_language():
    response = client.post("/analyze/language", json={"text": "Bonjour tout le monde"})
    assert response.status_code == 200
    # TextBlob's detect_language connects to Google Translate API which may fail or be rate-limited.
    # We accept 'unknown' as a valid fallback.
    assert response.json()["language"] in ["fr", "unknown"]
