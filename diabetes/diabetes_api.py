from fastapi import FastAPI
from pydantic import BaseModel
import numpy as np
import joblib

# Initialize FastAPI app
app = FastAPI(title="Diabetes Prediction API")

# Load the scaler and model
scaler = joblib.load("scaler.pkl")
model = joblib.load("diabetes_model.pkl")

# Define the input data schema
class PatientData(BaseModel):
    Pregnancies: int
    Glucose: float
    BloodPressure: float
    SkinThickness: float
    Insulin: float
    BMI: float
    DiabetesPedigreeFunction: float
    Age: int

# Root endpoint
@app.get("/")
async def root():
    return {"message": "Diabetes Prediction API is running."}

# Prediction endpoint
@app.post("/predict")
async def predict(data: PatientData):
    input_data = np.array([
        data.Pregnancies,
        data.Glucose,
        data.BloodPressure,
        data.SkinThickness,
        data.Insulin,
        data.BMI,
        data.DiabetesPedigreeFunction,
        data.Age
    ]).reshape(1, -1)

    input_scaled = scaler.transform(input_data)
    prediction = model.predict(input_scaled)[0]
    probability = model.predict_proba(input_scaled)[0][int(prediction)]

    result = "Diabetes Detected" if prediction == 1 else "No Diabetes Detected"

    return {
        "prediction": int(prediction),
        "result": result,
        "probability": round(probability, 3)
    }
