import sys
import os

# Add project root to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import joblib
import numpy as np
from src.predict import predict


def test_model_load():
    model = joblib.load("model.pkl")
    assert model is not None


def test_prediction_shape():
    sample_input = np.array([[0.5, 1.2, 3.3, 4.1]])
    output = predict(sample_input)
    assert output.shape[0] == 1
