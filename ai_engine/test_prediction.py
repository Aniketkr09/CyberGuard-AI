import joblib
import numpy as np
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_DIR = BASE_DIR / "models"


# Load models

classifier = joblib.load(
    MODEL_DIR / "classifier.pkl"
)

anomaly_model = joblib.load(
    MODEL_DIR / "anomaly_model.pkl"
)

scaler = joblib.load(
    MODEL_DIR / "scaler.pkl"
)

label_encoder = joblib.load(
    MODEL_DIR / "label_encoder.pkl"
)



def predict_threat(features):

    data = np.array(
        features
    ).reshape(1, -1)


    scaled_data = scaler.transform(
        data
    )


    # Anomaly detection

    anomaly = anomaly_model.predict(
        scaled_data
    )


    # Attack prediction

    attack_id = classifier.predict(
        data
    )


    attack_name = label_encoder.inverse_transform(
        attack_id
    )[0]


    confidence = max(
        classifier.predict_proba(data)[0]
    )


    if anomaly[0] == -1:

        risk = "HIGH"

    else:

        risk = "LOW"


    return {

        "Attack Type": attack_name,

        "Confidence":
        f"{confidence*100:.2f}%",

        "Risk Level": risk
    }



# Test network data

sample = [
    40,
    9000,
    2000000,
    100,
    23
]


result = predict_threat(sample)


print("\n🛡 CyberGuard AI Report")
print("-------------------------")


for key, value in result.items():

    print(
        key,
        ":",
        value
    )