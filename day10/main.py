
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.pipeline import make_pipeline
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)
# Step 1: Load the dataset
df = pd.read_csv("../day4/StudentsPerformance.csv")

print("Dataset:")
print(df.head())

# Step 2: Select Features (X) and Target (y)
X = df[["reading score", "writing score"]]
y = df["math score"]

# Step 3: Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("\nTraining records:", len(X_train))
print("Testing records:", len(X_test))

# Step 4: Create Linear Regression model
linear_model = LinearRegression()
linear_model.fit(X_train, y_train)

# Step 5: Predict using Linear Regression
linear_pred = linear_model.predict(X_test)

# Step 6: Create Polynomial Regression model
poly_model = make_pipeline(
    PolynomialFeatures(degree=2),
    LinearRegression()
)

poly_model.fit(X_train, y_train)
poly_pred = poly_model.predict(X_test)

# Step 7: Create Baseline Model
baseline_pred = np.full(len(y_test), y_train.mean())

# Step 8: Evaluate all three models
models = {
    "Linear Regression": linear_pred,
    "Polynomial Regression": poly_pred,
    "Baseline Model": baseline_pred
}

results = []

for name, predictions in models.items():

    mae = mean_absolute_error(y_test, predictions)
    mse = mean_squared_error(y_test, predictions)
    rmse = np.sqrt(mse)
    r2 = r2_score(y_test, predictions)

    results.append({
        "Model": name,
        "MAE": round(mae, 2),
        "MSE": round(mse, 2),
        "RMSE": round(rmse, 2),
        "R-squared": round(r2, 2)
    })

# Step 9: Display comparison table
comparison = pd.DataFrame(results)

print("\nREGRESSION MODEL COMPARISON")
print(comparison.to_string(index=False))

# Step 10: Display prediction results
prediction_results = pd.DataFrame({
    "Actual Marks": y_test.values,
    "Linear Prediction": np.round(linear_pred, 2),
    "Polynomial Prediction": np.round(poly_pred, 2)
})

print("\nPREDICTION RESULTS")
print(prediction_results.head(10))

# Step 11: Plot Actual vs Predicted values
plt.figure(figsize=(8, 6))

plt.scatter(
    y_test, linear_pred,
    label="Linear Regression"
)

plt.scatter(
    y_test, poly_pred,
    label="Polynomial Regression"
)

minimum = min(y_test.min(), linear_pred.min(), poly_pred.min())
maximum = max(y_test.max(), linear_pred.max(), poly_pred.max())

plt.plot(
    [minimum, maximum],
    [minimum, maximum],
    linestyle="--",
    label="Perfect Prediction"
)

plt.xlabel("Actual Mathematics Marks")
plt.ylabel("Predicted Mathematics Marks")
plt.title("Actual vs Predicted Student Marks")
plt.legend()
plt.tight_layout()

plt.savefig("outputs/prediction_plot.png")
plt.show()

# Step 12: Find the best model
best_model = comparison.loc[
    comparison["RMSE"].idxmin(), "Model"
]
print("\nBEST MODEL:", best_model)
print("The model with the lowest RMSE has the smallest prediction error.")
