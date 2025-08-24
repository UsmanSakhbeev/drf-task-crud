from rest_framework.test import APIClient


def test_openapi_schema_available():
    api = APIClient()
    r = api.get("/api/schema/")
    assert r.status_code == 200


def test_swagger_ui_available():
    api = APIClient()
    r = api.get("/api/docs/")
    assert r.status_code == 200
