import streamlit as st
import joblib

st.title("Review Sentiment Analyzer")

user_review = st.text_area("Enter a review", height=150)
predict_button = st.button("Predict sentiment")

@st.cache_resource
def load_model():
    tfidf = joblib.load("model/tfidf_vectorizer.pkl")
    model = joblib.load("model/sentiment_model.pkl")
    return tfidf, model

tfidf, model = load_model()

def predict_sentiment(review, threshold=0.5):
    X = tfidf.transform([review])
    probs = model.predict_proba(X)[0]

    prob_negative = probs[0]
    prob_positive = probs[1]

    if prob_positive >= threshold:
        return "Positive", prob_positive
    else:
        return "Negative", prob_negative

if predict_button:
    if user_review.strip() == "":
        st.warning("Please enter a review.")
    else:
        label, confidence = predict_sentiment(user_review)

        st.subheader(f"Prediction: {label}")
        st.write(f"Confidence: {confidence:.2f}")
