from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

# Tu backend REAL (Render + Cloudflare)
RENDER_URL = "https://colmena-w961.onrender.com/api/colmena/medicion"

@app.route("/", methods=["GET"])
def home():
    return "Gateway OK", 200

@app.route("/colmena", methods=["POST"])
def colmena_gateway():
    try:
        data = request.get_json(force=True)
    except Exception as e:
        return {"error": f"JSON inválido: {e}"}, 400

    print("Recibido de colmena:", data)

    # Reenviar a Render vía HTTPS
    try:
        r = requests.post(RENDER_URL, json=data, timeout=10)
    except Exception as e:
        print("Error al conectar a Render:", e)
        return {"error": "Error al contactar Render"}, 502

    print("Respuesta Render:", r.status_code, r.text)
    return (r.text, r.status_code, r.headers.items())
