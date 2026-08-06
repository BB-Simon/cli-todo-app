import json
import os
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich import box

from task import Task

console = Console()

DATA_FILE = "todos.json"

class TodoManager:
  def __init__(self):
    self.tasks: list[Task] = []
    self.load()

  
  def load(self):
    if not os.path.exists(DATA_FILE):
      self.tasks = []
      return
    
    with open(DATA_FILE, 'r') as f:
      content = f.read().strip()

      if not content:
        self.tasks = []
        return

      raw_data = json.loads(content)

      self.tasks = [Task.from_dict(d) for d in raw_data]


  def save(self):
    data = [task.to_dict() for task in self.tasks]

    with open(DATA_FILE, 'w') as f:
      json.dump(data, f, indent=2)

  def _next_id(self) -> int:
    return max((t.task_id for t in self.tasks), default=0) + 1


  def add_task(self, title: str):
    task = Task(task_id=self._next_id(),title=title)
    self.tasks.append(task)
    self.save()

    console.print(
      Panel(f"[bold greeen]✅ Task added:[/] [white] {title}[/] "
            f"[dim](ID: #{task.task_id})[/]",
            border_style="green")
    )

  def delete_task(self, task_id: int):
    task = next((t for t in self.tasks if t.task_id == task_id), None)

    if task is None:
      console.print(f"[bold red] Task with ID #{task_id} not found![/]")
      return

    self.tasks.remove(task)
    self.save()

    console.print(
      Panel(f"[bold red] ❌ Task deleted:[/] [white] {task.title}[/]", border_style="red")
    )


  def complete_task(self, task_id: int):
    task = next((t for t in self.tasks if t.task_id == task_id), None)

    if task is None:
      console.print(f"[bold red] Task with ID #{task_id} not found![/]")
      return

    task.completed = True
    self.save()

    console.print(
      Panel(f"[bold green]✅ Task completed:[/] [white] {task.title}[/]", border_style="cyan")
    )

  def list_tasks(self, show_all: bool = True):
    if not self.tasks:
      console.print(
        Panel(f"[yellow]No tasks yet![/] Add one with [bold]--add \"task name\"[/]", 
              border_style="yellow", 
              title="📋 Todo List")
      )
      return

    table = Table(
      box=box.ROUNDED,
      border_style="bright_blue",
      header_style="bold bright_blue",
      title="📋 My Todo List",
      title_style="bold white",
      show_lines=True,
    )

    table.add_column("ID", style="dim", width=4, justify="center")
    table.add_column("Status", width=8, justify="center")
    table.add_column("Task", style="white", min_width=24)
    table.add_column("Created At", style="dim italic", width=16)

    for task in self.tasks:
      if task.completed:
        status_text = Text('✅ Done', style="bold green")
        title_text = Text(task.title, style="strike dim")
      else:
        status_text = Text('🔲 Todo', style="yellow")
        title_text = Text(task.title, style="white")

      table.add_row(
        str(task.task_id),
        status_text,
        title_text,
        task.created_at
      )

    console.print(table)

    total = len(self.tasks)
    done = sum(1 for t in self.tasks if t.completed)
    pending = total - done

    console.print(
      f" [dim]Todal: {total}  • "
      f"[green]Done: {done}[/]  • "
      f"[yellow]Pending: {pending}[/]"
    )


  def list_one(self, task_id: int):
    task = next((t for t in self.tasks if t.task_id == task_id), None)

    if task is None:
      console.print(f"Task not found with ID #{task_id}!", style="bold red")
      return

    console.print(f"Task #{task_id}:", style="bold green")
    console.print(f"  [bold]Title:[/] {task.title}")
    console.print(f"  [bold]Created At:[/] {task.created_at}")
    console.print(f"  [bold]Completed:[/] {'Yes' if task.completed else 'No'}")
    