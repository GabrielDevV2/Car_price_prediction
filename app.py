import gradio as gr
import joblib
import pandas as pd

# Charger le modèle
model = joblib.load("car_price_model.pkl")

# Fonction de prédiction
def predict_price(year, mileage, brand, engine_size, fuel_type):
    data = pd.DataFrame({
        'year': [year],
        'mileage': [mileage],
        'brand': [brand],
        'engine_size': [engine_size],
        'fuel_type': [fuel_type]
    })
    prediction = model.predict(data)[0]
    return f"💰 Prix estimé : {prediction:.2f} €"

# Interface Gradio
iface = gr.Interface(
    fn=predict_price,
    inputs=[
        gr.Number(label="Année"),
        gr.Number(label="Kilométrage"),
        gr.Textbox(label="Marque"),
        gr.Number(label="Cylindrée (L)"),
        gr.Textbox(label="Type de carburant")
    ],
    outputs="text",
    title="Prédiction du Prix des Voitures 🚗",
    description="Entrez les caractéristiques d'une voiture pour obtenir son prix estimé."
)

if __name__ == "__main__":
    iface.launch()
