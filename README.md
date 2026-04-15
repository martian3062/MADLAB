# MADLAB

MADLAB is a modern quant research workstation built for hypothesis-driven market research, evidence collection, factor exploration, and experiment tracking.

It pairs a Django control plane with a fluid Next.js analyst UI, keeps reasoning on Groq-hosted models, uses Firecrawl and TinyFish for web operations, and leaves room for Chroma, Polars, DuckDB, and vectorbt as the quant and memory layers scale up.

## What It Is

MADLAB is designed as a research desk, not a marketing shell. The current scaffold already includes:

- a live Django + DRF backend
- a responsive Next.js workstation UI
- experiment creation and listing APIs
- a dashboard endpoint for live frontend hydration
- LangGraph workflow scaffolding for research pipelines
- Groq model policy wiring
- Firecrawl and TinyFish client stubs
- Chroma and quant service stubs for later expansion

## Core Stack

- Python 3.10 with `venv`
- Django
- Django REST Framework
- Next.js App Router
- LangGraph
- Groq-hosted models
  - `llama-3.3-70b-versatile` as default
  - `openai/gpt-oss-120b` as heavy fallback
  - `llama-3.1-8b-instant` as router/lightweight model
- Firecrawl for public web ingestion
- TinyFish for interactive browser operations
- ChromaDB for research memory
- Polars + DuckDB for quant data shaping
- vectorbt for simulation and backtesting

## Current Product Shape

The frontend is now a workstation-style UI with:

- left rail for workspace navigation, watchlist, and source stack
- central stage for live dashboard metrics, evidence stream, hypothesis composer, and experiment feed
- right rail for workflow routing, model policy, and execution stack visibility

The backend currently exposes:

- `GET /api/health/`
- `GET /api/dashboard/`
- `GET /api/stack/profile/`
- `GET /api/workflows/research-blueprint/`
- `GET /api/experiments/`
- `POST /api/experiments/`
- `GET /api/experiments/<id>/`
- `PATCH /api/experiments/<id>/`

## Repository Layout

Two top-level folders carry the app:

- `backend/`
  - Django config
  - API app
  - experiment and research models
  - service stubs for Groq, Firecrawl, TinyFish, Chroma, LangGraph, and quant modules
- `frontend/`
  - Next.js App Router UI
  - workstation page
  - live API fetch helper
  - hypothesis composer

## Environment

Create a root `.env` file from `.env.example`.

Important variables:

- `DJANGO_SECRET_KEY`
- `DJANGO_DEBUG`
- `DJANGO_ALLOWED_HOSTS`
- `DJANGO_CORS_ALLOWED_ORIGINS`
- `GROQ_API_KEY`
- `GROQ_MODEL_DEFAULT`
- `GROQ_MODEL_HEAVY`
- `GROQ_MODEL_ROUTER`
- `FIRECRAWL_API_KEY`
- `TINYFISH_API_KEY`
- `CHROMA_PATH`
- `NEXT_PUBLIC_API_BASE_URL`

The backend reads the root `.env` automatically during startup.

## Local Setup

1. Create the virtual environment:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Install the backend core:

   ```powershell
   python -m pip install --upgrade pip
   python -m pip install -r .\backend\requirements\dev.txt
   ```

3. Install the heavier optional integrations when needed:

   ```powershell
   python -m pip install -r .\backend\requirements\integrations.txt
   ```

   These are split out because large Windows installs for packages like SciPy, Plotly, and vectorbt can sometimes hit file-lock issues mid-install.

4. Install the frontend:

   ```powershell
   Set-Location .\frontend
   npm.cmd install
   Set-Location ..
   ```

5. Run migrations:

   ```powershell
   python .\backend\manage.py migrate
   ```

## Run The App

Backend:

```powershell
python .\backend\manage.py runserver 127.0.0.1:8000
```

Frontend:

```powershell
Set-Location .\frontend
npm.cmd run dev -- --hostname 127.0.0.1 --port 3000
```

Local URLs:

- frontend: `http://127.0.0.1:3000`
- backend: `http://127.0.0.1:8000`
- dashboard API: `http://127.0.0.1:8000/api/dashboard/`

## Development Notes

- The backend test suite currently covers the API smoke paths and experiment creation flow.
- The frontend is wired to the backend dashboard endpoint and experiment creation endpoint.
- Firecrawl, TinyFish, Chroma, and quant modules are scaffolded and ready for deeper integration work.
- The current UI is intentionally product-shaped already, so future work can stay focused on workflow depth instead of layout rewrites.

## Suggested Next Steps

1. Persist research artifacts into Django and Chroma together.
2. Trigger Firecrawl and TinyFish jobs from queued experiments.
3. Attach Groq reasoning passes to experiment lifecycle steps.
4. Add factor lab and backtest result views.
5. Introduce background job execution for longer research runs.

## Status

MADLAB currently boots locally, serves the workstation UI, passes backend tests, and builds successfully on the frontend.
