import pandas as pd
import joblib
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder


# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

DATASET = BASE_DIR / "datasets" / "network_data.csv"

MODEL_DIR = BASE_DIR / "models"

MODEL_DIR.mkdir(exist_ok=True)


# Paths
MODEL_PATH = MODEL_DIR / "classifier.pkl"
ENCODER_PATH = MODEL_DIR / "label_encoder.pkl"


print("Loading dataset...")

df = pd.read_csv(DATASET)

df = df.dropna()


# Encode input text columns

feature_encoder = LabelEncoder()

for column in df.select_dtypes(include=["object"]).columns:

    if column != "attack_type":

        df[column] = feature_encoder.fit_transform(
            df[column]
        )


# Split features and target

X = df.drop(
    "attack_type",
    axis=1
)

y = df["attack_type"]


# Encode attack names

label_encoder = LabelEncoder()

y = label_encoder.fit_transform(y)


# Save label names

joblib.dump(
    label_encoder,
    ENCODER_PATH
)


# Train-test split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


print("Training model...")


model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)


model.fit(
    X_train,
    y_train
)


accuracy = model.score(
    X_test,
    y_test
)


print(
    "Model Accuracy:",
    accuracy
)


# Save model

joblib.dump(
    model,
    MODEL_PATH
)


print("✅ Classifier saved")
print(MODEL_PATH)

print("✅ Label encoder saved")
print(ENCODER_PATH)