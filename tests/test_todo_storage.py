from todo_storage import add_task, clear_completed, delete_task, list_tasks, set_completed, update_task


def test_tasks_persist_and_filter(tmp_path):
    db = tmp_path / "tasks.sqlite3"
    task_id = add_task("Write tests", "Storage test", "High", "2030-01-02", db)
    assert list_tasks(db_path=db)[0]["title"] == "Write tests"
    assert len(list_tasks("Active", db_path=db)) == 1
    set_completed(task_id, True, db)
    assert list_tasks("Active", db_path=db) == []
    assert list_tasks("Completed", db_path=db)[0]["completed"] == 1
    assert list_tasks(search="Storage", db_path=db)[0]["id"] == task_id


def test_update_delete_and_clear_completed(tmp_path):
    db = tmp_path / "tasks.sqlite3"
    first = add_task("Old title", db_path=db)
    second = add_task("Remove me", db_path=db)
    update_task(first, "Updated title", "notes", "Low", "2030-01-01", db)
    assert list_tasks(db_path=db)[0]["title"] == "Updated title"
    set_completed(first, True, db)
    assert clear_completed(db) == 1
    delete_task(second, db)
    assert list_tasks(db_path=db) == []


def test_rejects_empty_titles_and_invalid_priority(tmp_path):
    db = tmp_path / "tasks.sqlite3"
    try:
        add_task("   ", db_path=db)
    except ValueError:
        pass
    else:
        raise AssertionError("Expected empty title validation")
    try:
        add_task("Valid", priority="Urgent", db_path=db)
    except ValueError:
        pass
    else:
        raise AssertionError("Expected priority validation")
