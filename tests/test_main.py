import pytest
from app.main import add_task, get_tasks, delete_task


@pytest.fixture(autouse=True)
def reset_tasks():
    get_tasks().clear()


def test_add_task():
    task = add_task("Learn DevSecOps")

    assert task["title"] == "Learn DevSecOps"
    assert task["completed"] is False


def test_add_empty_task():
    with pytest.raises(ValueError):
        add_task("")


def test_get_tasks():
    add_task("Task 1")
    add_task("Task 2")

    assert len(get_tasks()) == 2


def test_delete_task():
    task = add_task("Task to delete")

    result = delete_task(task["id"])

    assert result is True
    assert len(get_tasks()) == 0


def test_delete_nonexistent_task():
    assert delete_task(999) is False