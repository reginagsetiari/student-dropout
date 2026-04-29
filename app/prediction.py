import joblib
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

model = joblib.load(os.path.join(BASE_DIR, 'model', 'model_dropout.pkl'))
threshold = joblib.load(os.path.join(BASE_DIR, 'model', 'threshold.pkl'))

def predict_dropout(X):
    """
    Return probability dan label
    """
    prob = model.predict_proba(X)[0][1]
    pred = 1 if prob > threshold else 0

    return prob, pred