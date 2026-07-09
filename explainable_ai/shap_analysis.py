import shap
import joblib
import numpy as np
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "classifier.pkl"


model = joblib.load(
    MODEL_PATH
)



def explain_prediction(features):

    data = np.array(
        features
    ).reshape(1, -1)


    explainer = shap.TreeExplainer(
        model
    )


    shap_values = explainer.shap_values(
        data
    )


    print("SHAP shape:", np.array(shap_values).shape)



    # Convert SHAP output to feature importance

    shap_array = np.array(
        shap_values
    )


    if shap_array.ndim == 3:

        # New SHAP format:
        # (samples, features, classes)

        values = np.mean(
            np.abs(shap_array[0]),
            axis=1
        )


    elif shap_array.ndim == 2:

        # Binary/single output

        values = np.abs(
            shap_array[0]
        )


    elif isinstance(shap_values, list):

        values = np.abs(
            shap_values[0][0]
        )


    else:

        values = np.abs(
            shap_array
        )



    feature_names = [

        "Duration",

        "Packet Count",

        "Byte Count",

        "Failed Login",

        "Port"

    ]



    explanation = []


    for name, value in zip(
        feature_names,
        values
    ):

        explanation.append(
            {
                "feature": name,

                "impact": round(
                    float(value),
                    4
                )
            }
        )



    explanation.sort(
        key=lambda x:x["impact"],
        reverse=True
    )


    return explanation[:3]




if __name__ == "__main__":


    result = explain_prediction(
        [
            40,
            9000,
            2000000,
            100,
            23
        ]
    )


    print("\n🤖 AI Explanation")
    print("----------------")


    for item in result:

        print(
            item["feature"],
            "→",
            item["impact"]
        )