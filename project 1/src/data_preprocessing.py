import pandas as pd
from sklearn.preprocessing import StandardScaler

def load_data(path):
    return pd.read_csv(path)

def clean_data(df):
    df = df.drop_duplicates()
    # Fill NAs rather than dropping everything to preserve data
    df = df.dropna(subset=["TransactionDate"]) 

    # Convert datetime - ensure errors are handled
    df["TransactionDate"] = pd.to_datetime(
        df["TransactionDate"],
        format="%d-%m-%Y %H:%M",
        errors="coerce"
    )
    return df.dropna(subset=["TransactionDate"])

def feature_engineering(df):
    df["hour"] = df["TransactionDate"].dt.hour
    df["day"] = df["TransactionDate"].dt.day

    features_list = [
        "TransactionAmount", "hour", "day", "TransactionDuration",
        "LoginAttempts", "AccountBalance", "CustomerAge"
    ]
    
    features = df[features_list]
    scaler = StandardScaler()
    scaled = scaler.fit_transform(features)

    return scaled, df