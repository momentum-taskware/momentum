from app import db
from app.models import User


def test_user_password_is_hashed(app):
    with app.app_context():
        user = User(username="joe", email="joe@example.com")
        user.set_password("my-secret-password")
        db.session.add(user)
        db.session.commit()

        saved = User.query.filter_by(username="joe").first()
        assert saved is not None
        assert saved.password_hash != "my-secret-password"
        assert saved.check_password("my-secret-password") is True
        assert saved.check_password("wrong-password") is False