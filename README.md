# SecureCode AI — Django 6.1.4 & Python 3.15.3 Starter Template

Starter template for **Université SESAME (ING5-SE 2026–2027)** Final Exam: **SecureCode AI – Intelligent Multi-Agent Secure Code Review and Automated Vulnerability Remediation Platform**.

## Stack
- **Python:** 3.15.3
- **Django:** 6.1.4 + Django REST Framework
- **Workflow Automation:** `n8n` (`workflows/n8n_securecode_pipeline.json`)
- **Vector Store (RAG):** Qdrant (`rag_corpus/owasp_cwe_nist_seed.json`)
- **Isolated Sandbox:** Docker Sandboxes (`--network=none`, `--cap-drop=ALL`, `--read-only`, non-root)

## Quickstart
```bash
cp .env.example .env
pip install -r requirements.txt
python manage.py migrate
python manage.py test
python manage.py runserver 0.0.0.0:8000
```

Or with Docker Compose:
```bash
docker compose up --build
```

## Student Roadmap (`TODO(student)`)
1. Complete `analyzer/services/ast_sast.py` with Tree-sitter + Semgrep/SpotBugs/ESLint for Java & JavaScript.
2. Expand `analyzer/services/ml_prioritizer.py` with a labeled dataset and Precision/Recall/F1 evaluation.
3. Connect `analyzer/services/rag_store.py` to Qdrant with real embeddings and full OWASP/CWE/NIST corpora.
4. Connect `analyzer/services/agent_pipeline.py` to your LLM/multi-agent framework (LangGraph/CrewAI/Ollama/Groq).
5. Enable live container execution in `analyzer/services/sandbox_runner.py` (Docker / gVisor / Firecracker / Podman).
