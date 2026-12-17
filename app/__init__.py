import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


def create_app(config=None):
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get(
        "DATABASE_URL", "sqlite:///momentum.db"
    )
    app.config["SECRET_KEY"] = os.environ.get(
        "SECRET_KEY", "dev-only-secret-change-me"
    )
    if config:
        app.config.update(config)

    db.init_app(app)

    from . import routes
    app.register_blueprint(routes.bp)

    from . import auth
    app.register_blueprint(auth.auth_bp)

    with app.app_context():
        db.create_all()

    return app