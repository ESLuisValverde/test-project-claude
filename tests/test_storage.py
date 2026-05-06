from pathlib import Path

import pytest

from tasktracker.storage import Storage


@pytest.fixture
def storage(tmp_path: Path) -> Storage:
    return Storage(path=tmp_path / "tasks.json")


def test_add_assigns_sequential_ids(storage: Storage) -> None:
    a = storage.add("first")
    b = storage.add("second")
    assert (a.id, b.id) == (1, 2)


def test_mark_done(storage: Storage) -> None:
    task = storage.add("write tests")
    storage.mark_done(task.id)
    [reloaded] = storage.load()
    assert reloaded.done is True


def test_remove(storage: Storage) -> None:
    storage.add("keep")
    target = storage.add("drop")
    storage.remove(target.id)
    titles = [t.title for t in storage.load()]
    assert titles == ["keep"]


def test_missing_task_raises(storage: Storage) -> None:
    with pytest.raises(KeyError):
        storage.mark_done(999)
