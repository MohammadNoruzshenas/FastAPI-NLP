import spacy
from textblob import TextBlob
from app import models

class NLPService:
    def __init__(self):
        # Optimized load: load spaCy model only once
        try:
            self.nlp = spacy.load("en_core_web_sm")
        except OSError:
            print("Downloading language model for the first time...")
            from spacy.cli import download
            download("en_core_web_sm")
            self.nlp = spacy.load("en_core_web_sm")

    def analyze_sentiment(self, text: str) -> models.SentimentResponse:
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
        subjectivity = blob.sentiment.subjectivity
        
        if polarity > 0.1:
            label = "Assessment: Positive"
        elif polarity < -0.1:
            label = "Assessment: Negative"
        else:
            label = "Assessment: Neutral"
            
        return models.SentimentResponse(
            polarity=polarity,
            subjectivity=subjectivity,
            label=label
        )

    def extract_entities(self, text: str) -> models.EntitiesResponse:
        doc = self.nlp(text)
        entities = []
        for ent in doc.ents:
            entities.append(models.EntityResponse(
                text=ent.text,
                label=ent.label_,
                explanation=spacy.explain(ent.label_)
            ))
        return models.EntitiesResponse(entities=entities)

    def detect_language(self, text: str) -> models.LanguageResponse:
        from langdetect import detect, LangDetectException
        try:
            lang_code = detect(text)
        except LangDetectException:
             # Short text or failure to detect
            lang_code = "unknown"
            
        return models.LanguageResponse(language=lang_code)

# Singleton instance to avoid reloading models on every request
nlp_engine = NLPService()
