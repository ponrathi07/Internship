# Day 9 – Student Pass Predictor

## Project Description

Student Pass Predictor is a Machine Learning classification project that predicts whether a student will Pass or Fail based on their reading and writing marks.

This project uses three classification algorithms and compares their performance using different evaluation metrics.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn

## Dataset

Students Performance in Exams dataset.

Dataset file: `StudentsPerformance.csv`

Source: https://www.kaggle.com/datasets/spscientist/students-performance-in-exams

## Pass and Fail Conditions

- Pass: Mathematics score is 40 or above.
- Fail: Mathematics score is below 40.
- Input features: Reading score and Writing score.
- Target: Pass or Fail.

## Machine Learning Algorithms

1. Logistic Regression
2. Decision Tree Classifier
3. Random Forest Classifier

## Model Evaluation Results

| Model | Accuracy | Precision | Recall | F1-score |
|---|---:|---:|---:|---:|
| Logistic Regression | 0.965 | 0.970 | 0.995 | 0.982 |
| Decision Tree | 0.950 | 0.964 | 0.984 | 0.974 |
| Random Forest | 0.960 | 0.965 | 0.995 | 0.979 |

## Best Model

Logistic Regression was selected as the best model because it achieved the highest F1-score of 0.982.

## Cross-Validation Results

| Model | Average Accuracy |
|---|---:|
| Logistic Regression | 0.972 |
| Decision Tree | 0.952 |
| Random Forest | 0.966 |

## Hyperparameter Tuning

GridSearchCV was used to find the best Decision Tree parameters.

- Best max_depth: 3
- Best min_samples_split: 2
- Best cross-validation F1-score: 0.984

## Confusion Matrix

The confusion matrix of the best model is saved as:

`outputs/confusion_matrix.png`

The model correctly classified 193 out of 200 test records. However, it identified only 2 out of 8 actual Fail students, showing that Fail prediction needs improvement.

## How to Run

1. Install the required libraries:

   `python -m pip install -r requirements.txt`

2. Run the program:

   `python main.py`

## Project Structure

```text
day9/
│
├── main.py
├── requirements.txt
├── README.md
└── outputs/
    └── confusion_matrix.png
```

## Conclusion

This project demonstrates how Logistic Regression, Decision Tree and Random Forest can be used for student Pass/Fail classification. Logistic Regression achieved the highest F1-score among the three models tested. The results also highlight the importance of evaluating imbalanced datasets using precision, recall and F1-score rather than accuracy alone.