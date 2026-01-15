from fastapi import FastAPI
from pydantic import BaseModel
import joblib

app = FastAPI(title="Review Sentiment API")

tfidf = joblib.load("model/tfidf_vectorizer.pkl")
model = joblib.load("model/sentiment_model.pkl")

def predict_sentiment(review, threshold=0.5):
    X = tfidf.transform([review])
    probs = model.predict_proba(X)[0]

    prob_negative = probs[0]
    prob_positive = probs[1]

    if prob_positive >= threshold:
        return "Positive", prob_positive
    else:
        return "Negative", prob_negative

class ReviewRequest(BaseModel):
    review: str

@app.post("/predict")
def predict(request: ReviewRequest):
    label, confidence = predict_sentiment(request.review)

    return {
        "sentiment": label,
        "confidence": round(confidence, 3)
    }

@app.get("/health")
def health():
    return {"status": "ok"}
