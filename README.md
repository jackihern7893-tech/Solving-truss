# Solving-truss

An interactive truss analysis project and a separate local to-do list app.

## Truss analysis app

Run the existing truss interface with:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Local to-do list app

Start the separate to-do application with:

```bash
python -m pip install -r requirements.txt
python -m streamlit run todo_app.py
```

Tasks, notes, priorities, completion state, and optional due dates are persisted in the local SQLite file `todo_tasks.sqlite3`, created alongside the app the first time it runs. Set `TODO_DB_PATH` to choose another database path. The app is designed for local use; hosted Streamlit filesystem persistence depends on the hosting provider.

Run automated storage tests with:

```bash
python -m pytest
```
