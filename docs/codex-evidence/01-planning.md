
# Stage 01 - Project Planning

## Project
Medic Lite

## Objective
Validate architecture and repository structure.

## Tool
OpenAI Codex CLI

## Model
GPT-6 (Codex)

## Reasoning Effort
Unavailable

## Prompt
Act as a Senior Cloud Architect and DevSecOps Engineer for Medic Lite.

Read the root AGENTS.md and inspect the existing repository structure.

Perform a read-only assessment of the project.

1. Summarize the project objectives and architecture.
2. Validate the repository structure against the proposed technology stack.
3. Identify missing configuration files and dependencies.
4. Identify security risks associated with AWS and Azure infrastructure management.
5. Propose a practical MVP implementation sequence for a one-month deadline.
6. Identify opportunities to use free-tier and open-source services.
7. Recommend acceptance criteria for the initial backend development phase.

Do not modify files, install dependencies, access cloud credentials, provision infrastructure, commit or push changes.

Report your findings and wait for my approval.

## Codex Findings
**Recommendation — approve a sandbox-first backend phase.** The repository has a suitable layout but no runnable application. For a four-week delivery, demonstrate authenticated inventory, VM status, simulated start and stop, and an audit trail across two isolated test tenants. Treat live cloud validation as a separate approval decision.

### 1. Objectives and architecture

Medic Lite aims to let users onboard AWS and Azure accounts, discover infrastructure, monitor health and manage VM lifecycles with role-based access and audit history.

Keep a single modular FastAPI backend. The React client calls versioned REST endpoints under /api/v1. Routes validate input, services check tenant membership and permissions, repositories persist data in PostgreSQL, and independent adapters translate AWS, Azure and sandbox responses into common VM records. Use Supabase Auth for identity. Keep provider SDKs and privileged credentials on the server. Track VM power state separately from health and show unknown health when telemetry is absent.

### 2. Repository assessment and 3. Missing configuration and dependencies

Of 22 tracked paths, 17 are .gitkeep placeholders. Both compose.yaml and .env.example are empty. The existing .gitignore covers common secrets, Python and Node outputs, Terraform state and variable files. The planning note was present locally outside the tracked list. No dependency versions can be assessed yet.

| Area | Existing structure | Recommended additions in delivery order |
| --- | --- | --- |
| Backend | backend/app has api, core, models, services and three provider directories. backend/tests is empty. | Add backend/pyproject.toml and lockfile, app/main.py, versioned routes, settings, schemas, repositories and adapter interface. Pin FastAPI, Uvicorn, Pydantic, pydantic-settings, PyJWT with crypto support, pytest and HTTPX. |
| Data and auth | No database schema, migrations or auth configuration | Add local Supabase configuration and versioned SQL migrations for tenants, memberships, connections, inventory and audit events. Use psycopg for PostgreSQL. Configure expected token issuer, audience and signing keys. |
| Local runtime | Empty Compose and environment templates | Add backend Dockerfile, .dockerignore, Compose health checks, safe sample settings and README startup instructions. Default to sandbox with live operations disabled. |
| CI and security | .github/workflows and security contain placeholders | Add test and scan workflows, .github/dependabot.yml, Gitleaks, Semgrep and Trivy checks. Give CI read-only repository access by default. |
| Cloud adapters | AWS, Azure and sandbox directories only | Add boto3 and Moto for AWS, azure-identity and azure-mgmt-compute for Azure, with SDK mocks. Introduce monitoring SDKs when metrics enter scope. |
| Frontend | frontend contains a placeholder | Add package.json, lockfile, strict tsconfig.json, Vite config, React, Material UI with Emotion, Supabase JS, Vitest and Playwright. |
| Operations | Terraform, Prometheus, Grafana, scripts and architecture directories are placeholders | Add local scrape configuration and dashboard provisioning when needed. Defer Terraform provider configuration, state backend and deployment workflows until hosting is approved. |

These are proposed dependencies. Review compatibility and pin versions at implementation time. Choose one migration tool to avoid competing schema histories.

### 4. Priority security risks

These are design risks. There is no implemented application to test for vulnerabilities.

