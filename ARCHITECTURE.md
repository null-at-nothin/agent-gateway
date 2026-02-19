# agent-gateway

FastAPI service that runs AI agents as async background tasks.

## Overview

Accepts task requests via HTTP, queues them as background jobs, and provides status polling. No external queues or brokers — pure asyncio + SQLite.

## Stack

- **Runtime**: Python 3.12, FastAPI, uvicorn
- **AI**: Anthropic SDK (`claude-opus-4-5`)
- **Concurrency**: asyncio + ThreadPoolExecutor (blocking SDK calls)
- **Storage**: SQLite (`tasks.db`) via raw SQL

## Directory Structure

```
agent-gateway/
├── main.py              # App entrypoint, GET /tasks/{task_id}
├── database.py          # SQLite helpers (init, create, update, get)
├── runner.py            # Background coroutine that runs agents
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── agents/
│   ├── base.py          # BaseAgent: Anthropic tool-use loop
│   ├── normal.py        # All tools (bash + files + search)
│   ├── coding.py        # Bash + file tools only
│   └── research.py      # Web search + fetch only
├── routers/
│   ├── normal.py        # POST /tasks/normal
│   ├── coding.py        # POST /tasks/coding
│   └── research.py      # POST /tasks/research
└── tools/
    ├── bash.py          # Shell execution
    ├── file_tools.py    # read_file, write_file, list_directory
    └── search.py        # web_search (DuckDuckGo), fetch_url
```

## API

### Submit a task
```
POST /tasks/{normal|coding|research}
Content-Type: application/json

{ "task": "string", "context": "optional string" }

→ { "task_id": "uuid" }
```

### Poll task status
```
GET /tasks/{task_id}

→ {
    "task_id": "uuid",
    "agent_type": "normal|coding|research",
    "status": "pending|running|done|failed",
    "result": "string or null",
    "error": "string or null",
    "created_at": "ISO8601",
    "updated_at": "ISO8601"
  }
```

## Agent Types

| Type     | Tools                                          |
|----------|------------------------------------------------|
| normal   | bash, read_file, write_file, list_directory, web_search, fetch_url |
| coding   | bash, read_file, write_file, list_directory    |
| research | web_search, fetch_url                          |

## Concurrency Model

1. Route handler creates DB record (status=`pending`), fires `asyncio.create_task`
2. Runner coroutine sets status=`running`, calls `loop.run_in_executor(None, agent.run, ...)`
3. Agent runs in thread pool (blocking Anthropic SDK calls), iterates tool-use loop
4. Runner writes `done`/`failed` + result/error back to SQLite

## Environment Variables

| Variable          | Description                          |
|-------------------|--------------------------------------|
| `ANTHROPIC_API_KEY` | Required. Anthropic API key.       |
| `DATA_DIR`        | Directory for tasks.db (default: `.`) |

## Running

```bash
# Local
ANTHROPIC_API_KEY=sk-... uvicorn main:app --reload

# Docker
ANTHROPIC_API_KEY=sk-... docker compose up --build
```
