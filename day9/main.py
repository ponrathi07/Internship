
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

# Step 1: Load the dataset
df = pd.read_csv("../day4/StudentsPerformance.csv")

print("Dataset:")
print(df.head())

# Step 2: Create Pass/Fail target
df["result"] = np.where(df["math score"] >= 40, 1, 0)

# Step 3: Select Features and Target
X = df[["reading score", "writing score"]]
y = df["result"]

# Step 4: Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print("\nTraining records:", len(X_train))
print("Testing records:", len(X_test))

# Step 5: Create three classification models
models = {
    "Logistic Regression": make_pipeline(
        StandardScaler(),
        LogisticRegression(max_iter=1000)
    ),
    "Decision Tree": DecisionTreeClassifier(random_state=42),
    "Random Forest": RandomForestClassifier(
        n_estimators=100, random_state=42
    )
}

# Step 6: Train and evaluate the models
results = []
trained_models = {}

for name, model in models.items():
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred, zero_division=0)
    recall = recall_score(y_test, y_pred, zero_division=0)
    f1 = f1_score(y_test, y_pred, zero_division=0)

    results.append({
        "Model": name,
        "Accuracy": round(accuracy, 3),
        "Precision": round(precision, 3),
        "Recall": round(recall, 3),
        "F1-score": round(f1, 3)
    })

    trained_models[name] = model

# Step 7: Display comparison table
comparison = pd.DataFrame(results)

print("\nCLASSIFICATION MODEL COMPARISON")
print(comparison.to_string(index=False))

# Step 8: Select the best model using F1-score
best_name = comparison.loc[
    comparison["F1-score"].idxmax(), "Model"
]

best_model = trained_models[best_name]
best_pred = best_model.predict(X_test)

print("\nBEST MODEL:", best_name)

# Step 9: Display classification report
print("\nCLASSIFICATION REPORT")
print(classification_report(
    y_test, best_pred,
    target_names=["Fail", "Pass"],
    zero_division=0
))

# Step 10: Create confusion matrix
cm = confusion_matrix(y_test, best_pred)

plt.figure(figsize=(6, 5))
sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=["Fail", "Pass"],
    yticklabels=["Fail", "Pass"]
)
plt.xlabel("Predicted Result")
plt.ylabel("Actual Result")
plt.title("Best Model Confusion Matrix")
plt.tight_layout()
plt.savefig("outputs/confusion_matrix.png")
plt.show()

# Step 11: Perform cross-validation
print("\nCROSS VALIDATION RESULTS")

for name, model in models.items():
    scores = cross_val_score(
        model, X_train, y_train, cv=5, scoring="accuracy"
    )
    print(name, "Average Accuracy:", round(scores.mean(), 3))

# Step 12: Hyperparameter tuning using GridSearchCV
print("\nGRID SEARCH RESULTS")

parameter_grid = {
    "max_depth": [3, 5, 10, None],
    "min_samples_split": [2, 5, 10]
}

grid = GridSearchCV(
    DecisionTreeClassifier(random_state=42),
    parameter_grid,
    cv=5,
    scoring="f1",
    n_jobs=-1
)

grid.fit(X_train, y_train)

print("Best Parameters:", grid.best_params_)
print("Best Cross-validation F1-score:", round(grid.best_score_, 3))

# Step 13: Three-line model explanation
print("\nMODEL SELECTION EXPLANATION")
print("1. The best model is selected using the highest F1-score.")
print("2. F1-score balances precision and recall.")
print("3. The confusion matrix shows its correct and incorrect predictions.")
