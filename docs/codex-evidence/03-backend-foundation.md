# Stage 03 - FastAPI Backend Foundation

## Project and objective

Medic Lite. Establish a modular, secure, observable FastAPI application for local development, following AGENTS.md and the approved Chapter 3 plan.

## Tool and model

OpenAI Codex, GPT-6.2-Sol. Reasoning effort was unavailable.

## Prompt

Act as a Senior Python Backend Engineer and DevSecOps Engineer for Medic Lite. Read AGENTS.md and inspect the repository before changes. Implement Chapter 3 with a modular FastAPI backend, versioned REST routes, five GET endpoints (/, /health/live, /health/ready, /api/v1/status, /metrics), environment settings, structured logging and correlation IDs, consistent errors, explicit CORS origins, Prometheus metrics, reproducible runtime and development dependencies, Ruff, Pytest and HTTPX, a lightweight non-root Dockerfile, local Compose, .env.example and execution documentation. Keep the implementation lightweight and production-oriented. Avoid credentials, unrestricted CORS, cloud connections, provisioning, paid services and AI APIs. Present a plan before editing, implement after approval and report verification, security and limitations. Do not commit or push. Stop at the backend foundation.

## Human review and corrections

The user approved the proposed backend structure before implementation. An initial metrics test exposed a route prefix mismatch with the installed FastAPI release. The status router declaration was corrected so the full /api/v1/status template appears in logs and metrics. The final implementation awaits human code review.

## Files modified

- backend/app/__init__.py, app/main.py, app/api/__init__.py, app/api/health.py, app/api/v1/{__init__,router,status}.py, app/core/{__init__,config,logging,middleware,exceptions,metrics}.py, app/models/{__init__,responses}.py
- backend/tests/{conftest,test_config,test_endpoints,test_errors,test_metrics,test_middleware}.py
- backend/requirements.in, requirements.txt, requirements-dev.in, requirements-dev.txt, pyproject.toml
- backend/Dockerfile, backend/.dockerignore, backend/README.md
- Repository root .env.example, .gitignore, compose.yaml
- docs/codex-evidence/03-backend-foundation.md
- Removed redundant .gitkeep files from backend/app/api, backend/app/core, backend/app/models and backend/tests.

## Verification

- Python 3.12.3. Generated runtime and development dependency locks with SHA-256 hashes using pip-tools. Installed runtime and development requirements with pip --require-hashes successfully.
- Pytest final run: 25 passed, one Starlette deprecation warning about using HTTPX with TestClient. Coverage includes endpoint contracts, readiness lifecycle, configuration, CORS, errors, correlation IDs and concurrency, structured logging and Prometheus isolation/cardinality.
- Ruff lint: all checks passed. Ruff format check: all 22 Python files formatted.
- pip check: no broken requirements found.
- Uvicorn loopback smoke test: all five requested endpoints returned HTTP 200 and an X-Request-ID header. The temporary server was stopped.
- git diff --check passed.
- Docker is unavailable on PATH. Compose validation, image build and container execution were not performed.

## Security considerations

Explicit origins, no credentialed CORS, production documentation disabled, generic API error messages, UUID request correlation, structured logs without raw paths or authorization data, bounded metric labels, hash-locked dependencies, non-root container UID/GID, dropped capabilities, no-new-privileges, and loopback-only Compose port binding. No cloud credentials or connections, infrastructure provisioning, paid services, commits or pushes were used.

## Known limitations

Readiness checks application initialization only. Metrics are process-local, intended for one worker per container. Before public deployment, restrict health and metrics endpoints at the network or proxy layer. A dependency vulnerability scan and container verification have not been performed. Starlette currently emits a TestClient HTTPX deprecation warning; tests pass using the requested HTTPX dependency. Authentication, tenant isolation, data storage, cloud adapters and infrastructure operations belong to later chapters.

## Outcome

Chapter 3 implementation and local Python verification complete on feat/backend-foundation. Changes remain uncommitted.
