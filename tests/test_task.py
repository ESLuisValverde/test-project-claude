from tasktracker.task import Task


def test_roundtrip() -> None:
    original = Task(id=7, title="ship it", done=True)
    restored = Task.from_dict(original.to_dict())
    assert restored == original
