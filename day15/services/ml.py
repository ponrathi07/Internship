
import joblib
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "model.joblib"

model = joblib.load(MODEL_PATH)


def predict_math_score(reading_score, writing_score):
    input_data = pd.DataFrame(
        [[reading_score, writing_score]],
        columns=["reading score", "writing score"]
    )

    prediction = model.predict(input_data)[0]

    return {
        "reading_score": reading_score,
        "writing_score": writing_score,
        "predicted_math_score": round(float(prediction), 2)
    }
