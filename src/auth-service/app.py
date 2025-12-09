from flask import Flask, jsonify
from flask_cors import CORS
import psycopg2
import os

app = Flask(__name__)
CORS(app)
# 1. Leer las variables de entorno (que vienen del docker-compose)
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_NAME = os.getenv("DB_NAME", "neobank")
DB_USER = os.getenv("DB_USER", "admin")
DB_PASS = os.getenv("DB_PASS", "password123")

def get_db_connection():
    try:
        conn = psycopg2.connect(
            host=DB_HOST,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASS
        )
        return conn
    except Exception as e:
        print(f"❌ Error conectando a la BD: {e}")
        return None

@app.route('/login')
def login():
    # Simulamos un login fijo por ahora, pero probamos la conexión a la BD
    return {"status": "success", "user": "Oviedo", "role": "admin", "db_status": "Not Connected (Yet)"}

@app.route('/test-db')
def test_db():
    # Esta ruta prueba si el Auth Service puede hablar con Postgres
    conn = get_db_connection()
    if conn:
        conn.close()
        return jsonify({
            "status": "success", 
            "message": "✅ Conexión exitosa a PostgreSQL",
            "db_host": DB_HOST
        })
    else:
        return jsonify({
            "status": "error", 
            "message": "❌ No se pudo conectar a PostgreSQL"
        }), 500

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
