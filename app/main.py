from fastapi import FastAPI
from pydantic import BaseModel, Field

from app import cache
from app.solver import solve

app = FastAPI(title="OptiPack")


class Item(BaseModel):
    name: str
    weight: int = Field(gt=0)
    value: int = Field(ge=0)


class Problem(BaseModel):
    capacity: int = Field(ge=0, le=10_000)
    items: list[Item] = Field(max_length=200)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/solve")
def solve_problem(problem: Problem):
    key = cache.make_key(problem.model_dump_json())
    cached = cache.get(key)
    if cached is not None:
        return cached

    items = [(i.name, i.weight, i.value) for i in problem.items]
    value, selected = solve(problem.capacity, items)
    result = {"value": value, "selected": selected}
    cache.put(key, result)
    return result
