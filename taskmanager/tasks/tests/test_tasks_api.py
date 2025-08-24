import uuid

import pytest
from django.urls import reverse
from rest_framework.test import APIClient

from taskmanager.tasks.models import Task

pytestmark = pytest.mark.django_db

@pytest.fixture()
def api():
    return APIClient()


@pytest.fixture()
def list_url():
    return reverse("task-list-create")


@pytest.fixture()
def make_task():
    def _make(**overrides):
        data = {
            "title": "Task A",
            "description": "Desc A",
            "status": "Создано",
        }
        data.update(overrides)
        return Task.objects.create(**data)
    return _make


def assert_is_uuid(value: str):
    uuid.UUID(str(value))


def test_create_returns_201_and_uuid(api, list_url):
    payload = {"title": "Fix bug", "description": "Reproduce & fix",
               "status": "Создано"}
    r = api.post(list_url, payload, format="json")
    assert r.status_code == 201, r.data
    assert set(r.data.keys()) >= {"id", "title", "description",
                                  "status", "created_at"}
    assert r.data["title"] == payload["title"]
    assert r.data["status"] == "Создано"
    assert_is_uuid(r.data["id"])


def test_list_returns_200_with_items(api, list_url, make_task):
    make_task(title="T1")
    make_task(title="T2")
    r = api.get(list_url)
    assert r.status_code == 200
    assert isinstance(r.data, list)
    titles = [item["title"] for item in r.data]
    assert titles == ["T2", "T1"]


def test_retrieve_by_uuid(api, make_task):
    task = make_task(title="Get me")
    url = reverse("task-detail", kwargs={"id": task.pk})
    r = api.get(url)
    assert r.status_code == 200
    assert r.data["id"] == str(task.pk)
    assert r.data["title"] == "Get me"


def test_patch_updates_status(api, make_task):
    task = make_task(status="Создано")
    url = reverse("task-detail", kwargs={"id": task.pk})
    r = api.patch(url, {"status": "В работе"}, format="json")
    assert r.status_code == 200
    assert r.data["status"] == "В работе"
    task.refresh_from_db()
    assert task.status == "В работе"


def test_put_requires_full_payload_and_updates(api, make_task):
    task = make_task(title="Old", description="Old", status="Создано")
    url = reverse("task-detail", kwargs={"id": task.pk})
    payload = {"title": "New", "description": "New desc",
               "status": "Завершено"}
    r = api.put(url, payload, format="json")
    assert r.status_code == 200
    assert r.data["title"] == "New"
    assert r.data["status"] == "Завершено"


def test_delete_returns_204_and_then_404(api, make_task):
    task = make_task()
    url = reverse("task-detail", kwargs={"id": task.pk})
    r = api.delete(url)
    assert r.status_code == 204
    r2 = api.get(url)
    assert r2.status_code == 404


def test_create_invalid_status_400(api, list_url):
    payload = {"title": "X", "description": "Y", "status": "Хмм"}
    r = api.post(list_url, payload, format="json")
    assert r.status_code == 400
    assert "status" in r.data


def test_create_blank_title_description_400(api, list_url):
    payload = {"title": "   ", "description": "   ", "status": "Создано"}
    r = api.post(list_url, payload, format="json")
    assert r.status_code == 400
    assert "title" in r.data and "description" in r.data


def test_put_missing_fields_400(api, make_task):
    task = make_task()
    url = reverse("task-detail", kwargs={"id": task.pk})
    r = api.put(url, {"status": "Завершено"}, format="json")
    assert r.status_code == 400


def test_get_invalid_uuid_in_path_404(api):
    url = "/api/tasks/not-a-uuid/"
    r = api.get(url)
    assert r.status_code == 404


def test_get_nonexistent_uuid_404(api):
    missing = uuid.uuid4()
    url = reverse("task-detail", kwargs={"id": missing})
    r = api.get(url)
    assert r.status_code == 404


def test_duplicate_title_400_if_validator_enabled(api, list_url):
    payload = {"title": "Same", "description": "A", "status": "Создано"}
    r1 = api.post(list_url, payload, format="json")
    assert r1.status_code == 201
    r2 = api.post(list_url, payload, format="json")
    assert r2.status_code in (400, 409)
