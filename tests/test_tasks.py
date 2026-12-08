def test_home_page_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Momentum" in response.data

def test_create_task(client):
    response = client.post("/api/tasks", json={"title": "Write tests", "priority": 1})
    assert response.status_code == 201
    assert response.get_json()["title"] == "Write tests"

def test_create_task_requires_title(client):
    response = client.post("/api/tasks", json={})
    assert response.status_code == 400