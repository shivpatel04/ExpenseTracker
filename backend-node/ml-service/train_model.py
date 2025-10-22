import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
import pickle
import os

# Load dataset
df = pd.read_csv("historical_transactions.csv")

# Features and target
X = df[["totalIncome", "totalExpenses", "age", "dependents", "riskTolerance"]]
y = df["savingsPlan"]

# Preprocess categorical feature (riskTolerance)
preprocessor = ColumnTransformer(
    transformers=[
        ('cat', OneHotEncoder(), ['riskTolerance'])
    ],
    remainder='passthrough'  # keep other numeric features as is
)

# Build pipeline: preprocessing + model
pipeline = Pipeline([
    ('preprocessor', preprocessor),
    ('regressor', RandomForestRegressor(n_estimators=200, random_state=42))
])

# Train model
pipeline.fit(X, y)

# Save pipeline (preprocessing + model)
os.makedirs("model", exist_ok=True)
with open("model/finance_model.pkl", "wb") as f:
    pickle.dump(pipeline, f)

print("Advanced ML model (RandomForest) trained and saved successfully!")
