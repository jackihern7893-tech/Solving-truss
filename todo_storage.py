"""Small SQLite-backed storage layer for the local Streamlit to-do app."""
from __future__ import annotations

import os
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

DEFAULT_DB_PATH = Path(__file__).with_name("todo_tasks.sqlite3")


def _connect(db_path: str | Path | None = None) -> sqlite3.Connection:
    path = Path(db_path or os.environ.get("TODO_DB_PATH", DEFAULT_DB_PATH)).expanduser()
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path, timeout=10)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def initialize(db_path: str | Path | None = None) -> None:
    """Create the task table when it does not yet exist."""
    with _connect(db_path) as conn:
        conn.execute(
            """CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL CHECK(length(trim(title)) > 0),
                notes TEXT NOT NULL DEFAULT '',
                priority TEXT NOT NULL DEFAULT 'Normal'
                    CHECK(priority IN ('Low', 'Normal', 'High')),
                due_date TEXT,
                completed INTEGER NOT NULL DEFAULT 0 CHECK(completed IN (0, 1)),
                created_at TEXT NOT NULL
            )"""
        )


def add_task(
    title: str,
    notes: str = "",
    priority: str = "Normal",
    due_date: str | None = None,
    db_path: str | Path | None = None,
) -> int:
    title = title.strip()
    if not title:
        raise ValueError("Task title cannot be empty.")
    if priority not in {"Low", "Normal", "High"}:
        raise ValueError("Priority must be Low, Normal, or High.")
    initialize(db_path)
    with _connect(db_path) as conn:
        cur = conn.execute(
            "INSERT INTO tasks(title, notes, priority, due_date, created_at) VALUES (?, ?, ?, ?, ?)",
            (title, notes.strip(), priority, due_date or None,
             datetime.now(timezone.utc).isoformat(timespec="seconds")),
        )
        return int(cur.lastrowid)


def list_tasks(
    status: str = "All", search: str = "", db_path: str | Path | None = None
) -> list[dict[str, Any]]:
    initialize(db_path)
    where: list[str] = []
    params: list[Any] = []
    if status == "Active":
        where.append("completed = 0")
    elif status == "Completed":
        where.append("completed = 1")
    elif status != "All":
        raise ValueError("Status must be All, Active, or Completed.")
    if search.strip():
        where.append("(title LIKE ? OR notes LIKE ?)")
        term = f"%{search.strip()}%"
        params.extend((term, term))
    clause = f"WHERE {' AND '.join(where)}" if where else ""
    with _connect(db_path) as conn:
        rows = conn.execute(
            f"SELECT * FROM tasks {clause} ORDER BY completed ASC, "
            "CASE priority WHEN 'High' THEN 0 WHEN 'Normal' THEN 1 ELSE 2 END, "
            "CASE WHEN due_date IS NULL THEN 1 ELSE 0 END, due_date, id DESC",
            params,
        ).fetchall()
        return [dict(row) for row in rows]


def set_completed(task_id: int, completed: bool, db_path: str | Path | None = None) -> None:
    initialize(db_path)
    with _connect(db_path) as conn:
        cur = conn.execute(
            "UPDATE tasks SET completed = ? WHERE id = ?", (int(completed), task_id)
        )
        if cur.rowcount == 0:
            raise KeyError(f"No task with id {task_id}.")


def update_task(
    task_id: int,
    title: str,
    notes: str = "",
    priority: str = "Normal",
    due_date: str | None = None,
    db_path: str | Path | None = None,
) -> None:
    title = title.strip()
    if not title:
        raise ValueError("Task title cannot be empty.")
    if priority not in {"Low", "Normal", "High"}:
        raise ValueError("Priority must be Low, Normal, or High.")
    initialize(db_path)
    with _connect(db_path) as conn:
        cur = conn.execute(
            "UPDATE tasks SET title = ?, notes = ?, priority = ?, due_date = ? WHERE id = ?",
            (title, notes.strip(), priority, due_date or None, task_id),
        )
        if cur.rowcount == 0:
            raise KeyError(f"No task with id {task_id}.")


def delete_task(task_id: int, db_path: str | Path | None = None) -> None:
    initialize(db_path)
    with _connect(db_path) as conn:
        conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))


def clear_completed(db_path: str | Path | None = None) -> int:
    initialize(db_path)
    with _connect(db_path) as conn:
        cur = conn.execute("DELETE FROM tasks WHERE completed = 1")
        return cur.rowcount
