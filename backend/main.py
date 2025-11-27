from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import numpy as np
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# CORS (allow frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load model
model = pickle.load(open("water_model.pkl", "rb"))

class WaterInput(BaseModel):
    ph: float
    hardness: float
    solids: float
    chloramines: float
    conductivity: float

@app.post("/predict")
def predict_water_quality(data: WaterInput):
    x = np.array([[data.ph, data.hardness, data.solids, data.chloramines, data.conductivity]])
    prediction = model.predict(x)[0]

    return {
        "prediction": int(prediction),
        "quality": "Pure" if prediction == 1 else "Impure"
    }

@app.get("/")
def root():
    return {"message": "Water Purity Prediction API"}
