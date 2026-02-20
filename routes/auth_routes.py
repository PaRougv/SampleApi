from flask import Blueprint, request, jsonify
from db import users_collection
from utils.auth import hash_password, verify_password, create_token, token_required
from bson import ObjectId

auth_routes = Blueprint("auth_routes", __name__)

@auth_routes.route("/signup", methods=["POST"])
def signup():
    data = request.get_json() or {}

    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"error": "Email and password are required"}), 400

    if users_collection.find_one({"email": email}):
        return jsonify({"error": "User already exists"}), 400

    hashed = hash_password(password)

    result = users_collection.insert_one({
        "email": email,
        "password": hashed
    })

    token = create_token(result.inserted_id)

    return jsonify({
        "message": "User created",
        "token": token
    })

@auth_routes.route("/login", methods=["POST"])
def login():
    data = request.get_json() or {}

    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"error": "Email and password are required"}), 400

    user = users_collection.find_one({"email": email})

    if not user:
        return jsonify({"error": "User not found"}), 404

    if not verify_password(password, user["password"]):
        return jsonify({"error": "Invalid password"}), 401

    token = create_token(user["_id"])

    return jsonify({
        "message": "Login successful",
        "token": token
    })

@auth_routes.route("/profile", methods=["GET"])
@token_required
def profile():
    user = users_collection.find_one({"_id": ObjectId(request.user_id)})

    if not user:
        return jsonify({"error": "User not found"}), 404

    return jsonify({
        "id": str(user["_id"]),
        "email": user["email"]
    })
