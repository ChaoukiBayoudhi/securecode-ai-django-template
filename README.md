# SecureCode AI — Django Starter Template

<p align="center">
  <strong>Université SESAME · ING5-SE · Academic Year 2026–2027</strong><br>
  Secure Software Development &amp; Agentic Application Security<br>
  Instructor: <strong>Chaouki Bayoudhi</strong>
</p>

<p align="center">
  <img alt="Python 3.15" src="https://img.shields.io/badge/Python-3.15-3776AB?logo=python&logoColor=white">
  <img alt="Django 6.1.4" src="https://img.shields.io/badge/Django-6.1.4-092E20?logo=django&logoColor=white">
  <img alt="DRF 3.18.3" src="https://img.shields.io/badge/DRF-3.18.3-A30000">
  <img alt="scikit-learn 1.6.0" src="https://img.shields.io/badge/scikit--learn-1.6.0-F7931E?logo=scikitlearn&logoColor=white">
  <img alt="Qdrant client 1.12.1" src="https://img.shields.io/badge/Qdrant-1.12.1-DC244C">
  <img alt="License academic starter" src="https://img.shields.io/badge/use-ING5--SE%20exam%20starter-0B3C5D">
</p>

<p align="center">
  Official <strong>Django + Django REST Framework</strong> scaffold for the final exam project
  <em>SecureCode AI: Intelligent Multi-Agent Secure Code Review and Automated Vulnerability Remediation Platform</em>.
</p>

> This repository is a **starter**, not a finished exam solution. It gives you a Django project, a persisted scan model, and stub services for SAST, ML ranking, RAG, agents, and sandbox validation.

---

## Table of contents

