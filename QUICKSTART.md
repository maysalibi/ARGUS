# ARGUS — Quickstart (Windows)

## Option A — local dev (SQLite, no Docker, fastest)
```powershell
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000/docs for the interactive API (Swagger UI).
No ANTHROPIC_API_KEY needed — the assistant endpoint automatically uses the
mock LLM path (clearly marked `"source": "mock"` in responses).

To enable the real LLM path:
```powershell
$env:ANTHROPIC_API_KEY = "sk-ant-..."
uvicorn app.main:app --reload
```

## Option B — full stack via Docker Desktop
```powershell
docker compose up --build
```
Starts PostgreSQL + the API on port 8000. (Neo4j service is defined but
commented out — see docker-compose.yml comment; the knowledge-graph module
is not implemented in this slice yet.)

## Try it
```powershell
curl -X POST http://127.0.0.1:8000/reports/ -H "Content-Type: application/json" -d "{\"title\":\"Test\",\"raw_text\":\"APT28 used Cobalt Strike and exploited CVE-2023-23397.\"}"
# then POST /reports/{id}/process, GET /reports/{id}/claims, etc.
```

## Tests
```powershell
cd backend
pytest -q
```
