"""
Script para entrenar un modelo de predicción de precios de casas.
"""

import pickle
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score


def load_data(filepath):
    """Carga los datos desde un archivo CSV."""
    return pd.read_csv(filepath)


def prepare_features(df):
    """Prepara las características para el modelo."""
    features = [
        "bedrooms",
        "bathrooms",
        "sqft_living",
        "sqft_lot",
        "floors",
        "waterfront",
        "condition",
    ]
    X = df[features]
    y = df["price"]
    return X, y


def train_model(X, y):
    """Entrena el modelo de regresión lineal."""
    # Dividir los datos en entrenamiento y prueba
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Crear y entrenar el modelo
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    # Evaluar el modelo
    y_pred = model.predict(X_test)
    mse = mean_squared_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    
    print(f"Mean Squared Error: {mse:,.2f}")
    print(f"R² Score: {r2:.4f}")
    
    return model


def save_model(model, filepath):
    """Guarda el modelo entrenado en un archivo pickle."""
    with open(filepath, "wb") as f:
        pickle.dump(model, f)
    print(f"Modelo guardado en: {filepath}")


def main():
    """Función principal para entrenar y guardar el modelo."""
    # Cargar datos
    print("Cargando datos...")
    df = load_data("files/input/house_data.csv")
    
    # Preparar características
    print("Preparando características...")
    X, y = prepare_features(df)
    
    # Entrenar modelo
    print("Entrenando modelo...")
    model = train_model(X, y)
    
    # Guardar modelo
    save_model(model, "homework/house_predictor.pkl")
    
    # Ejemplo de predicción
    print("\nEjemplo de predicción:")
    sample = [[3, 2, 1800, 5000, 1, 0, 3]]
    prediction = model.predict(sample)
    print(f"Características: bedrooms=3, bathrooms=2, sqft_living=1800, sqft_lot=5000, floors=1, waterfront=0, condition=3")
    print(f"Precio predicho: ${prediction[0]:,.2f}")


if __name__ == "__main__":
    main()

