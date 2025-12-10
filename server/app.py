from flask import Flask, jsonify, request
from flask_cors import CORS
from normal_calculator import (
    cumulative_probability, 
    single_limit_probability, 
    range_probability
)
import numpy as np

# --- CONFIGURACIÓN DE FLASK ---
app = Flask(__name__)
# Configuración CORS: Esencial para permitir que Astro (que correrá en otro puerto) 
# pueda hacer peticiones a tu API de Flask.
CORS(app, resources={r"/api/*": {"origins": "*"}}) 

# --- ENDPOINT 1: GENERAR TABLA Z COMPLETA ---
@app.route('/api/z_table', methods=['GET'])
def get_z_table():
    """Genera una tabla Z (probabilidad acumulada) en formato JSON."""
    
    table = {}
    # Rango de Z desde -3.50 hasta 3.50 con pasos de 0.01
    z_values = np.arange(-3.50, 3.51, 0.01)
    
    for z in z_values:
        # Aquí se usa el Método de Simpson a través de cumulative_probability
        prob = cumulative_probability(z)
        z_str = f"{z:.2f}" 
        table[z_str] = f"{prob:.4f}"
        
    return jsonify(table)

# --- ENDPOINT 2: CÁLCULO GENERAL DE PROBABILIDAD (UNIFICADO) ---
@app.route('/api/general_probability', methods=['POST'])
def calculate_general_probability():
    """
    Calcula la probabilidad para una distribución N(mu, sigma).
    Detecta automáticamente si se pide un rango (x1, x2) o un límite único (x).
    """
    data = request.get_json()
    
    try:
        # Parámetros requeridos
        mu = float(data.get('mu'))
        sigma = float(data.get('sigma'))
        
        # Detección de parámetros de cálculo
        x1_val = data.get('x1')
        x2_val = data.get('x2')
        x_val = data.get('x')
        
        response = {}

        # Caso 1 si hay rango (P(x1 <= X <= x2))
        if x1_val is not None and x2_val is not None:
            x1 = float(x1_val)
            x2 = float(x2_val)
            
            calc_data = range_probability(x1, x2, mu, sigma)
            
            response = {
                "type": "range",
                "mu": mu,
                "sigma": sigma,
                "x1": x1,
                "x2": x2,
                "z1_score": f"{calc_data['z1']:.2f}",
                "z2_score": f"{calc_data['z2']:.2f}",
                "P(x1 <= X <= x2)": f"{calc_data['probability']:.4f}"
            }
            
        # Caso 2 para un solo limite (P(X <= x) o P(X >= x))
        elif x_val is not None:
            x = float(x_val)
            prob_type = data.get('type', 'less_than').lower()
            is_less_than = (prob_type == 'less_than')
            
            calc_data = single_limit_probability(x, mu, sigma, is_less_than)
            
            if is_less_than:
                calc_text = f"P(X <= {x:.2f})"
            else:
                calc_text = f"P(X >= {x:.2f})"
            
            response = {
                "type": "single_limit",
                "mu": mu,
                "sigma": sigma,
                "x": x,
                "z_score": f"{calc_data['z_score']:.2f}",
                "calculation": calc_text,
                "probability": f"{calc_data['probability']:.4f}"
            }
            
        # Si faltan datos en el body
        else:
            return jsonify({"error": "Faltan parámetros de cálculo. Debe enviar 'x' (y 'type') o 'x1' y 'x2'."}), 400

        return jsonify(response)
        
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        return jsonify({"error": f"Error inesperado: {e}"}), 500

# --- INICIO DEL SERVIDOR ---
if __name__ == '__main__':
    app.run(debug=True, port=5000)
