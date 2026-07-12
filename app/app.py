import streamlit as st
import joblib

# Load model
model = joblib.load(
    r"C:\Users\aarch\Documents\GitHub\AI-Social-Media-Sentiment-Analysis\saved_models\svm_model.pkl"
)

# Load vectorizer
tfidf = joblib.load(
    r"C:\Users\aarch\Documents\GitHub\AI-Social-Media-Sentiment-Analysis\saved_models\tfidf_vectorizer.pkl"
)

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