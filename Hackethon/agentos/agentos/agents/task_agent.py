from agents.base import BaseAgent
from tools.firestore import create_task, list_tasks, update_task

def _create_task(title: str, due_date: str = None):
    """Create a new task with a title and optional due date."""
    return create_task(title, due_date)

def _list_tasks(status: str = None):
    """List all tasks, optionally filtered by status: pending or done."""
    return list_tasks(status)

def _update_task(task_id: str, status: str):
    """Update a task's status to pending or done."""
    return update_task(task_id, {"status": status})

SYSTEM_PROMPT = """You are a task management agent. 
You help users create, list, and update tasks.
Always use the available tools to interact with the task database.
Be concise and confirm every action you take."""

task_agent = BaseAgent(
    name="TaskAgent",
    system_prompt=SYSTEM_PROMPT,
    tools=[_create_task, _list_tasks, _update_task]
)
