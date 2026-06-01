from flask import Blueprint, request, jsonify
from app.utils.db import read_db, write_db

users_bp = Blueprint("users", __name__)

@users_bp.route("/")
def home():
    return {"message": "Flask is running"}

# GET ALL USERS (+ filter)
@users_bp.route("/users", methods=["GET"])
def get_users():
    users = read_db()

    role = request.args.get("role")

    if role:
        users = [u for u in users if u.get("role") == role]

    return jsonify(users)


# GET SINGLE USER
@users_bp.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    users = read_db()

    user = next((u for u in users if u["id"] == user_id), None)

    if not user:
        return jsonify({"error": "User not found"}), 404

    return jsonify(user)


# CREATE USER
@users_bp.route("/users", methods=["POST"])
def create_user():
    users = read_db()
    data = request.get_json()

    if "name" not in data or "role" not in data:
        return jsonify({"error": "Missing fields"}), 400

    new_user = {
        "id": users[-1]["id"] + 1 if users else 1,
        "name": data["name"],
        "role": data["role"]
    }

    users.append(new_user)
    write_db(users)

    return jsonify(new_user), 201


# UPDATE USER
@users_bp.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    users = read_db()
    data = request.get_json()

    for user in users:
        if user["id"] == user_id:
            user["name"] = data.get("name", user["name"])
            user["role"] = data.get("role", user["role"])
            write_db(users)
            return jsonify(user)

    return jsonify({"error": "User not found"}), 404


# DELETE USER
@users_bp.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    users = read_db()

    new_users = [u for u in users if u["id"] != user_id]

    if len(new_users) == len(users):
        return jsonify({"error": "User not found"}), 404

    write_db(new_users)

    return jsonify({"message": "User deleted successfully"})