import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

df = pd.read_csv("data/raw/diabetes.csv")

X = df.drop("Outcome", axis=1)
y = df["Outcome"]

model = RandomForestClassifier()

model.fit(X, y)

joblib.dump(
    model,
    "data/models/disease_model.pkl"
)

print("Model Saved")