import json
import os

from task import Task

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
      raw_data = json.load(f)
      