import os
import sqlite3
import uuid
from datetime import datetime

DB_PATH = os.path.join(os.environ.get("DATA_DIR", "."), "tasks.db")


def get_db():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id TEXT PRIMARY KEY,
                agent_type TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'pending',
                task TEXT NOT NULL,
                context TEXT,
                result TEXT,
                error TEXT,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
        """)


def create_task(agent_type: str, task: str, context: str = None) -> str:
    task_id = str(uuid.uuid4())
    now = datetime.utcnow().isoformat()
    with get_db() as conn:
        conn.execute(
            "INSERT INTO tasks (id, agent_type, status, task, context, created_at, updated_at) VALUES (?, ?, 'pending', ?, ?, ?, ?)",
            (task_id, agent_type, task, context, now, now),
        )
    return task_id


def update_task(task_id: str, **kwargs):
    kwargs["updated_at"] = datetime.utcnow().isoformat()
    fields = ", ".join(f"{k} = ?" for k in kwargs)
    values = list(kwargs.values()) + [task_id]
    with get_db() as conn:
        conn.execute(f"UPDATE tasks SET {fields} WHERE id = ?", values)


def get_task(task_id: str) -> dict | None:
    with get_db() as conn:
        row = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
    return dict(row) if row else None
