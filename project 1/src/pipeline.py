from src.data_preprocessing import load_data, clean_data, feature_engineering
from src.model import train_model, predict

def run_pipeline(data_path):
    df = load_data(data_path)
    df = clean_data(df)

    X, original_df = feature_engineering(df)
    model = train_model(X)
    preds = predict(model, X)

    original_df["anomaly"] = preds
    original_df["fraud"] = original_df["anomaly"].apply(lambda x: 1 if x==-1 else 0)

    return original_df