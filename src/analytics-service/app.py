from flask import Flask
from flask_cors import CORS
import redis

app = Flask(__name__)
CORS(app)
# Conexión a Redis
r = redis.Redis(host='redis-db', port=6379)

@app.route('/stats')
def stats():
    try:
        visitas = r.incr('visitas')
        return {"visitas_totales": visitas}
    except:
        return {"error": "No pude conectar a Redis"}

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
