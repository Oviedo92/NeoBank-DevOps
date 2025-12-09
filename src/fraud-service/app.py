from flask import Flask
from flask_cors import CORS
import random


app = Flask(__name__)
CORS(app)
@app.route('/analizar')
def analizar():
    # Simulamos una IA decidiendo
    riesgo = random.choice(["Bajo", "Medio", "Alto"])
    return {"riesgo": riesgo, "motor_ia": "v2.0"}

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
