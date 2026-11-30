
import numpy as np
import pandas as pd

df = pd.read_csv("StudentsPerformance.csv")
print("STUDENT PERFORMANCE DATA ANALYSIS")
print("----------------------------------")
print("\nFirst Five Records:")
print(df.head())

print("\nDataset Information:")
df.info()
print("\nStatistical Summary:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())
numeric_columns = [
    "math score",
    "reading score",
    "writing score"
]

for column in numeric_columns:
    df[column] = df[column].fillna(df[column].mean())

categorical_columns = [
    "gender",
    "race/ethnicity",
    "parental level of education",
    "lunch",
    "test preparation course"
]

for column in categorical_columns:
    df[column] = df[column].fillna(
        df[column].mode()[0]
    )

df["total_score"] = df[numeric_columns].sum(axis=1)

df["average_score"] = np.round(
    df[numeric_columns].mean(axis=1), 2
)

print("\n1. Average Marks by Gender:")
print(df.groupby("gender")[numeric_columns].mean())

print("\n2. Average Marks by Lunch Type:")
print(df.groupby("lunch")[numeric_columns].mean())

print("\n3. Performance by Test Preparation:")
print(df.groupby("test preparation course")[
    numeric_columns
].mean())

print(
    df.sort_values(
        "total_score", ascending=False
    )[["gender", "total_score", "average_score"]].head(10)
)

print("\n5. Students Scoring 80+ in All Subjects:")
high_performers = df[
    (df["math score"] >= 80) &
    (df["reading score"] >= 80) &
    (df["writing score"] >= 80)
]

print("Number of high-performing students:", len(high_performers))

print("\nNUMPY STATISTICS")
print("Mean:", np.mean(df["average_score"]))
print("Median:", np.median(df["average_score"]))
print("Standard Deviation:", np.std(df["average_score"]))
print("Highest Average:", np.max(df["average_score"]))
print("Lowest Average:", np.min(df["average_score"]))

df.to_csv("clean.csv", index=False)

print("\nCleaned dataset saved as clean.csv")
