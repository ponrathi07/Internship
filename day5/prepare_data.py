
import pandas as pd

df = pd.read_csv("clean.csv")

# Add student_id only if it does not exist
if "student_id" not in df.columns:
    df.insert(0, "student_id", range(1, len(df) + 1))

# Add dept only if it does not exist
if "dept" not in df.columns:
    departments = ["CSE", "AIDS", "ECE"]

    df["dept"] = [
        departments[i % len(departments)]
        for i in range(len(df))
    ]

# Save the updated dataset
df.to_csv("clean.csv", index=False)

print("Updated Student Dataset:")
print(df.head())
