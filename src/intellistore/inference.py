
from pathlib import Path
import joblib
import pandas as pd
from functools import lru_cache


# Resolve the project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Trained SVM model location
MODEL_PATH = PROJECT_ROOT / "intellistore_svm.pkl"


@lru_cache(maxsize=1)
def load_model():
    """Load the trained IntelliStore SVM pipeline."""

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"IntelliStore model not found at: {MODEL_PATH}"
        )

    return joblib.load(MODEL_PATH)


def predict_spoilage(fruit, temperature, humidity, co2, days):
    """
    Predict food spoilage using environmental storage conditions.

    Returns:
        Dictionary containing prediction and confidence.
    """

    model = load_model()

    input_data = pd.DataFrame([{
        "Fruit": str(fruit).strip().title(),
        "Temp": float(temperature),
        "Humidity": float(humidity),
        "CO2": float(co2),
        "Days": float(days)
    }])

    prediction = int(model.predict(input_data)[0])

    probabilities = model.predict_proba(input_data)[0]

    class_index = list(model.classes_).index(prediction)
    confidence = float(probabilities[class_index])

    spoiled_index = list(model.classes_).index(1)
    spoiled_probability = float(probabilities[spoiled_index])

    return {
        "prediction": (
            "Spoiled" if prediction == 1 else "Not Spoiled"
        ),
        "prediction_code": prediction,
        "confidence": round(confidence * 100, 2),
        "spoiled_probability": round(
            spoiled_probability * 100, 2
        )
    }

