import pandas as pd
import joblib
from pathlib import Path

from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler


# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent


DATASET = BASE_DIR / "datasets" / "network_data.csv"

MODEL_DIR = BASE_DIR / "models"


print("Loading dataset...")


df = pd.read_csv(DATASET)


df = df.dropna()


# Remove target column

if "attack_type" in df.columns:
    df = df.drop(
        "attack_type",
        axis=1
    )


# Convert text data

for column in df.select_dtypes(include=["object"]).columns:

    df[column] = df[column].astype("category").cat.codes



# Scale data

scaler = StandardScaler()

X = scaler.fit_transform(df)



print("Training anomaly detection model...")


model = IsolationForest(

    n_estimators=200,

    contamination=0.05,

    random_state=42
)



model.fit(X)



# Create models folder

MODEL_DIR.mkdir(
    exist_ok=True
)



# Save model

joblib.dump(
    model,
    MODEL_DIR / "anomaly_model.pkl"
)


joblib.dump(
    scaler,
    MODEL_DIR / "scaler.pkl"
)



print("✅ Anomaly model saved successfully")

print(
    MODEL_DIR / "anomaly_model.pkl"
)

print(
    MODEL_DIR / "scaler.pkl"
)