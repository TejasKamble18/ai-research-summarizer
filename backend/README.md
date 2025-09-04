# Backend (FastAPI)

## Run
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --port 8000
```

## Environment
- `OPENAI_API_KEY` (optional): enables abstractive summarization.
- `ALLOW_ORIGINS` (optional): comma‑separated list for CORS.

## API
- `POST /api/summarize` with body `{ "query": "quantum computing", "max_results": 5 }`
  - Returns `{ summary, papers: [{title, authors, link, abstract}], query }`
