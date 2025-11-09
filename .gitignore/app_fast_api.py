from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import numpy as np

app = FastAPI()

# Charger le modèle
with open('model.pkl', 'rb') as file:
    model = pickle.load(file)

# Définir le schéma d'entrée
class Features(BaseModel):
    features: list

@app.post("/predict/")
async def predict(data: Features):
    input_data = np.array(data.features).reshape(1, -1)
    prediction = model.predict(input_data)
    return {"prediction": float(prediction[0])}

@app.get("/")
async def root():
    return {"message": "Bienvenue sur l'API de prédiction des prix des voitures!"}
