# Vue3 RAG Hybrid Search Application

A full-stack RAG (Retrieval-Augmented Generation) application with hybrid search, built with Vue 3 + FastAPI. Supports multi-user document management, AI-powered chat, and intelligent knowledge retrieval.

## Features

- **Hybrid RAG Search** — combines dense vector search with BM25 keyword search and reranking
- **Multi-model AI Chat** — supports OpenAI, Anthropic Claude, and other LLM providers via LiteLLM
- **Document Management** — upload PDFs, auto-chunk, embed, and index into per-user knowledge bases
- **Long-term Memory** — persistent conversation memory with semantic retrieval
- **Web Search Integration** — DuckDuckGo search augmentation for real-time information
- **User Authentication** — JWT-based auth with encrypted API key storage per user
- **Instruction Assistant** — customizable system prompts and AI behavior configuration
- **Rate Limiting & Caching** — built-in request rate limiting and semantic response caching
- **Modern UI** — Vue 3 + Element Plus + Tailwind CSS with responsive design

## Project Structure

```
vue3-rag-frontend2/
├── frontend/                  # Vue 3 + Vite frontend
│   ├── src/
│   │   ├── components/        # UI components (Chat, FileUpload, Config, etc.)
│   │   ├── views/             # Page views (Dashboard, Login, Register, etc.)
│   │   ├── stores/            # Pinia state management
│   │   ├── services/          # API service layer
│   │   ├── router/            # Vue Router configuration
│   │   └── composables/       # Reusable composition functions
│   ├── public/
│   └── package.json
│
├── backend/                   # FastAPI Python backend
│   ├── app/
│   │   ├── core/              # Auth, database, config, caching, rate limiting
│   │   ├── services/          # RAG engine, embeddings, chunking, memory
│   │   ├── api/               # API route handlers
│   │   └── models/            # Pydantic data models
│   ├── main.py                # Application entry point
│   ├── requirements.txt       # Python dependencies
│   └── .env.example           # Environment variable template
│
├── docs/                      # Architecture and API documentation
├── deployment/                # Docker and deployment configs
└── tests/                     # Integration tests
```

## Quick Start

### Prerequisites

- Node.js 18+
- Python 3.11+
- An API key for at least one LLM provider (OpenAI, Anthropic, etc.)

### 1. Backend

```bash
cd backend

# Create and activate virtual environment
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env and fill in your API keys

# Start the server
python -m uvicorn main:app --reload --port 8000
```

Backend available at: http://localhost:8000
API docs: http://localhost:8000/docs

### 2. Frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend available at: http://localhost:5173

## Configuration

### Backend (`backend/.env`)

```env
# LLM Providers (add the ones you use)
OPENAI_API_KEY=your_openai_api_key
ANTHROPIC_API_KEY=your_anthropic_api_key

# Security (required)
SECRET_KEY=your_jwt_secret_key
MASTER_ENCRYPTION_KEY=your_encryption_key   # generate with: python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"

# Database
DATABASE_TYPE=sqlite
DATABASE_URL=sqlite:///./data/database.db

# Application
ENVIRONMENT=development
DEBUG=true
```

### Frontend (`frontend/.env`)

```env
VITE_API_BASE_URL=http://localhost:8000
```

## Technology Stack

### Frontend
| Technology | Purpose |
|---|---|
| Vue 3 + Vite | UI framework and build tool |
| Element Plus | Component library |
| Tailwind CSS | Utility-first styling |
| Pinia | State management |
| Vue Router | Client-side routing |
| Axios | HTTP client |

### Backend
| Technology | Purpose |
|---|---|
| FastAPI | Web framework |
| SQLAlchemy + SQLite | Database ORM and storage |
| OpenAI / Anthropic / LiteLLM | LLM integration |
| DuckDB | Vector storage for RAG |
| rerankers + FlashRank | Search result reranking |
| PyJWT + bcrypt | Authentication |
| DuckDuckGo Search | Web search augmentation |

## API Overview

| Endpoint | Description |
|---|---|
| `POST /auth/register` | User registration |
| `POST /auth/login` | Login, returns JWT |
| `POST /chat` | Send message, get AI response (SSE streaming) |
| `POST /upload` | Upload document to knowledge base |
| `GET /documents` | List user's documents |
| `DELETE /documents/{id}` | Delete a document |
| `GET /config` | Get user AI configuration |
| `PUT /config` | Update AI model and behavior settings |

Full interactive docs at `/docs` when the backend is running.

## Development

### Run backend tests

```bash
cd backend
pytest tests/ -v
```

### Build frontend for production

```bash
cd frontend
npm run build
# Output in frontend/dist/
```

## Deployment

See [deployment/](./deployment/) for Docker Compose and manual deployment instructions.

## License

MIT License — see [LICENSE](./LICENSE) for details.
