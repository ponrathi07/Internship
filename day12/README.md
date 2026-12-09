# Day 12 – SpamShield: SMS Spam Detection System

## Project Overview
SpamShield is a machine learning-based SMS spam detection system. It uses Natural Language Processing (NLP), TF-IDF vectorization, and the Naive Bayes algorithm to identify whether a text message is Spam or Ham (Normal).

The trained model is deployed using FastAPI to classify messages through a REST API.

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Natural Language Processing (NLP)
- TF-IDF Vectorizer
- Multinomial Naive Bayes
- Logistic Regression
- FastAPI
- Uvicorn
- Joblib

## Dataset
**Dataset:** UCI SMS Spam Collection

- Total messages: 5,572
- Ham messages: 4,825
- Spam messages: 747
- Training records: 4,457
- Testing records: 1,115

Dataset source: https://archive.ics.uci.edu/dataset/228/sms+spam+collection

## Project Workflow
1. Load the SMS dataset.
2. Clean text by converting it to lowercase and removing punctuation.
3. Split the dataset into training and testing records.
4. Convert text into numerical features using TF-IDF.
5. Train Naive Bayes and Logistic Regression models.
6. Evaluate models using accuracy, precision, recall, and F1-score.
7. Save the Naive Bayes model using Joblib.
8. Deploy the model using FastAPI.

## Model Performance

| Metric | Naive Bayes | Logistic Regression |
|---|---:|---:|
| Accuracy | 96.32% | 96.50% |
| Precision | 100% | 100% |
| Recall | 72.48% | 73.83% |
| F1-score | 84.05% | 84.94% |

The Naive Bayes model was selected for deployment as required by the project task.

## API Details

**API Framework:** FastAPI

**Endpoint:** POST `/classify-text`

**Input Example:**
```json
{
  "message": "Congratulations! You won a free prize. Click here now!"
}
```

**Expected Output:**
```json
{
  "prediction": "spam"
}
```

The API also returns the spam probability and model version.

## API Testing
Tested using FastAPI Swagger UI.

- Spam message – Correctly classified as Spam.
- Normal message – Correctly classified as Ham.

Swagger URL: http://127.0.0.1:8000/docs

## Project Structure
```text
day12/
│
├── dataset/
│   └── spam.tsv
│
├── train_model.py
├── main.py
├── model.joblib
├── requirements.txt
└── README.md
```

## How to Run

**1. Install dependencies**
```bash
pip install -r requirements.txt
```

**2. Train the model**
```bash
python train_model.py
```

**3. Start the FastAPI server**
```bash
python -m uvicorn main:app --reload
```

**4. Open Swagger UI**
```text
http://127.0.0.1:8000/docs
```

## Result
Successfully developed and deployed an SMS Spam Detection System using NLP, TF-IDF, and Naive Bayes. The model achieved 96.32% accuracy and correctly classified the two test messages through the FastAPI endpoint.

## Learning Outcomes
- Learned basic NLP and text preprocessing.
- Understood tokenization and TF-IDF.
- Implemented Naive Bayes and Logistic Regression.
- Evaluated text classification models.
- Deployed a machine learning model using FastAPI.