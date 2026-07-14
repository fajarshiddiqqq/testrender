# Simple FastAPI

A minimal FastAPI application with root and health-check endpoints.

## Setup

Python 3.8 or newer is required. On Ubuntu, install virtual environment support if needed:

```bash
sudo apt update
sudo apt install python3-venv
```

Create the project-local environment and install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
export PIP_CACHE_DIR=.cache/pip
pip install -r requirements.txt
```

## Run

```bash
uvicorn app.main:app --reload
```

Open <http://127.0.0.1:8000>. Interactive API documentation is available at
<http://127.0.0.1:8000/docs>.

## Endpoints

- `GET /` returns a greeting.
- `GET /health` returns the service health status.

## Test

```bash
pytest
```
