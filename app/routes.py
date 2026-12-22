from flask import Blueprint, jsonify, request, render_template, redirect, url_for, abort
from . import db
from .models import Task
from datetime import date, datetime, UTC

bp = Blueprint("main", __name__)

@bp.route("/")
def index():
    tasks = Task.query.filter_by(completed=False).order_by(Task.priority).all()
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

#added ability to add task directly from broswer. 
@bp.route("/tasks", methods=["POST"])
def create_task_form():
    title = request.form.get("title", "").strip()
    description = request.form.get("description", "").strip()
    priority = request.form.get("priority", 3)
    estimated_minutes = request.form.get("estimated_minutes", "")
    due_date = request.form.get("due_date", "")
    # Validate required fields
    if not title or not estimated_minutes or not due_date:
        return "Missing required fields", 400
    try:
        priority = int(priority)
        estimated_minutes = int(estimated_minutes)
        due_date = date.fromisoformat(due_date)
        if priority not in range(1, 6):
            return "Priority must be between 1 and 5", 400
        if estimated_minutes <= 0:
            return "Estimated minutes must be greater than zero", 400
    except ValueError:
        return "Invalid form data", 400
    task = Task(
        title=title,
        description=description,
        priority=priority,
        estimated_minutes=estimated_minutes,
        due_date=due_date
    )
    db.session.add(task)
    db.session.commit()
    return redirect(url_for("main.index"))

@bp.route("/task/<int:task_id>/complete", methods=["POST"])
def complete_task(task_id):
    task = db.session.get(Task, task_id)
    if task is None:
        abort(404)
    task.completed = True
    task.completed_at = datetime.now(UTC)
    db.session.commit()
    return redirect(url_for("main.index"))

@bp.route("/task/<int:task_id>/delete", methods=["POST"])
def delete_task(task_id):
    task = db.session.get(Task, task_id)
    if task is None:
        abort(404)
    db.session.delete(task)
    db.session.commit()
    return redirect(url_for("main.index"))
    