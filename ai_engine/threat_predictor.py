import joblib
import numpy as np


classifier = joblib.load(
    "../models/classifier.pkl"
)


anomaly_model = joblib.load(
    "../models/anomaly_model.pkl"
)


scaler = joblib.load(
    "../models/scaler.pkl"
)



def predict_threat(data):


    data = np.array(
        data
    ).reshape(1,-1)


    scaled_data = scaler.transform(
        data
    )


    anomaly = anomaly_model.predict(
        scaled_data
    )


    attack = classifier.predict(
        data
    )


    probability = max(
        classifier.predict_proba(data)[0]
    )


    if anomaly[0] == -1:

        risk = "HIGH"

    else:

        risk = "LOW"



    return {

        "attack_type":
            attack[0],

        "confidence":
            round(probability*100,2),

        "risk":
            risk
    }



# Example

sample = [
    10,20,30,40,50
]


print(
    predict_threat(sample)
)