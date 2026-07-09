from pathlib import Path

import joblib
import numpy as np

# Import only when needed to avoid startup failures if SHAP is unavailable
try:
    from explainable_ai.shap_analysis import explain_prediction
except ImportError:
    explain_prediction = None

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "models"

classifier = joblib.load(MODEL_DIR / "classifier.pkl")
anomaly_model = joblib.load(MODEL_DIR / "anomaly_model.pkl")
scaler = joblib.load(MODEL_DIR / "scaler.pkl")
label_encoder = joblib.load(MODEL_DIR / "label_encoder.pkl")


def detect_threat(features):
    x = np.asarray(features, dtype=float).reshape(1, -1)

    anomaly = anomaly_model.predict(scaler.transform(x))[0]
    pred = classifier.predict(x)
    attack_type = label_encoder.inverse_transform(pred)[0]

    confidence = float(classifier.predict_proba(x).max())
    risk_level = "HIGH" if anomaly == -1 else "LOW"

    explanation = []
    if explain_prediction is not None:
        try:
            explanation = explain_prediction(features)
        except Exception:
            pass

    return {
        "attack_type": attack_type,
        "confidence": f"{confidence * 100:.2f}%",
        "risk_level": risk_level,
        "explanation": explanation,
    }