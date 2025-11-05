"""
Cliente para consumir la API de predicción de precios de casas.
"""

import requests
import json


def predict_price(bedrooms, bathrooms, sqft_living, sqft_lot, floors, waterfront, condition, api_url="http://localhost:5000/predict"):
    """
    Realiza una predicción de precio usando la API.
    
    Args:
        bedrooms: número de habitaciones
        bathrooms: número de baños
        sqft_living: pies cuadrados de espacio habitable
        sqft_lot: pies cuadrados del lote
        floors: número de pisos
        waterfront: 1 si tiene vista al agua, 0 si no
        condition: condición de la casa (1-5)
        api_url: URL de la API (por defecto http://localhost:5000/predict)
    
    Returns:
        dict: Respuesta de la API con la predicción
    """
    # Preparar los datos
    data = {
        "bedrooms": bedrooms,
        "bathrooms": bathrooms,
        "sqft_living": sqft_living,
        "sqft_lot": sqft_lot,
        "floors": floors,
        "waterfront": waterfront,
        "condition": condition
    }
    
    try:
        # Realizar la petición POST
        response = requests.post(api_url, json=data)
        
        # Verificar si la petición fue exitosa
        if response.status_code == 200:
            result = response.json()
            return result
        else:
            return {
                "error": f"Error {response.status_code}: {response.text}"
            }
    
    except requests.exceptions.ConnectionError:
        return {
            "error": "No se pudo conectar a la API. Asegúrate de que el servidor esté corriendo."
        }
    except Exception as e:
        return {
            "error": f"Error inesperado: {str(e)}"
        }


def main():
    """Función principal para demostrar el uso del cliente."""
    print("=== Cliente API de Predicción de Precios de Casas ===\n")
    
    # Ejemplo 1: Casa pequeña
    print("Ejemplo 1: Casa pequeña")
    result = predict_price(
        bedrooms=2,
        bathrooms=1,
        sqft_living=1000,
        sqft_lot=5000,
        floors=1,
        waterfront=0,
        condition=3
    )
    
    if "error" in result:
        print(f"Error: {result['error']}")
    else:
        print(f"Precio predicho: ${result['price']:,.2f}")
        print(f"Características: {result['input']}\n")
    
    # Ejemplo 2: Casa mediana
    print("Ejemplo 2: Casa mediana")
    result = predict_price(
        bedrooms=3,
        bathrooms=2,
        sqft_living=1800,
        sqft_lot=7000,
        floors=2,
        waterfront=0,
        condition=4
    )
    
    if "error" in result:
        print(f"Error: {result['error']}")
    else:
        print(f"Precio predicho: ${result['price']:,.2f}")
        print(f"Características: {result['input']}\n")
    
    # Ejemplo 3: Casa grande con vista al agua
    print("Ejemplo 3: Casa grande con vista al agua")
    result = predict_price(
        bedrooms=4,
        bathrooms=3,
        sqft_living=3000,
        sqft_lot=10000,
        floors=2,
        waterfront=1,
        condition=5
    )
    
    if "error" in result:
        print(f"Error: {result['error']}")
    else:
        print(f"Precio predicho: ${result['price']:,.2f}")
        print(f"Características: {result['input']}\n")


if __name__ == "__main__":
    main()

