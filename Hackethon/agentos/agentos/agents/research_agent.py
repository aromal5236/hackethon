from agents.base import BaseAgent
from tools.firestore import create_note

def _save_note(content: str, tags: str = "", pinned: bool = False):
    """Save a research note to the database with optional tags."""
    tag_list = [t.strip() for t in tags.split(",")] if tags else []
    return create_note(content, tag_list, pinned)

SYSTEM_PROMPT = """You are a research agent.
You summarise topics clearly and save important findings as notes.
When asked to research something, provide a clear summary and save it using the save_note tool."""

research_agent = BaseAgent(
    name="ResearchAgent",
    system_prompt=SYSTEM_PROMPT,
    tools=[_save_note]
)
