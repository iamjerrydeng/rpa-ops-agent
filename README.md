# 🤖 RPA Operations Agent

A multi-tool AI agent built with **OpenAI GPT-4.1 function calling** and **PostgreSQL**, designed to monitor and manage RPA bot operations.

## Architecture

```
Streamlit UI → Agent Orchestrator → OpenAI GPT-4.1 (function calling)
                                          ↓
                                    Tool Registry
                                    ├── query_bot_runs
                                    ├── create_incident
                                    ├── check_vm_status
                                    ├── get_runbook
                                    └── send_notification
                                          ↓
                                  Service Layer → Repository Layer → PostgreSQL
```

### Design Patterns
- **Repository Pattern** — Database access abstracted behind clean interfaces
- **Service Layer** — Business logic separated from data access and agent orchestration
- **Pydantic Schemas** — Input validation and serialization at every boundary
- **Dependency Injection** — Database sessions injected, not imported globally
- **Tool Registry** — Agent tools defined declaratively and dispatched dynamically

## Quick Start

```bash
# 1. Clone and configure
cp .env.example .env          # Add your OPENAI_API_KEY

# 2. Start PostgreSQL
docker compose up -d

# 3. Create virtual environment
python -m venv .venv
source .venv/bin/activate     # Windows: .venv\Scripts\activate

# 4. Install dependencies
pip install -e ".[dev]"

# 5. Run the agent
streamlit run app/main.py

# 6. Run tests
pytest
```

## Project Structure

```
rpa-ops-agent/
├── app/
│   ├── agent/           # OpenAI orchestration & tool definitions
│   ├── db/              # SQLAlchemy engine, models
│   ├── repositories/    # Data access layer
│   ├── schemas/         # Pydantic validation models
│   ├── services/        # Business logic layer
│   ├── config.py        # Centralized configuration
│   ├── logging.py       # Structured logging setup
│   └── main.py          # Streamlit entry point
├── scripts/
│   ├── sql/             # Schema & seed SQL
│   └── seed.py          # Python seed script (alternative)
├── tests/               # pytest test suite
├── docker-compose.yml
└── pyproject.toml
```
