
import pandas as pd
import re
import string

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report
)

# Step 1: Load dataset
df = pd.read_csv(
    "dataset/spam.tsv",
    sep="\t",
    header=None,
    names=["label", "message"]
)

# Step 2: Text cleaning
def clean_text(text):
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    text = re.sub(r"\s+", " ", text).strip()
    return text

df["clean_message"] = df["message"].apply(clean_text)

# Step 3: Select features and target
X = df["clean_message"]
y = df["label"].map({"ham": 0, "spam": 1})

# Step 4: Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training records:", len(X_train))
print("Testing records:", len(X_test))

# Step 5: Create Naive Bayes Pipeline
nb_model = Pipeline([
    ("tfidf", TfidfVectorizer(stop_words="english")),
    ("classifier", MultinomialNB())
])

# Step 6: Train Naive Bayes
nb_model.fit(X_train, y_train)
import joblib

# Save the trained Naive Bayes model
joblib.dump(nb_model, "model.joblib")

print("\nNaive Bayes model saved successfully!")

# Step 7: Predict using Naive Bayes
nb_pred = nb_model.predict(X_test)

# Step 8: Create Logistic Regression Pipeline
lr_model = Pipeline([
    ("tfidf", TfidfVectorizer(stop_words="english")),
    ("classifier", LogisticRegression(max_iter=1000))
])

# Step 9: Train Logistic Regression
lr_model.fit(X_train, y_train)

# Step 10: Predict using Logistic Regression
lr_pred = lr_model.predict(X_test)

# Step 11: Evaluate models
models = {
    "Naive Bayes": nb_pred,
    "Logistic Regression": lr_pred
}

print("\nTEXT CLASSIFICATION RESULTS")

for name, predictions in models.items():
    print("\nModel:", name)
    print("Accuracy:", round(accuracy_score(y_test, predictions), 4))
    print("Precision:", round(precision_score(y_test, predictions), 4))
    print("Recall:", round(recall_score(y_test, predictions), 4))
    print("F1-score:", round(f1_score(y_test, predictions), 4))

# Step 12: Classification report
print("\nNAIVE BAYES CLASSIFICATION REPORT")
print(classification_report(
    y_test,
    nb_pred,
    target_names=["Ham", "Spam"]
))

print("TEXT CLASSIFICATION COMPLETED")
