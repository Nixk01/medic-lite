
# Medic Lite - Engineering Instructions

## 1. Project Overview

Medic Lite is a lightweight, secure, multi-cloud
infrastructure management platform for AWS and Azure.

Core capabilities:
- Cloud account onboarding
- Infrastructure discovery
- Virtual machine lifecycle management
- Infrastructure health monitoring
- Role-based access control
- Security and audit logging
- Sandbox and live cloud modes

## 2. Technology Stack

- Frontend: React, TypeScript, Vite, Material UI
- Backend: Python, FastAPI
- Database: PostgreSQL (Supabase)
- Authentication: Supabase Auth
- AWS: Boto3, IAM, STS
- Azure: Azure SDK, Azure RBAC
- Monitoring: Prometheus, Grafana
- Cloud metrics: CloudWatch, Azure Monitor
- Containerization: Docker Compose
- IaC: Terraform
- CI/CD: GitHub Actions
- Testing: Pytest, Moto, Vitest, Playwright
- Security: Gitleaks, Trivy, Semgrep, Dependabot

## 3. Architecture

- Follow a modular monolith architecture.
- Keep cloud provider implementations independent.
- Separate API, business logic and data access.
- Use provider adapters for AWS, Azure and sandbox.
- Use REST APIs with versioned endpoints.
- Avoid unnecessary microservices and dependencies.
- Keep deployment portable across cloud providers.

## 4. Engineering Standards

- Follow PEP 8 and use Python type hints.
- Enable TypeScript strict mode.
- Use reusable frontend components.
- Validate API inputs using Pydantic.
- Implement consistent error handling.
- Use structured logging.
- Document public APIs.
- Pin and review project dependencies.

## 5. Security Requirements

- Never hardcode or commit credentials.
- Never expose secrets in frontend code or logs.
- Prefer temporary cloud credentials.
- Use AWS STS AssumeRole and Azure RBAC.
- Enforce least-privilege access.
- Enforce authorization on the backend.
- Isolate resources and data between users.
- Default cloud connections to read-only access.
- Require explicit authorization for write operations.
- Protect destructive operations with confirmation.
- Record infrastructure operations in audit logs.
- Never use production credentials for testing.

## 6. Cost Management

- Target zero recurring development costs.
- Prefer open-source tools and free-tier services.
- Do not introduce paid AI APIs.
- Use sandbox mode for routine development.
- Do not provision live cloud resources without
  explicit user approval.
- Do not deploy paid services automatically.
- GCP and Oracle hosting decisions remain pending.

## 7. Testing Standards

- Write tests for new business logic.
- Mock external cloud API calls by default.
- Use Moto for supported AWS simulations.
- Mock Azure SDK responses.
- Test authorization and tenant isolation.
- Test failure handling and destructive operations.
- Run relevant available tests before completion.
- Never claim unexecuted tests have passed.

## 8. Git and Development Workflow

- Follow GitHub Flow.
- Work on feature branches.
- Preserve unrelated changes.
- Use descriptive conventional commits.
- Review changes before committing.
- Never push, merge or deploy without approval.

## 9. Codex Workflow

- Inspect relevant repository files before editing.
- Explain the implementation approach.
- Make small, reviewable changes.
- Request approval for significant scope changes.
- Report modified files and verification results.
- Document unresolved issues and assumptions.
- Stop after completing the requested task.

## 10. Project Evidence

Maintain development evidence under:
docs/codex-evidence/

Record:
- Development stage and objective
- Prompt and selected model
- Reasoning effort, when available
- Files modified
- Tests and verification results
- Human review and corrections
- Known limitations

Never fabricate development evidence.
Redact sensitive information before recording it.

