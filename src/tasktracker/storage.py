import json
import os
from pathlib import Path

from .task import Task

DEFAULT_PATH = Path.home() / ".tasktracker.json"


class Storage:
    def __init__(self, path: Path | None = None) -> None:
        env_path = os.environ.get("TASKTRACKER_FILE")
        self.path = path or (Path(env_path) if env_path else DEFAULT_PATH)

    def load(self) -> list[Task]:
        if not self.path.exists():
            return []
        raw = json.loads(self.path.read_text())
        return [Task.from_dict(item) for item in raw]

    def save(self, tasks: list[Task]) -> None:
        self.path.write_text(json.dumps([t.to_dict() for t in tasks], indent=2))

    def add(self, title: str) -> Task:
        tasks = self.load()
        next_id = max((t.id for t in tasks), default=0) + 1
        task = Task(id=next_id, title=title)
        tasks.append(task)
        self.save(tasks)
        return task

    def mark_done(self, task_id: int) -> Task:
        tasks = self.load()
        for task in tasks:
            if task.id == task_id:
                task.done = True
                self.save(tasks)
                return task
        raise KeyError(f"task {task_id} not found")

    def remove(self, task_id: int) -> None:
        tasks = self.load()
        remaining = [t for t in tasks if t.id != task_id]
        if len(remaining) == len(tasks):
            raise KeyError(f"task {task_id} not found")
        self.save(remaining)
