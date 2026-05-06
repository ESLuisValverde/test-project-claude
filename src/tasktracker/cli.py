import argparse
import sys

from .storage import Storage


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="tasktracker", description="Tiny CLI task tracker.")
    sub = parser.add_subparsers(dest="command", required=True)

    add_p = sub.add_parser("add", help="Add a task")
    add_p.add_argument("title")

    sub.add_parser("list", help="List tasks")

    done_p = sub.add_parser("done", help="Mark a task as done")
    done_p.add_argument("task_id", type=int)

    rm_p = sub.add_parser("remove", help="Remove a task")
    rm_p.add_argument("task_id", type=int)

    args = parser.parse_args(argv)
    storage = Storage()

    if args.command == "add":
        task = storage.add(args.title)
        print(f"added #{task.id}: {task.title}")
    elif args.command == "list":
        tasks = storage.load()
        if not tasks:
            print("no tasks")
        for t in tasks:
            mark = "x" if t.done else " "
            print(f"[{mark}] {t.id}. {t.title}")
    elif args.command == "done":
        task = storage.mark_done(args.task_id)
        print(f"done #{task.id}: {task.title}")
    elif args.command == "remove":
        storage.remove(args.task_id)
        print(f"removed #{args.task_id}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
