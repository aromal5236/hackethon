import os
from agents.base import call_gemini
from agents.task_agent import task_agent
from agents.calendar_agent import calendar_agent
from agents.research_agent import research_agent

AGENTS = {
    "task": task_agent,
    "calendar": calendar_agent,
    "research": research_agent
}

def route_message(message: str) -> list:
    text = call_gemini(f"""Which agents should handle this message?
Choose one or more from: task, calendar, research
Reply with only a comma-separated list like: task,calendar
Message: {message}""").strip().lower()
    agents = [a.strip() for a in text.split(",")]
    return [a for a in agents if a in AGENTS] or ["task"]

def run_workflow(workflow_id: str, message: str) -> dict:
    selected = route_message(message)
    results = [AGENTS[a].run(message) for a in selected]
    combined = "\n\n".join([f"[{r['agent']}]: {r['result']}" for r in results])
    return {"workflow_id": workflow_id, "agents_used": selected, "result": combined}
