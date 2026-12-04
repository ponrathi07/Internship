# Day 8 – Student Performance Predictor

## Project Description
Student Performance Predictor is a Machine Learning project that predicts students' mathematics marks using their reading and writing marks.

The project uses Linear Regression and Polynomial Regression to predict student scores and compares their performance with a Baseline Model.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn

## Dataset
Students Performance in Exams dataset.

Dataset file: `StudentsPerformance.csv`

Source: https://www.kaggle.com/datasets/spscientist/students-performance-in-exams

## Features
- Load and analyze student data.
- Select input features and target values.
- Split data into training and testing sets.
- Train a Linear Regression model.
- Train a Polynomial Regression model.
- Calculate MAE, MSE, RMSE, and R-squared.
- Compare model performance with a Baseline Model.
- Display actual and predicted marks.
- Generate an Actual vs Predicted plot.

## Model Performance

Linear Regression results:
- MAE: 7.35
- MSE: 77.24
- RMSE: 8.79
- R-squared: 0.68

Baseline Model results:
- MAE: 12.34
- RMSE: 15.73
- R-squared: -0.02

Linear Regression performs better than the Baseline Model based on MAE.

*Note: Polynomial Regression results can be added after running the updated program.*

## How to Run

1. Install the required libraries:

   `python -m pip install -r requirements.txt`

2. Run the program:

   `python main.py`

## Output
The program displays model evaluation metrics, compares the models, and saves the prediction graph in the `outputs` folder.

## Project Structure

```text
day8/
│
├── main.py
├── requirements.txt
├── README.md
└── outputs/
    └── prediction_plot.png
```