- [Choose your stack](#choose-your-stack)
- [What the exam requires](#what-the-exam-requires)
- [What this starter already does](#what-this-starter-already-does)
- [Architecture](#architecture)
- [Repository layout](#repository-layout)
- [Prerequisites](#prerequisites)
- [Quickstart](#quickstart)
- [API](#api)
- [Data model](#data-model)
- [Sample vulnerable programs](#sample-vulnerable-programs)
- [n8n workflow](#n8n-workflow)
- [Security RAG seed](#security-rag-seed)
- [Student roadmap](#student-roadmap)
- [Hardening notes for this scaffold](#hardening-notes-for-this-scaffold)
- [References](#references)

---

## Choose your stack

Pick **one** starter. All three target the same SecureCode AI exam.

| Stack | Repository | Default port |
| --- | --- | --- |
| FastAPI | [SecureCode_AI_Starter_Template](https://github.com/ChaoukiBayoudhi/SecureCode_AI_Starter_Template) | `8000` |
| **Django** (this repo) | [securecode-ai-django-template](https://github.com/ChaoukiBayoudhi/securecode-ai-django-template) | `8000` |
| Spring Boot | [securecode-ai-springboot-template](https://github.com/ChaoukiBayoudhi/securecode-ai-springboot-template) | `8080` |

---

## What the exam requires

SecureCode AI must accept **Python**, **Java**, or **JavaScript** source and run a closed loop:

1. **Multi-agent AI** — Understanding, Investigator, RAG Remediation, Test Generator, Independent Validator
2. **Security RAG** — grounded retrieval from OWASP, CWE, and NIST SSDF
3. **Workflow automation** — n8n, Activepieces, Node-RED, or Kestra
4. **Isolated sandbox** — Docker Sandboxes, gVisor, Firecracker, Kata, or rootless Podman
5. **Independent validation** — functional, security (PoC), regression, and adversarial tests

A single-pass LLM wrapper is not enough. Every proposed patch must be verified with evidence.

---

## What this starter already does

| Pillar | Starter behavior | Your job |
| --- | --- | --- |
| Web API | DRF endpoints `GET /api/v1/health/` and `POST /api/v1/analyze/` | Auth, RBAC, serializers, upload limits, dashboard |
| Persistence | `CodeScanSubmission` stored in SQLite with the JSON report | Migrations workflow, audit trail, listing UI |
| SAST / AST | Python `ast` walk for `eval`, `exec`, `os.system`, `cursor.execute` | Tree-sitter + Semgrep / Bandit / SpotBugs / ESLint |
| ML ranking | scikit-learn RandomForest on a 4-row toy set | Labeled dataset + Precision / Recall / F1 |
| RAG | Exact CWE lookup in the seed JSON | Qdrant embeddings over OWASP / CWE / NIST |
| Agents | Deterministic CWE-78 rewrite with max 3 retries | Real LLM agents with typed contracts |
| Sandbox | Hardened `docker run` command builder; validation is a **string check** | Live container execution of four test suites |
| Workflow | Importable n8n JSON that posts to `http://localhost:8000/api/v1/analyze/` | HMAC webhook, retries, reporting |

---

## Architecture

```mermaid
flowchart LR
    Dev[Developer submission] --> API[DRF /api/v1/analyze/]
    API --> SAST[SAST + AST]
    API --> ML[ML risk prioritizer]
    SAST --> Loop[Closed-loop agents]
    ML --> Loop
    Loop --> RAG[OWASP / CWE / NIST RAG]
    Loop --> SBX[Isolated sandbox]
    SBX -->|fail, retry ≤ 3| Loop
    SBX -->|all 4 suites pass| DB[(SQLite CodeScanSubmission)]
    DB --> Report[JSON evidence report]
    N8N[n8n workflow] --> API
```

Pipeline status values currently emitted:

- `CLEAN_NO_FINDINGS`
- `VERIFIED_BY_SANDBOX`
- `UNVERIFIED_MAX_RETRIES`

---

## Repository layout

```text
securecode-ai-django-template/
├── manage.py
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── analyzer/
│   ├── models.py               # CodeScanSubmission
│   ├── views.py                # health + analyze
│   ├── urls.py
│   ├── tests.py
│   └── services/
│       ├── ast_sast.py
│       ├── ml_prioritizer.py
│       ├── rag_store.py
│       ├── agent_pipeline.py
│       ├── sandbox_runner.py
│       └── security_utils.py
├── rag_corpus/owasp_cwe_nist_seed.json
├── samples/                    # python_vuln, java_vuln, js_vuln
├── workflows/n8n_securecode_pipeline.json
├── docker-compose.yml          # Django + Qdrant + n8n
├── Dockerfile                  # python:3.15-slim
├── requirements.txt
├── .env.example
└── .gitignore
```

---

## Prerequisites

- Python 3.15 (Dockerfile uses `python:3.15-slim`; Django 6.1 supports Python 3.12–3.15)
- `pip`
- Optional: Docker + Docker Compose
- Optional: a local or free LLM endpoint (Ollama is the default in `.env.example`)

Pinned libraries in `requirements.txt`:

- `Django==6.1.4`
- `djangorestframework==3.18.3`
- `scikit-learn==1.6.0`
- `numpy==2.2.1`
- `qdrant-client==1.12.1`
- `httpx==0.28.1`

---

## Quickstart

```bash
git clone https://github.com/ChaoukiBayoudhi/securecode-ai-django-template.git
cd securecode-ai-django-template

cp .env.example .env
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python manage.py migrate
python manage.py test
python manage.py runserver 0.0.0.0:8000
```

Health check:

```bash
curl -s http://127.0.0.1:8000/api/v1/health/
```

Expected body:

```json
{"status": "ok", "framework": "Django 6.1.4"}
```

Full stack. Create `.env` first — Compose loads `env_file: .env`:

```bash
cp .env.example .env
docker compose up --build
```

| Service | URL |
| --- | --- |
| Django API | http://localhost:8000 |
| Django admin | http://localhost:8000/admin/ |
| Qdrant | http://localhost:6333 |
| n8n | http://localhost:5678 |

The starter Dockerfile runs `manage.py runserver`. That is acceptable for the exam lab. Switch to a production WSGI/ASGI server before any shared deployment.

Never commit a real `.env` or `db.sqlite3`. Both are gitignored.

---

## API

### `GET /api/v1/health/`

Liveness probe used by demos and n8n.

### `POST /api/v1/analyze/`

The view currently reads raw request fields (no DRF serializer yet):

```json
{
  "project_name": "python-lab",
  "language": "python",
  "filename": "app.py",
  "source_code": "import os\nos.system('id')\n"
}
```

If `source_code` is empty, the API returns HTTP 400:

```json
{"error": "source_code is required"}
```

Example:

```bash
curl -s http://127.0.0.1:8000/api/v1/analyze/ \
  -H "Content-Type: application/json" \
  -d '{
    "project_name": "python-lab",
    "language": "python",
    "filename": "app.py",
    "source_code": "import os\nos.system('\''id'\'')\n"
  }'
```

Successful scans return HTTP 201 with `scan_id` plus findings, ML scores, patches, validation results, and status. The same payload is stored on `CodeScanSubmission.report_json`.

The CWE-78 stub rewrite is intentionally incomplete: `os.system('id')` becomes `subprocess.run(['id')`. The dry-run sandbox still reports `VERIFIED_BY_SANDBOX` because it only checks that `os.system(` disappeared. Treat that status as a placeholder until live tests compile and execute the patched code.

Django REST Framework browsable API is available when `DEBUG=True`.

---

## Data model

`analyzer.models.CodeScanSubmission`:

| Field | Type | Notes |
| --- | --- | --- |
| `id` | UUID | Primary key |
| `project_name` | string ≤ 120 | Defaults to `untitled` in the view if omitted |
| `language` | `python` / `java` / `javascript` | Model choices exist; the view does not yet enforce them |
| `filename` | string ≤ 255 | Stored as submitted |
| `source_code` | text | Untrusted input — keep it out of logs and prompts as raw instructions |
| `status` | string ≤ 40 | Pipeline status |
| `report_json` | JSON | Full evidence report |
| `created_at` | datetime | Auto timestamp |

The starter now ships `analyzer/migrations/0001_initial.py`. Run `python manage.py migrate` before the first analyze call so SQLite has the `CodeScanSubmission` table.

---

## Sample vulnerable programs

| File | Weakness |
| --- | --- |
| `samples/python_vuln/app.py` | CWE-78 `os.system` |
| `samples/java_vuln/UserController.java` | CWE-89 concatenated `executeQuery` |
| `samples/js_vuln/server.js` | CWE-79 `innerHTML` |

Java and JavaScript analysis is still regex-based. The JavaScript stub currently labels `innerHTML` as CWE-78 — fix that mapping when you replace the stub.

---

## n8n workflow

Import `workflows/n8n_securecode_pipeline.json`.

Current nodes:

1. **Webhook** — `POST /webhook/securecode-submit`
2. **Analyze** — `POST http://localhost:8000/api/v1/analyze/`

When n8n itself runs in Docker Compose, `localhost` points at the n8n container, not Django. Change the Analyze URL to `http://django-api:8000/api/v1/analyze/` for the Compose network, then add HMAC verification with `verify_n8n_hmac`.

---

## Security RAG seed

`rag_corpus/owasp_cwe_nist_seed.json` currently indexes three notes:

| `doc_id` | CWE | Topic |
| --- | --- | --- |
| `OWASP-A03-CWE89` | CWE-89 | Parameterized SQL |
| `OWASP-A03-CWE78` | CWE-78 | Command injection |
| `OWASP-A03-CWE79` | CWE-79 | XSS / `innerHTML` |

`SecurityRAGStore.retrieve(cwe_id)` returns exact matches, or the whole seed if nothing matches. Replace this with Qdrant and cite retrieved IDs in every patch.

---

## Student roadmap

Search the tree for `TODO(student)`.

1. **Migrations + serializers** — add analyzer migrations, DRF serializers, language/filename validation, and size limits.
2. **Multi-language SAST/AST** — Tree-sitter plus Semgrep, Bandit, SpotBugs/PMD, and ESLint. Correct the JavaScript CWE mapping.
3. **ML evaluation** — train on a labeled set and report Precision, Recall, and F1.
4. **Real RAG** — ingest OWASP, CWE, and NIST SP 800-218 into Qdrant.
5. **Five agents** — split the roles, keep untrusted code out of system prompts, bound retries.
6. **Live sandbox** — execute the four test suites in a hardened container.
7. **Platform security** — replace `ALLOWED_HOSTS = ["*"]` and `DEBUG=True`, add authentication/RBAC, CSRF strategy for browser clients, rate limits, and Zip Slip defenses using `sanitize_submission_path`.
8. **n8n hardening** — Compose-correct service URL, HMAC, SSRF controls.
9. **Evidence UI** — list scans, show diffs, export SARIF/PDF.

---

## Hardening notes for this scaffold

These are intentional teaching gaps:

- `DEBUG` defaults to `True` and `ALLOWED_HOSTS` is `["*"]`.
- Analyze and health endpoints are unauthenticated.
- `DJANGO_SECRET_KEY` falls back to `dev-insecure-key-change-me`.
- Compose mounts `/var/run/docker.sock`.
- HMAC helpers exist but are not attached to the analyze view or the n8n webhook.
- Sandbox “validation” only checks whether `os.system(`, `eval(`, or `exec(` still appear in the candidate source.

---

## References

- [Django 6.1 documentation](https://docs.djangoproject.com/en/6.1/)
- [Django REST framework](https://www.django-rest-framework.org/)
- [OWASP Top 10](https://owasp.org/Top10/) and [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/)
- [MITRE CWE](https://cwe.mitre.org/)
- [NIST SP 800-218 SSDF](https://csrc.nist.gov/pubs/sp/800/218/final)
- [OWASP GenAI Security Project](https://genai.owasp.org/)
- [n8n docs](https://docs.n8n.io/) · [Qdrant](https://qdrant.tech/documentation/)

---

<p align="center">
  Université SESAME · Department of Computer Science &amp; Software Engineering · Tunis<br>
  ING5-SE 2026–2027 · SecureCode AI · Chaouki Bayoudhi
</p>
