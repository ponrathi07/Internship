
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import PolynomialFeatures
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score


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


# Step 4: Create and train the model
model = LinearRegression()

model.fit(X_train, y_train)


# Step 5: Predict the test data
y_pred = model.predict(X_test)
# Polynomial Regression
poly_model = make_pipeline(
    PolynomialFeatures(degree=2),
    LinearRegression()
)

poly_model.fit(X_train, y_train)

poly_pred = poly_model.predict(X_test)

poly_mae = mean_absolute_error(y_test, poly_pred)
poly_rmse = np.sqrt(mean_squared_error(y_test, poly_pred))
poly_r2 = r2_score(y_test, poly_pred)

print("\nPOLYNOMIAL REGRESSION RESULTS")
print("MAE:", round(poly_mae, 2))
print("RMSE:", round(poly_rmse, 2))
print("R-squared:", round(poly_r2, 2))


# Step 6: Calculate Linear Regression metrics
mae = mean_absolute_error(y_test, y_pred)

mse = mean_squared_error(y_test, y_pred)

rmse = np.sqrt(mse)

r2 = r2_score(y_test, y_pred)


print("\nLINEAR REGRESSION RESULTS")
print("MAE:", round(mae, 2))
print("MSE:", round(mse, 2))
print("RMSE:", round(rmse, 2))
print("R-squared:", round(r2, 2))


# Step 7: Create a baseline model
baseline_pred = np.full(len(y_test), y_train.mean())

baseline_mae = mean_absolute_error(y_test, baseline_pred)

baseline_rmse = np.sqrt(
    mean_squared_error(y_test, baseline_pred)
)

baseline_r2 = r2_score(y_test, baseline_pred)


print("\nBASELINE MODEL RESULTS")
print("MAE:", round(baseline_mae, 2))
print("RMSE:", round(baseline_rmse, 2))
print("R-squared:", round(baseline_r2, 2))


# Step 8: Compare both models
print("\nMODEL COMPARISON")

if mae < baseline_mae:
    print("Linear Regression performs better than Baseline.")
else:
    print("Baseline performs better or equally on MAE.")


# Step 9: Display actual and predicted values
results = pd.DataFrame({
    "Actual Marks": y_test.values,
    "Predicted Marks": np.round(y_pred, 2)
})

print("\nPREDICTION RESULTS")
print(results.head(10))


# Step 10: Plot Actual vs Predicted values
plt.figure(figsize=(8, 6))

plt.scatter(y_test, y_pred)

plt.xlabel("Actual Math Marks")
plt.ylabel("Predicted Math Marks")

plt.title("Actual vs Predicted Student Math Scores")

# Best prediction reference line
minimum = min(y_test.min(), y_pred.min())
maximum = max(y_test.max(), y_pred.max())

plt.plot(
    [minimum, maximum],
    [minimum, maximum],
    linestyle="--"
)

plt.tight_layout()

plt.savefig("outputs/prediction_plot.png")

plt.show()
