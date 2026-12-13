"""Small dependency-free task list CLI."""
import argparse
import json
from pathlib import Path


def load(path):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else []


def save(path, tasks):
    path.write_text(json.dumps(tasks, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main(argv=None):
    parser = argparse.ArgumentParser(description="Local task list")
    parser.add_argument("--file", type=Path, default=Path("tasks.json"))
    commands = parser.add_subparsers(dest="command", required=True)
    add = commands.add_parser("add")
    add.add_argument("title")
    commands.add_parser("list")
    args = parser.parse_args(argv)
    tasks = load(args.file)
    if args.command == "add":
        tasks.append({"id": max((t["id"] for t in tasks), default=0) + 1,
                      "title": args.title, "done": False})
        save(args.file, tasks)
    else:
        for task in tasks:
            print(f'{task["id"]}: {task["title"]} {"[done]" if task["done"] else "[open]"}')
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
