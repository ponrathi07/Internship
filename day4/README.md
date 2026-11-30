
# Day 4 – EduMetrics: Student Performance Data Analyzer

## Project Overview

EduMetrics is a Python-based data analysis project developed using NumPy and Pandas. It analyzes student performance data, handles missing values, calculates total and average marks, and identifies student performance patterns.

The project helps understand how Python libraries can be used to clean, process, analyze, and save datasets.

## Objectives

- Learn NumPy array operations and statistical calculations.
- Understand Pandas Series and DataFrames.
- Read and explore CSV datasets.
- Handle missing values in datasets.
- Filter, sort, and group student records.
- Generate a cleaned dataset for future use.

## Technologies Used

- Python
- NumPy
- Pandas
- CSV Dataset
- VS Code

## Project Structure

```text
day4/
│
├── StudentsPerformance.csv
├── main.py
├── requirements.txt
├── clean.csv
└── README.md
```

## Features

### 1. Dataset Loading
Loads student performance data from `StudentsPerformance.csv` using Pandas.

### 2. Data Exploration
Uses the following functions to understand the dataset:

- `head()` – Displays the first five records.
- `info()` – Displays dataset information.
- `describe()` – Displays statistical information.

### 3. Data Cleaning
- Identifies missing values using `isnull()`.
- Fills missing numerical values using the column mean.
- Fills missing categorical values using the mode.

### 4. Score Calculation
Creates two additional columns:

- `total_score` – Calculates the total marks of each student.
- `average_score` – Calculates the average marks of each student.

### 5. Data Analysis

The project answers five questions:

1. What is the average mark for each gender?
2. What is the average performance based on lunch type?
3. How does test preparation affect student performance?
4. Who are the top 10 students based on total marks?
5. How many students scored 80 or above in all three subjects?

### 6. NumPy Statistical Analysis

Calculates:

- Mean
- Median
- Standard Deviation
- Maximum Value
- Minimum Value

### 7. Cleaned Dataset Export

Saves the cleaned and processed dataset as `clean.csv` using:

```python
df.to_csv("clean.csv", index=False)
```

## Dataset

Dataset: Students Performance in Exams

Source: https://www.kaggle.com/datasets/spscientist/students-performance-in-exams

Download the dataset and place `StudentsPerformance.csv` inside the `day4` folder.

## Installation

Install the required Python libraries:

```bash
python -m pip install -r requirements.txt
```

## How to Run

1. Open the `day4` folder in VS Code.
2. Make sure `StudentsPerformance.csv` is available.
3. Open the terminal.
4. Run the following command:

```bash
python main.py
```

5. View the analysis results in the terminal.
6. Check the generated `clean.csv` file.

## Expected Output

The program displays:

- First five student records.
- Dataset information.
- Statistical summary.
- Missing value details.
- Average marks by gender and lunch type.
- Test preparation performance.
- Top 10 students.
- High-performing student count.
- NumPy statistical results.

Finally, the processed dataset is saved as `clean.csv`.

## Learning Outcomes

Through this project, I learned how to:

- Work with NumPy arrays and numerical operations.
- Use Pandas for data manipulation.
- Read and process CSV files.
- Clean missing data.
- Perform filtering, sorting, and grouping.
- Calculate statistical values.
- Export processed data into a new CSV file.

## Conclusion

EduMetrics helped me gain practical knowledge of data analysis using Python. I learned how to work with real-world datasets, clean data, perform statistical analysis, and save processed results for future use.