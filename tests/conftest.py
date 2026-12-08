import os
import pytest
from app import create_app, db

@pytest.fixture
def app():
    uri = os.environ.get("DATABASE_URL", "sqlite:///:memory:")
    app = create_app({"TESTING": True, "SQLALCHEMY_DATABASE_URI": uri})
    yield app
    with app.app_context():
        db.drop_all()

@pytest.fixture
def client(app):
    return app.test_client()