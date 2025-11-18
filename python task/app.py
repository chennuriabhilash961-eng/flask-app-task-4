from flask import Flask, request, jsonify

app = Flask(__name__)

# --- HOME ROUTE ---
@app.route('/')
def home():
    return "🚀 Flask User API is running! Use /users to get all users.", 200


# In-memory data store
users = {
    1: {"name": "Abhilash", "email": "abhilash@gmail.com"},
    2: {"name": "Aravind", "email": "Aravind@gmail.com"}
}

# --- GET all users ---
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users), 200


# --- GET user by ID ---
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    if user_id in users:
        return jsonify(users[user_id]), 200
    return jsonify({"error": "User not found"}), 404


# --- POST: Add new user ---
@app.route('/users', methods=['POST'])
def create_user():
    data = request.json
    new_id = max(users.keys()) + 1 if users else 1

    users[new_id] = {
        "name": data.get("name"),
        "email": data.get("email")
    }

    return jsonify({"message": "User created", "user_id": new_id}), 201


# --- PUT: Update user ---
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404

    data = request.json
    users[user_id]["name"] = data.get("name", users[user_id]["name"])
    users[user_id]["email"] = data.get("email", users[user_id]["email"])

    return jsonify({"message": "User updated"}), 200


# --- DELETE: Remove user ---
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404

    del users[user_id]
    return jsonify({"message": "User deleted"}), 200


# Run the app
if __name__ == '__main__':
    app.run(debug=True)
