from flask import Flask, jsonify

# Crear una instancia de la aplicación Flask
app = Flask(__name__)

# Definir la ruta del endpoint /status
@app.route("/status", methods=["GET"])
def status():
    """
    Este endpoint devuelve un JSON indicando que
    el servicio está activo y funcionando.
    """
    response = {
        "status": "ok",
        "message": "Mi servicio mínimo en la nube está funcionando!"
    }
    return jsonify(response)

# Este bloque permite ejecutar el servidor directamente desde el script
if __name__ == "__main__":
    # app.run se usa solo para desarrollo local.
    # El host '0.0.0.0' hace que sea visible en tu red local.
    app.run(host="0.0.0.0", port=5000, debug=True)