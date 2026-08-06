import argparse

def build_parser() -> argparse.ArgumentParser:

  parser = argparse.ArgumentParser(
    prog="todo",
    description="📰 A Simple CLI Todo App",
    formatter_class=argparse.RawTextHelpFormatter,
    epilog=(
      "Example:\n"
      " python todo.py --add \"Buy groceries\"\n"
      " python todo.py ---list\n"
      " python todo.py ---list-one\n"
      " python todo.py --complete 1\n"
      " python todo.py --delete 1\n"
    )
  )

  parser.add_argument(
    "--add", "-a",
    metavar="TITLE",
    help="Add a new task",
  )

  parser.add_argument(
    "--list", "-l",
    action="store_true",
    help="List all tasks"
  )

  parser.add_argument(
    "--list-one", "-l-one",
    metavar="ID",
    type=int,
    help="List one task by ID"
  )

  parser.add_argument(
    "--complete", "-c",
    metavar="ID",
    type=int,
    help="Mark task as completed (by ID)",
  )

  parser.add_argument(
    "--delete", "-d",
    metavar="ID",
    type=int,
    help="Delete a task (by ID)",
  )

  return parser