from rich.console import Console
from rich.panel import Panel

from build_parser import build_parser
from todo_manager import TodoManager

console = Console()


def main():
  parser = build_parser()
  args = parser.parse_args()

  # Show help if no arguments are given
  if not any(vars(args).values()):
    console.print(Panel(
      "[bold white] CLI Todo App[/]\n\n"
      " [cyan]--add[/] [dim]\"Task name\"[/] Add a task\n"
      " [cyan]--list[/]        List all tasks\n"
      " [cyan]--list-one[/] [dim]ID[/]     List one task by ID\n"
      " [cyan]--complete[/] [dim]ID[/]     Mark done\n"
      " [cyan]--delete[/] [dim]ID[/]        Delete a task\n\n"
      "[dim]Run with [bold]--help[/] for full usages[/]",
      title="[bold bright_blue]📰 Todo App[/]",
      border_style="bright_blue",
    ))
    return

  manager = TodoManager()
  
  # Route each flag to the correct manager method
  if args.add:
    manager.add_task(args.add)

  if args.list:
    manager.list_tasks()

  if args.list_one:
    manager.list_one(args.list_one)

  if args.complete:
    manager.complete_task(args.complete)

  if args.delete:
    manager.delete_task(args.delete)



if __name__ == "__main__":
  main()