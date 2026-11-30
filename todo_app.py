"""A locally persisted to-do list, backed by SQLite."""
from __future__ import annotations

from datetime import date

import streamlit as st

from todo_storage import (
    add_task,
    clear_completed,
    delete_task,
    list_tasks,
    set_completed,
    update_task,
)

st.set_page_config(page_title="Everyday Tasks", page_icon="✓", layout="centered")
st.title("✓ Everyday Tasks")
st.caption("A simple to-do list that saves on this machine in a local SQLite database.")
st.info(
    "Storage is local to the machine running Streamlit (default file: "
    "`todo_tasks.sqlite3`). If deployed to a hosted service, its filesystem may be "
    "temporary or shared; this is intended for local use."
)

with st.form("new_task", clear_on_submit=True):
    st.subheader("Add a task")
    title = st.text_input("Task", placeholder="What needs doing?")
    notes = st.text_input("Notes (optional)")
    col1, col2 = st.columns(2)
    with col1:
        priority = st.selectbox("Priority", ["Low", "Normal", "High"], index=1)
    with col2:
        due = st.date_input("Due date (optional)", value=None)
    submitted = st.form_submit_button("Add task", type="primary", use_container_width=True)
    if submitted:
        if not title.strip():
            st.error("Enter a task title first.")
        else:
            add_task(title, notes, priority, due.isoformat() if due else None)
            st.success("Task saved.")
            st.rerun()

all_tasks = list_tasks()
completed_count = sum(task["completed"] for task in all_tasks)
metric1, metric2, metric3 = st.columns(3)
metric1.metric("Total", len(all_tasks))
metric2.metric("Active", len(all_tasks) - completed_count)
metric3.metric("Completed", completed_count)

st.divider()
col_a, col_b = st.columns([1, 2])
with col_a:
    status = st.selectbox("Show", ["All", "Active", "Completed"])
with col_b:
    query = st.text_input("Search tasks", placeholder="Search title or notes")

tasks = list_tasks(status, query)
if not tasks:
    st.write("No tasks here yet. Add one above to get started.")

for task in tasks:
    with st.container(border=True):
        row1, row2 = st.columns([0.09, 0.91])
        with row1:
            checked = st.checkbox(
                "Complete task", value=bool(task["completed"]),
                key=f"done_{task['id']}", label_visibility="collapsed",
            )
            if checked != bool(task["completed"]):
                set_completed(task["id"], checked)
                st.rerun()
        with row2:
            title_text = f"~~{task['title']}~~" if task["completed"] else f"**{task['title']}**"
            st.markdown(title_text)
            metadata = [task["priority"]]
            if task["due_date"]:
                due_date = date.fromisoformat(task["due_date"])
                metadata.append(f"Due {due_date.isoformat()}")
                if not task["completed"] and due_date < date.today():
                    metadata.append("⚠️ overdue")
            st.caption(" · ".join(metadata))
            if task["notes"]:
                st.write(task["notes"])
        edit_col, delete_col = st.columns([1, 1])
        with edit_col:
            with st.expander("Edit"):
                with st.form(f"edit_{task['id']}"):
                    new_title = st.text_input("Task", value=task["title"], key=f"title_{task['id']}")
                    new_notes = st.text_input("Notes", value=task["notes"], key=f"notes_{task['id']}")
                    priorities = ["Low", "Normal", "High"]
                    new_priority = st.selectbox(
                        "Priority", priorities, index=priorities.index(task["priority"]),
                        key=f"priority_{task['id']}",
                    )
                    default_due = date.fromisoformat(task["due_date"]) if task["due_date"] else None
                    new_due = st.date_input("Due date", value=default_due, key=f"due_{task['id']}")
                    if st.form_submit_button("Save changes"):
                        if not new_title.strip():
                            st.error("Task title cannot be empty.")
                        else:
                            update_task(
                                task["id"], new_title, new_notes, new_priority,
                                new_due.isoformat() if new_due else None,
                            )
                            st.rerun()
        with delete_col:
            if st.button("Delete", key=f"delete_{task['id']}", use_container_width=True):
                delete_task(task["id"])
                st.rerun()

if completed_count:
    st.divider()
    if st.button("Clear all completed tasks"):
        removed = clear_completed()
        st.success(f"Removed {removed} completed task(s).")
        st.rerun()
