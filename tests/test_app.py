from fastapi.testclient import TestClient

from app import cache
from app.main import app
from app.solver import solve

client = TestClient(app)


def test_solver_finds_optimum():
    items = [("A", 5, 10), ("B", 4, 40), ("C", 6, 30), ("D", 3, 50)]
    assert solve(10, items) == (90, ["B", "D"])


def test_health():
    assert client.get("/health").json() == {"status": "ok"}


def test_solve_rejects_negative_weight():
    body = {"capacity": 10, "items": [{"name": "A", "weight": -1, "value": 5}]}
    assert client.post("/solve", json=body).status_code == 422


class FakeRedis:
    def __init__(self):
        self.data = {}

    def get(self, key):
        return self.data.get(key)

    def set(self, key, value, ex=None):
        self.data[key] = value


def test_solve_uses_the_cache(monkeypatch):
    fake = FakeRedis()
    monkeypatch.setattr(cache, "client", fake)
    body = {"capacity": 10, "items": [{"name": "A", "weight": 2, "value": 5}]}

    first = client.post("/solve", json=body).json()
    assert len(fake.data) == 1

    # A second call must not run the solver again
    monkeypatch.setattr("app.main.solve", None)
    assert client.post("/solve", json=body).json() == first
