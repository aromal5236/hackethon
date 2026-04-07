from agents.base import BaseAgent
from tools.firestore import create_event, list_events

def _create_event(title: str, start_time: str, end_time: str, attendees: str = ""):
    """Create a calendar event with title, start_time, end_time (ISO format), and optional attendees."""
    att = [a.strip() for a in attendees.split(",")] if attendees else []
    return create_event(title, start_time, end_time, att)

def _list_events():
    """List all upcoming calendar events."""
    return list_events()

SYSTEM_PROMPT = """You are a calendar management agent.
You help users schedule events, check their calendar, and manage their time.
Always use tools to read and write calendar data. Be concise."""

calendar_agent = BaseAgent(
    name="CalendarAgent",
    system_prompt=SYSTEM_PROMPT,
    tools=[_create_event, _list_events]
)
