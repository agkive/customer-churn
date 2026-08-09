# Customer Churn Predictor

A small machine learning project I built over a weekend to practice FastAPI and Docker for serving an ML model.

The model uses the Telco Customer Churn dataset and Logistic Regression to predict whether a customer is likely to churn.

## What it does

- Trains a Logistic Regression model on customer data
- Saves the trained model using `joblib`
- Serves the model through a FastAPI API
- Provides `/health` and `/predict` endpoints
- Packages everything into a Docker container

## Running locally

```bash
pip install -r requirements.txt
python -m src.train        # trains and saves the model
uvicorn api.main:app --reload
```
Visit `http://localhost:8000/docs` for the interactive Swagger UI.

## Running with Docker

```bash
docker build -t churn-predictor .
docker run -p 8000:8000 churn-predictor
```
Visit `http://localhost:8000/docs`.

## Example request
(Note: Categorical fields are normalized (case/whitespace) before inference, so exact casing from the source dataset isn't required.)

`POST /predict`
```json
{
  "Gender": "Male",
  "Senior Citizen": "No",
  "Partner": "Yes",
  "Dependents": "No",
  "Tenure Months": 12,
  "Phone Service": "Yes",
  "Multiple Lines": "No",
  "Internet Service": "Fiber optic",
  "Online Security": "No",
  "Online Backup": "Yes",
  "Device Protection": "No",
  "Tech Support": "No",
  "Streaming TV": "Yes",
  "Streaming Movies": "No",
  "Contract": "Month-to-month",
  "Paperless Billing": "Yes",
  "Payment Method": "Electronic check",
  "Monthly Charges": 70.5,
  "Total Charges": 850.2,
  "CLTV": 4500.0
}
```

Response:
```json
{
  "churn_prediction": 1,
  "churn_probability": 0.7321,
  "prediction": "Churn"
}
```
