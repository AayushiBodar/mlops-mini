import joblib
import numpy as np

def load_model():
    model = joblib.load("model.pkl")
    return model

def predict(data):
    model = load_model()
    return model.predict(data)
