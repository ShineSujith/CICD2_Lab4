# tests/test_users.py

# builder to reduce redundant code during tests
def user_payload(name="Paul", email="pl@atu.ie", age=25, sid="S1234567"):
    return {"name": name, "email": email, "age": age, "student_id": sid}

# tests user is successfully created in the database
def test_create_user(client):
    r = client.post("/api/users", json=user_payload())
    assert r.status_code == 201

# tests if an existing user entry can be edited successfully
def test_put_user_ok(client):
    client.post("/api/users", json=user_payload())
    r = client.put("/api/users/1", json={"id": 1, "name": "Pal", "email": "pwvu@atu.ie", "age": 36, "student_id": "S1236567"})
    assert r.status_code == 200
    data = r.json()
    assert data["age"] == 36

# tests if an existing user can be partially edited successfully
def test_patch_user_ok(client):
    client.post("/api/users", json=user_payload())
    r = client.patch("/api/users/1", json={"name": "newUser"})
    assert r.status_code == 200
    data = r.json()
    assert data["name"] == "newUser"

# tests if an existing project entry can be edited successfully
def test_put_project_ok(client):
    client.post("/api/projects", json={"name": "project1", "description": "test", "owner_id": 1})
    r = client.put("/api/projects/1", json={"id": 1, "name": "project2", "description": "Test", "owner_id": 1})
    assert r.status_code == 200
    data = r.json()
    assert data["name"] == "project2"

# tests if an existing project can be partially edited successfully
def test_patch_project_ok(client):
    client.post("/api/users", json={"name": "project1", "description": "test", "owner_id": 1})
    r = client.patch("/api/projects/1", json={"name": "project3"})
    assert r.status_code == 200
    data = r.json()
    assert data["name"] == "project3"
