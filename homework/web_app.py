"""
Aplicación web Flask para predicción de precios de casas.
"""

import pickle
from flask import Flask, render_template_string, request

app = Flask(__name__)

# Cargar el modelo
with open("homework/house_predictor.pkl", "rb") as f:
    model = pickle.load(f)

# Template HTML
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Predictor de Precios de Casas</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }
        
        .container {
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
            padding: 40px;
            max-width: 600px;
            width: 100%;
        }
        
        h1 {
            color: #333;
            text-align: center;
            margin-bottom: 10px;
            font-size: 28px;
        }
        
        .subtitle {
            text-align: center;
            color: #666;
            margin-bottom: 30px;
            font-size: 14px;
        }
        
        .form-group {
            margin-bottom: 20px;
        }
        
        label {
            display: block;
            margin-bottom: 8px;
            color: #555;
            font-weight: 600;
            font-size: 14px;
        }
        
        input[type="number"] {
            width: 100%;
            padding: 12px;
            border: 2px solid #e0e0e0;
            border-radius: 8px;
            font-size: 16px;
            transition: border-color 0.3s;
        }
        
        input[type="number"]:focus {
            outline: none;
            border-color: #667eea;
        }
        
        .row {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 15px;
        }
        
        button {
            width: 100%;
            padding: 15px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 8px;
            font-size: 18px;
            font-weight: 600;
            cursor: pointer;
            transition: transform 0.2s, box-shadow 0.2s;
            margin-top: 10px;
        }
        
        button:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 20px rgba(102, 126, 234, 0.4);
        }
        
        button:active {
            transform: translateY(0);
        }
        
        .result {
            margin-top: 30px;
            padding: 25px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border-radius: 12px;
            text-align: center;
            color: white;
        }
        
        .result h2 {
            font-size: 18px;
            margin-bottom: 10px;
            opacity: 0.9;
        }
        
        .result .price {
            font-size: 36px;
            font-weight: bold;
            margin: 10px 0;
        }
        
        .info {
            background: #f8f9fa;
            padding: 15px;
            border-radius: 8px;
            margin-bottom: 20px;
            font-size: 13px;
            color: #666;
            border-left: 4px solid #667eea;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🏠 Predictor de Precios de Casas</h1>
        <p class="subtitle">Ingresa las características de la casa para obtener una estimación del precio</p>
        
        <div class="info">
            <strong>ℹ️ Información:</strong> Este modelo predice precios basándose en características como número de habitaciones, baños, área, y más.
        </div>
        
        <form method="POST">
            <div class="row">
                <div class="form-group">
                    <label for="bedrooms">🛏️ Habitaciones</label>
                    <input type="number" id="bedrooms" name="bedrooms" value="{{ bedrooms or 3 }}" min="0" step="1" required>
                </div>
                
                <div class="form-group">
                    <label for="bathrooms">🚿 Baños</label>
                    <input type="number" id="bathrooms" name="bathrooms" value="{{ bathrooms or 2 }}" min="0" step="0.25" required>
                </div>
            </div>
            
            <div class="row">
                <div class="form-group">
                    <label for="sqft_living">📐 Área habitable (sqft)</label>
                    <input type="number" id="sqft_living" name="sqft_living" value="{{ sqft_living or 1800 }}" min="0" step="1" required>
                </div>
                
                <div class="form-group">
                    <label for="sqft_lot">🏞️ Área del lote (sqft)</label>
                    <input type="number" id="sqft_lot" name="sqft_lot" value="{{ sqft_lot or 5000 }}" min="0" step="1" required>
                </div>
            </div>
            
            <div class="row">
                <div class="form-group">
                    <label for="floors">🏢 Pisos</label>
                    <input type="number" id="floors" name="floors" value="{{ floors or 1 }}" min="0" step="0.5" required>
                </div>
                
                <div class="form-group">
                    <label for="waterfront">🌊 Vista al agua</label>
                    <input type="number" id="waterfront" name="waterfront" value="{{ waterfront or 0 }}" min="0" max="1" step="1" required>
                </div>
            </div>
            
            <div class="form-group">
                <label for="condition">⭐ Condición (1-5)</label>
                <input type="number" id="condition" name="condition" value="{{ condition or 3 }}" min="1" max="5" step="1" required>
            </div>
            
            <button type="submit">💰 Calcular Precio</button>
        </form>
        
        {% if prediction %}
        <div class="result">
            <h2>Precio Estimado</h2>
            <div class="price">${{ "{:,.2f}".format(prediction) }}</div>
            <p style="opacity: 0.9; margin-top: 10px;">Basado en las características ingresadas</p>
        </div>
        {% endif %}
    </div>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def index():
    """Página principal de la aplicación."""
    prediction = None
    
    # Valores por defecto
    bedrooms = None
    bathrooms = None
    sqft_living = None
    sqft_lot = None
    floors = None
    waterfront = None
    condition = None
    
    if request.method == "POST":
        try:
            # Obtener valores del formulario
            bedrooms = float(request.form["bedrooms"])
            bathrooms = float(request.form["bathrooms"])
            sqft_living = float(request.form["sqft_living"])
            sqft_lot = float(request.form["sqft_lot"])
            floors = float(request.form["floors"])
            waterfront = float(request.form["waterfront"])
            condition = float(request.form["condition"])
            
            # Preparar datos para predicción
            features = [[
                bedrooms,
                bathrooms,
                sqft_living,
                sqft_lot,
                floors,
                waterfront,
                condition
            ]]
            
            # Realizar predicción
            prediction = model.predict(features)[0]
            
        except Exception as e:
            prediction = f"Error: {str(e)}"
    
    return render_template_string(
        HTML_TEMPLATE,
        prediction=prediction,
        bedrooms=bedrooms,
        bathrooms=bathrooms,
        sqft_living=sqft_living,
        sqft_lot=sqft_lot,
        floors=floors,
        waterfront=waterfront,
        condition=condition
    )


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=8080)

