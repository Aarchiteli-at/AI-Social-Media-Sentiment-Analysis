# ✈️ AI Social Media Sentiment Analysis

## Project Overview

This project is an end-to-end Machine Learning and Natural Language Processing (NLP) application that analyzes airline-related tweets and predicts whether the sentiment is **Positive**, **Negative**, or **Neutral**.

The project includes data preprocessing, feature engineering using TF-IDF, model comparison, and deployment through a Streamlit web application.

---

## Objectives

- Analyze airline tweets from Twitter.
- Clean and preprocess textual data.
- Convert text into numerical features using TF-IDF.
- Train multiple machine learning models.
- Compare model performance.
- Build a web application for real-time sentiment prediction.

---

## Dataset

**Dataset:** Twitter US Airline Sentiment Dataset

The dataset contains tweets related to major US airlines and includes three sentiment classes:

- 😊 Positive
- 😐 Neutral
- 😠 Negative

### Dataset Columns

- tweet_id
- airline
- airline_sentiment
- text
- tweet_created
- tweet_location
- user_timezone

---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- NLTK
- Joblib
- Streamlit
- Git
- GitHub
- Jupyter Notebook
- VS Code

---

## Project Structure

```text
AI-Social-Media-Sentiment-Analysis
│
├── app
│   └── app.py
│
├── data
│   ├── raw
│   └── processed
│
├── notebooks
│   ├── 01_data_exploration.ipynb
│   ├── 02_text_preprocessing.ipynb
│   ├── 03_feature_engineering.ipynb
│   └── 04_model_building.ipynb
│
├── saved_models
│   ├── logistic_model.pkl
│   ├── svm_model.pkl
│   ├── tfidf_vectorizer.pkl
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Workflow

1. Data Collection
2. Data Exploration
3. Text Preprocessing
4. Feature Engineering (TF-IDF)
5. Train-Test Split
6. Model Building
7. Model Evaluation
8. Model Comparison
9. Save Best Model
10. Streamlit Deployment

---

## Machine Learning Models

The following models were trained and compared:

| Model | Accuracy |
|-------|----------|
| Logistic Regression | 75.96% |
| Naive Bayes | 72.23% |
| **Linear SVM** | **78.35%** |

The Linear SVM model achieved the highest accuracy and was selected as the final model.

---

## 🌐 Streamlit Web Application

The Streamlit application allows users to enter airline-related text and receive a predicted sentiment in real time.

Features:

- User-friendly interface
- Real-time prediction
- Positive, Negative and Neutral classification
- Uses the trained Linear SVM model

---

##  Installation

Clone the repository:

```bash
git clone https://github.com/Aarchiteli-at/AI-Social-Media-Sentiment-Analysis.git
```

Move into the project folder:

```bash
cd AI-Social-Media-Sentiment-Analysis
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app/app.py
```

---

## 📸 Screenshots

### Home Page

![Home Page](screenshots/home.png)

### Positive Prediction

![Positive Prediction](screenshots/positive.png)

### Negative Prediction

![Negative Prediction](screenshots/negative.png)

### Neutral Prediction

![Neutral Prediction](screenshots/neutral.png)

---

## Future Improvements

- Improve Neutral sentiment detection.
- Experiment with BERT and transformer models.
- Deploy the application online.
- Add confidence scores.
- Support multiple languages.

---

## Author

**Aarchi Teli**

M.Sc. Integrated Data Science  
Goa University

GitHub:
https://github.com/Aarchiteli-at

---

## Acknowledgements

- Twitter US Airline Sentiment Dataset
- Scikit-learn
- Streamlit
- NLTK

---

## License

This project is developed for educational and academic purposes.