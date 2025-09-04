# AI Research Summarizer (Agent with Sources)

A minimal full‑stack project that takes a research query, fetches relevant papers (arXiv API), and generates a concise summary **with citations**. 
The backend exposes a REST API, and the frontend provides a simple UI to run queries and view results.

> This project is designed to be **portfolio‑ready** and easy to extend. You can add Semantic Scholar or OpenAlex later, or swap in a vector DB for RAG.

## Tech Stack
- **Backend:** FastAPI, Requests, Feedparser, python‑dotenv, OpenAI (for optional LLM summarization)
- **Frontend:** React (Vite)
- **Infra:** CORS enabled, environment‑driven config

---

## Quickstart

### 0) Prereqs
- Python 3.10+
- Node.js 18+
- (Optional) OpenAI API key for abstractive summaries

### 1) Backend
```bash
cd backend
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# edit .env and add OPENAI_API_KEY=your_key (optional)
uvicorn app.main:app --reload --port 8000
```

### 2) Frontend
```bash
cd ../frontend
npm install
# set API base if your backend isn't on localhost:8000
# echo "VITE_API_BASE=http://localhost:8000" > .env
npm run dev
```

Visit the frontend (usually http://localhost:5173), enter a topic (e.g., "LLM alignment 2024"), and run a search.

---

## Repo Structure
```
ai-research-summarizer/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── routers/summarize.py
│   │   ├── services/arxiv.py
│   │   └── utils/summarize.py
│   ├── requirements.txt
│   ├── .env.example
│   └── README.md
├── frontend/
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   └── src/
│       ├── App.jsx
│       ├── main.jsx
│       └── styles.css
└── docs/
    └── demo.png
```

---

## Notes
- If `OPENAI_API_KEY` is **not** set, the backend falls back to a lightweight extractive summary of paper abstracts (no external LLM call).
- To add Semantic Scholar: create a new service in `app/services/semantic_scholar.py` and plug it into the planner in `utils/summarize.py`.
- To deploy quickly: host backend on Render/railway, and the frontend on Vercel or Netlify.
"# ai-research-summarizer" 
