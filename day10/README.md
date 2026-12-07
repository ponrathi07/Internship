# Day 10 – Student Performance Predictor (Regression)

## Project Overview
This project predicts students' mathematics marks using their reading and writing scores. It uses Linear Regression and Polynomial Regression to compare prediction performance.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn

## Dataset
- Dataset: StudentsPerformance.csv
- Total records: 1000
- Training records: 800
- Testing records: 200

## Features and Target
- Input features (X): Reading Score, Writing Score
- Target (y): Mathematics Score

## Machine Learning Models
1. Linear Regression
2. Polynomial Regression (Degree 2)
3. Mean Baseline Model

## Model Performance

| Model | MAE | MSE | RMSE | R-squared |
|---|---:|---:|---:|---:|
| Linear Regression | 7.35 | 77.24 | 8.79 | 0.68 |
| Polynomial Regression | 7.32 | 75.90 | 8.71 | 0.69 |
| Baseline Model | 12.34 | 247.48 | 15.73 | -0.02 |

## Best Model
Polynomial Regression achieved the best results:
- MAE: 7.32
- RMSE: 8.71
- R-squared: 0.69

It performed slightly better than Linear Regression and clearly better than the Mean Baseline Model.

## Visualization
The project generates an Actual vs Predicted graph and saves it in:

`outputs/prediction_plot.png`

## How to Run

1. Install the required libraries:

   `pip install -r requirements.txt`

2. Run the Python program:

   `python main.py`

## Key Concepts Learned
- Features and target variables
- Train-test splitting
- Linear Regression
- Polynomial Regression
- Model prediction using fit() and predict()
- MAE, MSE, RMSE and R-squared
- Comparing a machine learning model with a baseline model
- Actual vs Predicted visualization

## Conclusion
This project compares three regression approaches to predict students' mathematics marks. Polynomial Regression achieved the lowest RMSE of 8.71 and was selected as the best-performing model in this experiment.