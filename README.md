# Insurance Chat RAG

Internal AI chat application for insurance company employees, grounded on an internal markdown knowledge base using Retrieval-Augmented Generation (RAG).

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python + FastAPI |
| Frontend | React + Vite + Tailwind CSS |
| Database | PostgreSQL |
| Vector Store | Qdrant |
| LLM & Embeddings | NVIDIA NIM API |
| Infrastructure | Docker Compose |

## Prerequisites

- [Docker](https://docs.docker.com/get-docker/) (v20.10+)
- [Docker Compose](https://docs.docker.com/compose/install/) (v2.0+)

## Quick Start

1. **Clone the repository and navigate to it:**

   ```bash
   cd insurance-chat-rag
   ```

2. **Create your environment file:**

   ```bash
   cp .env.example .env
   ```

   Edit `.env` and fill in your real values (e.g., `NVIDIA_API_KEY`).

3. **Build and start all services:**

   ```bash
   docker compose up --build
   ```

   Add `-d` to run in detached mode.

## Verify Services

Once the containers are running, verify each service is healthy:

### Backend (FastAPI)

```bash
curl http://localhost:8000/health
# Expected: {"status":"ok"}
```

### PostgreSQL

```bash
docker compose exec postgres pg_isready -U insurance_user
# Expected: localhost:5432 - accepting connections
```

### Qdrant

```bash
curl http://localhost:6333/healthz
# Expected: healthy response
```

### Frontend (Vite dev server)

Open [http://localhost:5173](http://localhost:5173) in your browser — you should see the default Vite + React page.

## Project Structure

```
insurance-chat-rag/
├── backend/
│   ├── app/
│   │   ├── api/          # API route handlers (future)
│   │   ├── core/         # Config, security, settings (future)
│   │   ├── db/           # Database models & sessions (future)
│   │   ├── rag/          # RAG pipeline logic (future)
│   │   └── main.py       # FastAPI app entry point
│   ├── tests/            # Backend tests (future)
│   ├── requirements.txt  # Python dependencies
│   └── Dockerfile
├── frontend/
│   ├── src/              # React source code
│   └── Dockerfile
├── kb/                   # Markdown knowledge base files (future)
├── docker-compose.yml    # Service orchestration
├── .env.example          # Environment variable template
└── README.md
```

## Stopping Services

```bash
docker compose down
```

To also remove persisted data volumes:

```bash
docker compose down -v
```
