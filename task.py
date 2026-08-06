from datetime import datetime

class Task:
  def __init__(
      self, 
      task_id: int, 
      title: str, 
      completed: bool = False, 
      created_at: str = None
    ):
    
    self.task_id = task_id
    self.title = title
    self.completed = completed

    self.created_at = created_at or datetime.now().strftime("%Y-%m-%d %H:%M")

  def to_dict(self) -> dict:
    return {
      "task_id": self.task_id,
      "title": self.title,
      "completed": self.completed,
      "created_at": self.created_at
    }

  @classmethod
  def from_dict(cls, data: dict):
    return cls(
      task_id = data["task_id"],
      title = data["title"],
      completed = data["completed"],
      created_at = data["created_at"]
    )

  def __repr__(self) -> str:
    status = "✅" if self.completed else "❌"
    return f"Task({status} #{self.task_id}: {self.title!r})"