| Priority | Failure scenario | Required control before exposure |
| --- | --- | --- |
| Critical | A user supplies another tenant's connection or VM ID | Verify token signature, issuer, audience and expiry. Resolve membership server-side and scope every lookup and audit query by tenant. Use PostgreSQL row-level security with a restricted runtime role. Test through the actual database role because privileged roles can bypass policies. [Supabase RLS](https://supabase.com/docs/guides/database/postgres/row-level-security) |
| Critical | AWS assumes a different customer's role | Bind each approved role ARN to its tenant and expected account. Require a unique service-generated external ID in the trust policy, restrict the trusted principal and use short-lived STS sessions with only required read actions. [AWS cross-account guidance](https://docs.aws.amazon.com/IAM/latest/UserGuide/confused-deputy.html) |
| Critical | Azure permissions extend beyond approved resources | Bind tenant, subscription and resource group during onboarding. Prefer federated or managed identity where supported. Scope read permissions to the smallest practical resource group and separate any future VM action permissions. [Azure RBAC guidance](https://learn.microsoft.com/en-us/azure/role-based-access-control/best-practices) |
| High | A test reaches a live account or a repeated request disrupts a VM | Instantiate only the sandbox adapter by default. Reject live mode without explicit configuration and authorization. Require action-specific permission, target-bound confirmation for disruptive actions and duplicate request protection. Exclude deletion from the MVP. |
| High | Secrets leak or actions cannot be traced | Exclude tokens, credentials and raw SDK responses from logs. Restrict audit modification and record actor, tenant, target, action, timestamp, request ID and outcome for allowed and denied operations. |
| High | Polling causes charges or stale status appears healthy | Bound pagination, retries, concurrency and timeouts. Show last refresh and partial failures. Keep live telemetry disabled pending cost review. |

### 5. Four-week MVP sequence

Assumes four development weeks and a local demonstration. A live multi-cloud release is outside this estimate.

| Week | Deliverable | Exit demonstration |
| --- | --- | --- |
| 1 | FastAPI foundation, local database, migrations, authentication, tenant checks, sandbox inventory and CI | Two test users list only their own VMs. See phase criteria below. |
| 2 | Sandbox account onboarding, refresh, VM detail and audit storage. Add AWS and Azure mapping tests with mocked SDKs. | Both provider fixtures produce consistent VM records. A failed refresh retains last known data with a warning. |
| 3 | React sign-in, inventory and detail screens, simulated start and stop with confirmation, role checks and audit history | An operator changes sandbox state. A viewer is denied even through a direct API call. |
| 4 | Playwright flows, isolation regression tests, failure handling, security scans, local setup guide and demo rehearsal | Recreate the demo from a clean checkout with no cloud credentials. Reserve remaining time for defects. |

If time slips, defer dashboards and additional provider mappings first. Preserve authorization, tenant isolation and audit tests. Exclude live writes, automated deployments and destructive cloud actions.

### 6. Cost controls

- Use local Supabase Auth and PostgreSQL, Compose, deterministic sandbox fixtures, Moto and Azure SDK mocks. No cloud credits are required for this path.
- Run pytest, Vitest, Playwright, Gitleaks, Semgrep Community Edition and Trivy locally. Limit hosted CI to available included usage. Run Prometheus and Grafana locally only when needed.
- Hosted Supabase Free is optional for a shared demo. Its [pricing page](https://supabase.com/pricing) lists two active free projects and pausing after one week of inactivity. Check availability before a demo.
- Keep CloudWatch and Azure Monitor ingestion, live VM execution and hosted infrastructure outside the zero-recurring-cost baseline. No paid AI service is needed.

### 7. Initial backend acceptance criteria

Approve phase one when all checks pass on a clean local environment.

- [ ] Documented setup starts the API and local dependencies without AWS or Azure credentials. Migrations apply to an empty database and a second run has no pending changes.
- [ ] Liveness returns 200. Readiness returns 503 when PostgreSQL is unavailable and recovers when connectivity returns. Neither endpoint exposes secrets.
- [ ] OpenAPI documents GET /api/v1/vms and GET /api/v1/vms/{id}. Seeded sandbox data returns stable IDs, provider, region, power state, health and observation time. Invalid pagination returns 422.
- [ ] Missing, expired, wrongly signed or wrong-audience tokens return 401. An authenticated user without permission receives 403. Cross-tenant detail requests return 404 and lists contain no foreign records. Test both API and database isolation.
- [ ] No live SDK calls occur in the default test suite. A simulated provider timeout produces a bounded, sanitized error with a request ID. Live writes are unavailable.
- [ ] Successful and denied inventory requests generate tenant-scoped audit records. Tests verify logs and responses exclude seeded secret markers.
- [ ] CI runs locked dependency installation, pytest and security checks. No unresolved secret findings or unreviewed high or critical findings remain. Record actual results and human review before sign-off.

## Human Review
Pending user approval.

## Files Modified
Only docs/codex-evidence/01-planning.md, to save the requested assessment.

## Verification
Read root AGENTS.md and the planning template, listed tracked and local project paths, checked configuration sizes and ignore rules, and consulted the linked official guidance. No runnable tests or application manifests were present. No dependency installation, credential access, infrastructure operations, commits or pushes.

## Limitations
- Cloud hosting decision pending.
- AWS promotional credits unavailable.
- Azure free credits exhausted.
- Local and sandbox development prioritized.

## Outcome
Assessment recorded. Implementation awaits approval.

