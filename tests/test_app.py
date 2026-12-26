from fastapi.testclient import TestClient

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
