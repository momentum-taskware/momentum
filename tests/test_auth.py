from app import db
from app.models import User


def test_register_creates_user(client, app):
    response = client.post(
        "/register",
        data={
            "username": "newuser",
            "email": "new@example.com",
            "password": "securepass",
        },
        follow_redirects=True,
    )
    assert response.status_code == 200

    with app.app_context():
        user = User.query.filter_by(username="newuser").first()
        assert user is not None
        assert user.email == "new@example.com"
        assert user.password_hash != "securepass"
        assert user.check_password("securepass")


def test_login_and_logout(client, app):
    with app.app_context():
        user = User(username="loginuser", email="login@example.com")
        user.set_password("correctpass")
        db.session.add(user)
        db.session.commit()

    response = client.post(
        "/login",
        data={"username": "loginuser", "password": "correctpass"},
        follow_redirects=True,
    )
    assert response.status_code == 200

    with client.session_transaction() as sess:
        assert sess.get("user_id") is not None

    response = client.get("/logout", follow_redirects=True)
    assert response.status_code == 200

    with client.session_transaction() as sess:
        assert sess.get("user_id") is None


def test_login_rejects_wrong_password(client, app):
    with app.app_context():
        user = User(username="wrongpass", email="wrong@example.com")
        user.set_password("rightpass")
        db.session.add(user)
        db.session.commit()

    response = client.post(
        "/login",
        data={"username": "wrongpass", "password": "badpass"},
        follow_redirects=True,
    )
    assert response.status_code == 200
    assert b"Invalid username or password" in response.data

    with client.session_transaction() as sess:
        assert sess.get("user_id") is None