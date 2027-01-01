import pytest
from rest_framework.test import APIClient
from accounts.models import User
from .models import Project, Task

pytestmark = pytest.mark.django_db
PASSWORD = "Test@12345"

def make_user(username, role="developer"):
    return User.objects.create_user(username=username, password=PASSWORD, role=role)

def client_for(user):
    client = APIClient()
    client.force_authenticate(user)
    return client

def test_login_returns_tokens():
    make_user("asha")
    res = APIClient().post("/api/auth/login/",
                           {"username": "asha", "password": PASSWORD}, format="json")
    assert res.status_code == 200
    assert "access" in res.data and "refresh" in res.data

def test_login_required():
    assert APIClient().get("/api/projects/").status_code == 401

def test_developer_cannot_create_project():
    res = client_for(make_user("dev")).post("/api/projects/", {"name": "X"}, format="json")
    assert res.status_code == 403

def test_manager_can_create_project():
    client = client_for(make_user("boss", "manager"))
    res = client.post("/api/projects/", {"name": "X"}, format="json")
    assert res.status_code == 201

def test_outsider_cannot_see_project():
    Project.objects.create(name="Secret", owner=make_user("boss", "manager"))
    res = client_for(make_user("outsider")).get("/api/projects/")
    assert res.data["count"] == 0

def test_developer_cannot_delete_task():
    project = Project.objects.create(name="P", owner=make_user("boss", "manager"))
    dev = make_user("dev")
    project.members.add(dev)
    task = Task.objects.create(project=project, title="T")
    assert client_for(dev).delete(f"/api/tasks/{task.id}/").status_code == 403

def test_creating_project_logs_activity():
    client = client_for(make_user("boss", "manager"))
    client.post("/api/projects/", {"name": "X"}, format="json")
    res = client.get("/api/activities/")
    assert res.data["count"] == 1