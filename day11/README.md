# Day 11 – Student Performance Prediction API

## Project Overview
This project deploys a Machine Learning regression model using FastAPI. It predicts students' mathematics marks based on their reading and writing scores.

The trained Polynomial Regression model is saved using Joblib and served through a REST API.

## Technologies Used
- Python
- Pandas
- Scikit-learn
- FastAPI
- Pydantic
- Uvicorn
- Joblib

## Machine Learning Model
- Algorithm: Polynomial Regression
- Polynomial degree: 2
- Preprocessing: StandardScaler
- Pipeline: StandardScaler + PolynomialFeatures + LinearRegression

## Dataset
- Dataset: StudentsPerformance.csv
- Input features: Reading Score and Writing Score
- Target: Mathematics Score
- Training records: 800
- Testing records: 200

## Model Performance

| Metric | Result |
|---|---:|
| MAE | 7.32 |
| MSE | 75.90 |
| RMSE | 8.71 |
| R-squared | 0.69 |

## Model Saving
The trained model is saved as:

`model.joblib`

Joblib is used to save and load the trained machine learning pipeline.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API status |
| POST | `/predict` | Predict mathematics marks |

## Sample Input

```json
{
  "reading_score": 80,
  "writing_score": 85
}
```

## Sample Response

```json
{
  "predicted_math_score": 75.5,
  "model_version": "1.0.0",
  "model_r2_score": 0.69
}
```

The predicted score is an example. The actual response is calculated by the trained model.

## Input Validation
Pydantic validates the input:
- Reading score must be between 0 and 100.
- Writing score must be between 0 and 100.
- Missing or invalid values return a validation error.

## How to Run

1. Install the required libraries:

   `python -m pip install -r requirements.txt`

2. Train and save the model:

   `python train_model.py`

3. Start the FastAPI server:

   `python -m uvicorn main:app --reload`

4. Open Swagger UI:

   `http://127.0.0.1:8000/docs`

## Key Concepts Learned
- K-Means clustering and the elbow method (theory)
- Feature scaling using StandardScaler
- Scikit-learn Pipeline
- Saving and loading models using Joblib
- FastAPI application development
- Pydantic input validation
- POST prediction endpoint
- Basic model versioning
- Testing APIs using Swagger UI

## Conclusion
This project demonstrates how to deploy a trained machine learning model as a REST API using FastAPI. Users can submit reading and writing scores and receive predicted mathematics marks in JSON format.