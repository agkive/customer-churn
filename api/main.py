import joblib
import pandas as pd
from fastapi import FastAPI

from api.schema import Customer


MODEL_PATH = "models/model.joblib"

CATEGORICAL_FIELDS = [
    "Gender", "Senior Citizen", "Partner", "Dependents", "Phone Service",
    "Multiple Lines", "Internet Service", "Online Security", "Online Backup",
    "Device Protection", "Tech Support", "Streaming TV", "Streaming Movies",
    "Contract", "Paperless Billing", "Payment Method",
]

model = joblib.load(MODEL_PATH)

app = FastAPI(title="Customer Churn Predictor")


@app.get("/health")
def health():
    return {
        "status": "ok",
        "model_loaded": model is not None
    }


@app.post("/predict")
def predict(customer: Customer):
    data = pd.DataFrame([customer.model_dump(by_alias=True)])
    for col in CATEGORICAL_FIELDS:
        data[col] = data[col].str.strip().str.lower()

    prediction = int(model.predict(data)[0])
    probability = float(model.predict_proba(data)[0][1])

    return {
        "churn_prediction": prediction,
        "churn_probability": round(probability, 4),
        "prediction": "Churn" if prediction == 1 else "Stay"
    }