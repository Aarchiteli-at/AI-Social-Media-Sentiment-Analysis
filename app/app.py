import streamlit as st
import joblib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Load model
model = joblib.load(BASE_DIR / "saved_models" / "svm_model.pkl")

# Load vectorizer
tfidf = joblib.load(BASE_DIR / "saved_models" / "tfidf_vectorizer.pkl")

# Title
st.title("✈️ Airline Sentiment Analysis")

st.write("Enter a tweet below to predict its sentiment.")

# User input
user_input = st.text_area("Enter Tweet")

# Prediction
if st.button("Predict Sentiment"):

    if user_input.strip() == "":
        st.warning("Please enter some text.")
    else:
        transformed = tfidf.transform([user_input])
        prediction = model.predict(transformed)[0]

        if prediction == "positive":
            st.success("😊 Positive")

        elif prediction == "negative":
            st.error("😠 Negative")

        else:
            st.info("😐 Neutral")