"""Регрессионные тесты для backend (адаптировано из ЛР №4).

Актуальные эндпоинты:
  GET    /api/v1/users/{user_id}      -> UserInfo
  GET    /api/v1/users/               -> list[UserInfo]
  POST   /api/v1/users/               -> int (id), 201
  PUT    /api/v1/users/{user_id}      -> 204
  DELETE /api/v1/users?user_id={id}   -> 204
"""
import pytest
from fastapi.testclient import TestClient

from user_backend.__main__ import app
from user_backend.db.initdb import initdb
from user_backend.db.session import Database
from user_backend.models.user import User

client = TestClient(app)

SEED_USERS = [
    {"name": "Ivan Ivanov", "age": 30, "male": True},
    {"name": "Petr Petrov", "age": 25, "male": True},
]

_ids: dict = {}


@pytest.fixture(scope="session", autouse=True)
def seeded_db():
    """Один раз на всю сессию создаёт таблицы и засеивает двумя юзерами."""
    initdb()
    with Database() as db:
        for u in db.query(User).all():
            db.delete(u)
        db.commit()
        objs = [User(**data) for data in SEED_USERS]
        db.add_all(objs)
        db.flush()
        _ids["ivan"] = objs[0].id
        _ids["petr"] = objs[1].id
        db.commit()
    yield


def test_get_user_list():
    r = client.get("/api/v1/users/")
    assert r.status_code == 200
    body = r.json()
    assert isinstance(body, list)
    assert len(body) >= 2


def test_get_existed_user():
    r = client.get(f"/api/v1/users/{_ids['ivan']}")
    assert r.status_code == 200
    body = r.json()
    assert body["id"] == _ids["ivan"]
    assert body["name"] == SEED_USERS[0]["name"]
    assert body["age"] == SEED_USERS[0]["age"]
    assert body["male"] == SEED_USERS[0]["male"]


def test_get_unexisted_user():
    r = client.get("/api/v1/users/999999")
    assert r.status_code == 404


def test_create_user():
    payload = {"name": "New User", "age": 20, "male": False}
    r = client.post("/api/v1/users/", json=payload)
    assert r.status_code == 201
    uid = r.json()
    assert isinstance(uid, int)
    r2 = client.get(f"/api/v1/users/{uid}")
    assert r2.status_code == 200
    assert r2.json()["name"] == "New User"
    assert r2.json()["age"] == 20
    assert r2.json()["male"] is False


def test_update_user():
    r = client.put(f"/api/v1/users/{_ids['petr']}", json={"name": "Updated Name"})
    assert r.status_code == 204
    r2 = client.get(f"/api/v1/users/{_ids['petr']}")
    assert r2.status_code == 200
    assert r2.json()["name"] == "Updated Name"
    assert r2.json()["age"] == SEED_USERS[1]["age"]


def test_update_unexisted_user():
    r = client.put("/api/v1/users/999999", json={"name": "X"})
    assert r.status_code == 404


def test_delete_user():
    r = client.post("/api/v1/users/", json={"name": "To Delete", "age": 99, "male": True})
    uid = r.json()
    r = client.delete(f"/api/v1/users?user_id={uid}")
    assert r.status_code == 204
    r = client.get(f"/api/v1/users/{uid}")
    assert r.status_code == 404


def test_delete_unexisted_user():
    r = client.delete("/api/v1/users?user_id=999999")
    assert r.status_code == 404