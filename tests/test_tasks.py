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

def test_create_task_from_form(client):
    response = client.post(
        "/tasks",
        data={"title": "From the form", "priority": "2", "estimated_minutes": "30", "due_date": "2027-02-23"},
        follow_redirects=True,
    )
    assert response.status_code == 200
    assert b"From the form" in response.data

def test_create_task_form_requires_title(client):
    response = client.post(
        "/tasks",
        data = {
            "title": "",
            "priority": "2",
            "estimated_minutes": "30",
            "due_date": "2027-02-23"
        }
    )
    assert response.status_code == 400

def test_create_task_invalid_priority(client):
    response = client.post(
        "/tasks",
        data = {
            "title": "Invalid Priority",
            "priority": "6",
            "estimated_minutes": "30",
            "due_date": "2027-02-23"
        }
    )
    assert response.status_code == 400

def test_create_task_invalid_estimated_time(client):
    response = client.post(
        "/tasks",
        data = {
            "title": "Invalid estimate",
            "priority": "2",
            "estimated_minutes": "0",
            "due_date": "2027-02-23"
        }
    )
    assert response.status_code == 400

def test_create_task_invalid_due_date(client):
    response = client.post(
        "/tasks",
        data = {
            "title": "Invalid date",
            "priority": "2",
            "estimated_minutes": "30",
            "due_date": "no date"
        }
    )
    assert response.status_code == 400

def test_complete_task_button(client):
    response = client.post(
        "/api/tasks",
        json={"title": "Complete Task", "Priority": 3}
    )
    task_id = response.get_json()["id"]
    response = client.post(f"/task/{task_id}/complete")
    assert response.status_code == 302

def test_delete_tasl_button(client):
    response = client.post(
        "/api/tasks",
        json={"title": "Delete Task", "Priority": 3}
    )
    task_id = response.get_json()["id"]
    response = client.post(f"/task/{task_id}/delete")
    assert response.status_code == 302