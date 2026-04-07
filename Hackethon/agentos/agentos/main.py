from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uuid, os
from orchestrator import run_workflow
from tools.firestore import list_tasks, list_events, list_notes, save_workflow

app = FastAPI(title="AgentOS", version="1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class WorkflowRequest(BaseModel):
    message: str

@app.get("/health")
def health():
    return {"status": "ok", "project": "hackethon-492406"}

@app.post("/workflow")
def workflow(req: WorkflowRequest):
    wid = str(uuid.uuid4())
    result = run_workflow(wid, req.message)
    save_workflow(wid, result["result"])
    return result

@app.get("/tasks")
def get_tasks():
    return list_tasks()

@app.get("/events")
def get_events():
    return list_events()

@app.get("/notes")
def get_notes():
    return list_notes()

app.mount("/static", StaticFiles(directory="public"), name="static")

@app.get("/")
def frontend():
    return FileResponse("public/index.html")
