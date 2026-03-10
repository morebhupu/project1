#model.py
from sklearn.ensemble import IsolationForest
import joblib

def train_model(X):
    model = IsolationForest(
        n_estimators=200,
        contamination=0.02,
        random_state=42
    )
    model.fit(X)
    return model

def predict(model, X):
    preds = model.predict(X)
    return preds

def save_model(model, path):
    joblib.dump(model, path)

def load_model(path):
    return joblib.load(path)