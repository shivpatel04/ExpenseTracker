from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import numpy as np
import pickle
import os

app = FastAPI()

# 1️⃣ Define input schema FIRST
class FinancialData(BaseModel):
    totalIncome: float
    totalExpenses: float
    age: int
    dependents: int
    riskTolerance: str

# 2️⃣ Load trained model
MODEL_PATH = os.path.join("model", "finance_model.pkl")
if os.path.exists(MODEL_PATH) and os.path.getsize(MODEL_PATH) > 0:
    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)
    print("ML model loaded successfully!")
else:
    model = None
    print("No trained model found. Using dummy predictions.")

# 3️⃣ Prediction endpoint
@app.post("/predict")
def predict(data: FinancialData):
    if model:
        # Prepare input as dataframe
        X = pd.DataFrame([{
            "totalIncome": data.totalIncome,
            "totalExpenses": data.totalExpenses,
            "age": data.age,
            "dependents": data.dependents,
            "riskTolerance": data.riskTolerance
        }])
        savings_recommendation = model.predict(X)[0]
    else:
        savings_recommendation = max(0, data.totalIncome - data.totalExpenses)

    return {
        "savingsPlan": savings_recommendation,
        "investmentPlan": {
            "stocks": 0.4 * savings_recommendation,
            "mutualFunds": 0.4 * savings_recommendation,
            "crypto": 0.2 * savings_recommendation
        },
        "suggestions": ["Reduce unnecessary expenses", "Invest consistently"]
    }
