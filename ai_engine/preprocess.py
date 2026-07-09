import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler


def preprocess_dataset(path):

    df = pd.read_csv(path)

    # Remove empty rows
    df = df.dropna()


    # Convert text columns
    encoder = LabelEncoder()

    for col in df.select_dtypes(include="object"):
        df[col] = encoder.fit_transform(df[col])


    scaler = StandardScaler()

    features = scaler.fit_transform(df)


    return features, df


if __name__ == "__main__":

    X, df = preprocess_dataset(
        "../datasets/network_data.csv"
    )

    print("Dataset Shape:", X.shape)