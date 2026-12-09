from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.get("/")
def index():
    return jsonify({
        "service": "cloud-ops-demo",
        "message": "Cloud Ops Demo API is running"
    })

@app.get("/health")
def health():
    return jsonify({"status": "healthy"}), 200

@app.get("/api/v1/status")
def status():
    return jsonify({
        "service": "cloud-ops-demo",
        "environment": os.getenv("APP_ENV", "development"),
        "version": os.getenv("APP_VERSION", "1.0.0"),
        "status": "running"
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8080")))
