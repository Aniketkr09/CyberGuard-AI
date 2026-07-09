import torch
import torch.nn as nn
import pandas as pd

from sklearn.preprocessing import StandardScaler
from torch.utils.data import DataLoader, TensorDataset


# Load dataset

df = pd.read_csv(
    "../datasets/network_data.csv"
)


# Remove attack label

if "attack_type" in df.columns:
    df = df.drop(
        "attack_type",
        axis=1
    )


# Normalize data

scaler = StandardScaler()

data = scaler.fit_transform(df)


tensor_data = torch.FloatTensor(data)


dataset = TensorDataset(
    tensor_data
)


loader = DataLoader(
    dataset,
    batch_size=64,
    shuffle=True
)



# Autoencoder Model

class AutoEncoder(nn.Module):

    def __init__(self, input_size):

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

        encoded = self.encoder(x)

        decoded = self.decoder(encoded)

        return decoded



model = AutoEncoder(
    data.shape[1]
)


loss_function = nn.MSELoss()


optimizer = torch.optim.Adam(
    model.parameters(),
    lr=0.001
)



# Training

epochs = 50


for epoch in range(epochs):

    total_loss = 0


    for batch in loader:

        inputs = batch[0]


        output = model(inputs)


        loss = loss_function(
            output,
            inputs
        )


        optimizer.zero_grad()

        loss.backward()

        optimizer.step()


        total_loss += loss.item()



    print(
        f"Epoch {epoch+1}/{epochs} Loss: {total_loss:.4f}"
    )



# Save model

torch.save(
    model.state_dict(),
    "../models/autoencoder.pth"
)


print(
    "Autoencoder Saved Successfully"
)