from flask import Blueprint, request, jsonify
from .db import db
from .models import Todo

bp = Blueprint("api", __name__, url_prefix="/api")

@bp.route("/todos", methods=["GET"])
def list_todos():
    todos = Todo.query.all()
    return jsonify([t.to_dict() for t in todos])

@bp.route("/todos/<int:todo_id>", methods=["GET"])
def get_todo(todo_id):
    t = Todo.query.get_or_404(todo_id)
    return jsonify(t.to_dict())

@bp.route("/todos", methods=["POST"])
def create_todo():
    data = request.json or {}
    task = data.get("task")
    owner = data.get("owner")
    if not task:
        return jsonify({"error":"task is required"}), 400
    t = Todo(task=task, owner=owner)
    db.session.add(t)
    db.session.commit()
    return jsonify(t.to_dict()), 201

@bp.route("/external", methods=["GET"])
def call_external():
    # Example of calling external API
    import requests
    r = requests.get("https://api.publicapis.org/entries")
    return jsonify({"count": r.json().get("count", None)})