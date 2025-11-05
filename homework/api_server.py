"""
API Server para servir predicciones del modelo de precios de casas.
"""

import pickle
from flask import Flask, request, jsonify

app = Flask(__name__)

# Cargar el modelo al iniciar la aplicación
with open("homework/house_predictor.pkl", "rb") as f:
    model = pickle.load(f)


@app.route("/")
def home():
    """Endpoint de bienvenida."""
    return jsonify({
        "message": "API de Predicción de Precios de Casas",
        "endpoints": {
            "/predict": "POST - Predecir precio de una casa"
        }
    })


@app.route("/predict", methods=["POST"])
def predict():
    """
    Endpoint para predecir el precio de una casa.
    
    Espera un JSON con las siguientes características:
    - bedrooms: número de habitaciones
    - bathrooms: número de baños
    - sqft_living: pies cuadrados de espacio habitable
    - sqft_lot: pies cuadrados del lote
    - floors: número de pisos
    - waterfront: 1 si tiene vista al agua, 0 si no
    - condition: condición de la casa (1-5)
    """
    try:
        # Obtener datos del request
        data = request.get_json()
        
        # Validar que todos los campos estén presentes
        required_fields = [
            "bedrooms",
            "bathrooms",
            "sqft_living",
            "sqft_lot",
            "floors",
            "waterfront",
            "condition"
        ]
        
        for field in required_fields:
            if field not in data:
                return jsonify({
                    "error": f"Campo requerido faltante: {field}"
                }), 400
        
        # Preparar los datos para la predicción
        features = [[
            data["bedrooms"],
            data["bathrooms"],
            data["sqft_living"],
            data["sqft_lot"],
            data["floors"],
            data["waterfront"],
            data["condition"]
        ]]
        
        # Realizar la predicción
        prediction = model.predict(features)[0]
        
        # Retornar el resultado
        return jsonify({
            "price": round(prediction, 2),
            "input": data
        })
        
    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)

