# Pulse-Bridge

An AI healthcare accessibility platform with three tools in one place:

- **Medical report explainer** — upload a medical report and get a plain-language explanation in English and Urdu.
- **Blood donor matcher** — find compatible, nearby blood donors for a request, with donor contact details kept private until consent is given.
- **Doctor finder** — search verified medical specialists with filters and semantic (vector) search, grounded in the doctor records in this repo.

The platform explains reports and helps people find donors and doctors. It does not diagnose conditions or prescribe treatment.

## Tech stack

| Layer | Technology |
|---|---|
| Frontend | Next.js (App Router), React, TypeScript, Tailwind CSS, Framer Motion, Lucide icons |
| Backend | FastAPI (Python), Pydantic settings with startup environment validation |
| Database / auth / storage | Supabase (PostgreSQL, Auth, Storage, pgvector, Row Level Security) |
| AI services | Google Gemini for report vision/OCR, embeddings and bilingual explanations; optional OpenRouter fallback |

## Project structure

```text
Pulse-Bridge/
├── frontend/          # Next.js app (TypeScript)
├── backend/           # FastAPI app
│   ├── main.py        # API entrypoint
│   ├── core/          # Config, Supabase client, clinical guardrails
│   └── modules/       # report / donors / doctors features
├── supabase/
│   └── migrations/    # Database schema, RLS policies, storage setup
├── data/              # Doctor and blood donor datasets (CSV/XLSX)
├── docs/              # Architecture, API contracts, database schema, plans
├── tests/             # Backend tests (matcher, report explainer, doctor RAG, API)
└── .env.example       # Template for all environment variables
```

See `docs/ARCHITECTURE.md` for the full system design and `docs/API_CONTRACTS.md` for the REST API.

## Getting started

### 1. Environment variables

Copy the template and fill in your own keys (never commit real secrets):

```bash
cp .env.example backend/.env
```

The frontend needs its `NEXT_PUBLIC_*` values in `frontend/.env.local`. The backend validates required variables at startup and reports clearly if any are missing.

### 2. Backend

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

### 3. Frontend

```bash
cd frontend
npm install
npm run dev
```

### 4. Database

Apply the SQL files in `supabase/migrations/` in order to a Supabase project, then load the datasets from `data/` as described in `docs/DATABASE_SCHEMA.md`.

## Tests

```bash
pytest tests/
```
