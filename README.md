# OptiPack

OptiPack is a small HTTP API that solves the [0/1 knapsack problem](https://en.wikipedia.org/wiki/Knapsack_problem): given a set of items, each with a weight and a value, it picks the items that give the highest total value without exceeding a maximum capacity. Each item can be picked at most once.

It is built with [FastAPI](https://fastapi.tiangolo.com/) and served by [Uvicorn](https://www.uvicorn.org/).

## Requirements

- Python 3.12 or later

## Installation

From the project root:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows (PowerShell), use `python -m venv .venv` and `.venv\Scripts\Activate.ps1` for the first two steps.

## Running the server

With the virtual environment activated, from the project root:

```bash
uvicorn app.main:app --reload
```

The API is then available at `http://127.0.0.1:8000`. The `--reload` option restarts the server when the code changes and is meant for development only. Press `Ctrl+C` to stop the server.

There is no page at `/`, so opening the base URL returns `404 Not Found`.

## Usage

### Interactive documentation

Open <http://127.0.0.1:8000/docs> in a browser, select an endpoint, click **Try it out**, edit the request and click **Execute**.

### Health check

`GET /health`

```bash
curl http://127.0.0.1:8000/health
```

```json
{"status":"ok"}
```

### Solve a problem

`POST /solve`

```bash
curl -X POST http://127.0.0.1:8000/solve \
  -H "Content-Type: application/json" \
  -d '{
    "capacity": 10,
    "items": [
      {"name": "map", "weight": 1, "value": 2},
      {"name": "tool", "weight": 4, "value": 5},
      {"name": "tank", "weight": 8, "value": 8}
    ]
  }'
```

```json
{"value":10,"selected":["map","tank"]}
```

#### Request body

| Field | Type | Constraints |
|---|---|---|
| `capacity` | integer | 0 to 10,000 |
| `items` | array | at most 200 items |
| `items[].name` | string | required |
| `items[].weight` | integer | greater than 0 |
| `items[].value` | integer | 0 or more |

All fields are required.

#### Response

| Field | Description |
|---|---|
| `value` | total value of the selected items |
| `selected` | names of the selected items, in the order they were sent |

Items with a value of 0 are never selected. If several selections reach the same best value, only one is returned.

A request that does not meet the constraints is rejected with status `422` and a description of the errors.

## Project structure

```
.
├── app/
│   ├── __init__.py
│   ├── main.py       # API routes and input validation
│   └── solver.py     # Knapsack algorithm (dynamic programming)
└── requirements.txt
```
