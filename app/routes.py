from flask import Blueprint, jsonify, request, render_template
from . import db
from .models import Task

bp = Blueprint("main", __name__)

@bp.route("/")
def index():
    tasks = Task.query.order_by(Task.priority).all()
    return render_template("index.html", tasks=tasks)

@bp.route("/api/tasks", methods=["POST"])
def create_task():
    data = request.get_json()
    if not data or not data.get("title"):
        return jsonify(error="title is required"), 400
    task = Task(title=data["title"], priority=data.get("priority", 3))
    db.session.add(task)
    db.session.commit()
    return jsonify(id=task.id, title=task.title, priority=task.priority), 201