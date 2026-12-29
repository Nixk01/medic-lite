# Medic Lite backend

Chapter 3 provides the FastAPI foundation. Python 3.12 is required.

## Local development

From the repository root:

```bash
python3 -m venv backend/.venv
source backend/.venv/bin/activate
python -m pip install --require-hashes -r backend/requirements-dev.txt
test -f .env || cp .env.example .env
python -m uvicorn app.main:app --app-dir backend --reload --no-access-log
```

The optional root .env is loaded relative to the working directory. Environment
variables take precedence. APP_ENV accepts development, test, or production.
LOG_LEVEL accepts standard uppercase logging levels. CORS_ALLOWED_ORIGINS is a
JSON array of explicit HTTP(S) origins. Production defaults to no allowed
origins when the variable is unset. Production disables API documentation.

| GET path | Purpose |
| --- | --- |
| / | Service identity |
| /health/live | Process liveness |
| /health/ready | Lifespan readiness (503 when uninitialized) |
| /api/v1/status | API status |
| /metrics | Prometheus exposition |
| /docs | Interactive OpenAPI documentation (development) |

Errors include an error code, message and request ID. Supply a UUID using the
X-Request-ID header or receive a generated ID. Request logs are JSON and omit
raw URLs, request bodies and authorization headers.

```bash
curl -fsS http://127.0.0.1:8000/api/v1/status
curl -fsS http://127.0.0.1:8000/metrics
cd backend
python -m pytest -q
python -m ruff check .
python -m ruff format --check .
python -m pip check
```

To update dependency locks from their input files, run from backend:

```bash
pip-compile --generate-hashes --allow-unsafe --no-emit-index-url requirements.in
pip-compile --generate-hashes --allow-unsafe --no-emit-index-url requirements-dev.in
```

## Containers

From the repository root:

```bash
docker compose config --quiet
docker compose up --build
docker compose down
```

The service is bound to loopback and runs as an unprivileged user. Use one
worker per container because metrics are process-local. Restrict metrics and
health endpoints at the network or reverse-proxy layer before exposing a
deployment. Readiness currently checks application initialization only.
Authentication, database and cloud integrations are future chapters.
