
from flask import Flask, jsonify, request

app = Flask(__name__)

tasks = []

@app.route("/")
def home():
    return jsonify({
        "message": "Python DevOps Project Running"
    })

@app.route("/health")
def health():
    return jsonify({"status": "UP"})

@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    return jsonify(tasks)

@app.route("/api/tasks", methods=["POST"])
def add_task():
    data = request.get_json() or {}

    if not data.get("title"):
        return jsonify({"error": "Title is required"}), 400

    task = {
        "id": len(tasks) + 1,
        "title": data["title"],
        "completed": False
    }

    tasks.append(task)
    return jsonify(task), 201
