import torch
import torch.nn as nn
import numpy as np



class AutoEncoder(nn.Module):

    def __init__(self,input_size):

        super().__init__()

        self.encoder = nn.Sequential(
            nn.Linear(input_size,64),
            nn.ReLU(),
            nn.Linear(64,32),
            nn.ReLU(),
            nn.Linear(32,16)
        )


        self.decoder = nn.Sequential(
            nn.Linear(16,32),
            nn.ReLU(),
            nn.Linear(32,64),
            nn.ReLU(),
            nn.Linear(64,input_size)
        )


    def forward(self,x):

        return self.decoder(
            self.encoder(x)
        )



input_features = 20


model = AutoEncoder(
    input_features
)


model.load_state_dict(
    torch.load(
        "../models/autoencoder.pth"
    )
)


model.eval()



def detect(data):

    data = torch.FloatTensor(
        data
    )


    prediction = model(data)


    error = torch.mean(
        (prediction-data)**2
    )


    threshold = 0.05


    if error > threshold:

        return {
            "status":"ATTACK DETECTED",
            "anomaly_score":
                float(error)
        }


    else:

        return {
            "status":"NORMAL",
            "anomaly_score":
                float(error)
        }



sample = np.random.rand(
    1,
    input_features
)


print(
    detect(sample)
)