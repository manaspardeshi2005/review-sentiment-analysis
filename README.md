# 🧠 Review Sentiment Analysis (End-to-End ML Project)

## 📌 Overview
This project is an end-to-end machine learning system that analyzes customer reviews and predicts whether a review expresses positive or negative sentiment.  
The system is built using real-world Yelp review data and demonstrates the complete ML lifecycle from data ingestion to deployment.

---

## 🛠️ Tech Stack
- Python
- Pandas, NumPy
- Scikit-learn
- TF-IDF (Text Feature Engineering)
- SQLite
- Streamlit (Frontend UI)
- FastAPI (Backend API)
- Joblib (Model Serialization)

---

## 📂 Project Workflow
1. **Data Ingestion**  
   Parsed large JSON-based Yelp review data and stored it in a SQLite database.

2. **Exploratory Data Analysis (EDA)**  
   Analyzed rating distribution, review length, and metadata such as usefulness votes.

3. **Feature Engineering**  
   Converted review text into numerical features using TF-IDF.

4. **Model Training & Evaluation**  
   Trained Logistic Regression and Naive Bayes models and selected a balanced classifier.

5. **Deployment**  
   - Streamlit app for interactive human usage  
   - FastAPI backend for scalable system-to-system inference

---

## 🚀 How to Run the Project

### Install dependencies
```bash
pip install -r requirements.txt
