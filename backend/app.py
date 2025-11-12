# app.py
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import joblib
import numpy as np

app = FastAPI()

# allow your frontend origin (update when deployed)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for practice; replace with your frontend URL in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Features(BaseModel):
    features: list  # expects list of numbers, length 2 for this example

@app.on_event("startup")
def load_model():
    global model, scaler
    model = joblib.load("model.pkl")
    scaler = joblib.load("scaler.pkl")
    model.predict  # touch to ensure loaded
    print("Model and scaler loaded")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict(req: Features):
    x = np.array(req.features, dtype=float).reshape(1, -1)  # shape (1, 2)
    x_s = scaler.transform(x)
    y_pred = model.predict(x_s)
    return {"prediction": float(y_pred[0])}
