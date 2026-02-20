from flask import Flask, jsonify
from flask_cors import CORS
from config import Config
from routes.auth_routes import auth_routes

app = Flask(__name__)
CORS(app, supports_credentials=True)

app.register_blueprint(auth_routes, url_prefix="/api/auth")

@app.route("/")
def home():
    return jsonify({"message": "Flask Auth API running 🚀"})

if __name__ == "__main__":
    app.run(debug=True, port=Config.PORT)
