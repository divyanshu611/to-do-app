from flask import Flask, jsonify, request
from datetime import datetime

app = Flask(__name__)

# In-memory storage (no database needed!)
todos = []
next_id = 1


# ✅ GET /todos — sabhi todos dekho
@app.route("/todos", methods=["GET"])
def get_todos():
    return jsonify({
        "success": True,
        "count": len(todos),
        "todos": todos
    })


# ✅ POST /todos — naya todo banao
@app.route("/todos", methods=["POST"])
def create_todo():
    global next_id
    data = request.get_json()

    if not data or not data.get("title"):
        return jsonify({"success": False, "error": "Title required hai!"}), 400

    todo = {
        "id": next_id,
        "title": data["title"],
        "done": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    todos.append(todo)
    next_id += 1

    return jsonify({"success": True, "todo": todo}), 201


# ✅ PUT /todos/<id> — todo complete karo
@app.route("/todos/<int:todo_id>", methods=["PUT"])
def update_todo(todo_id):
    todo = next((t for t in todos if t["id"] == todo_id), None)

    if not todo:
        return jsonify({"success": False, "error": "Todo nahi mila!"}), 404

    todo["done"] = not todo["done"]
    status = "Complete ✅" if todo["done"] else "Incomplete ❌"

    return jsonify({"success": True, "message": f"Todo {status}", "todo": todo})


# ✅ DELETE /todos/<id> — todo delete karo
@app.route("/todos/<int:todo_id>", methods=["DELETE"])
def delete_todo(todo_id):
    global todos
    todo = next((t for t in todos if t["id"] == todo_id), None)

    if not todo:
        return jsonify({"success": False, "error": "Todo nahi mila!"}), 404

    todos = [t for t in todos if t["id"] != todo_id]
    return jsonify({"success": True, "message": "Todo delete ho gaya! 🗑️"})


# 🏠 Home route
@app.route("/")
def home():
    return jsonify({
        "message": "🐍 Todo API chal rahi hai!",
        "routes": {
            "GET  /todos": "Sabhi todos dekho",
            "POST /todos": "Naya todo banao",
            "PUT  /todos/<id>": "Todo complete/incomplete karo",
            "DELETE /todos/<id>": "Todo delete karo"
        }
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
