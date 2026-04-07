from google.cloud import firestore
import datetime

db = firestore.Client(project="hackethon-492406")

def create_task(title, due_date=None, status="pending"):
    ref = db.collection("tasks").document()
    data = {"id": ref.id, "title": title, "status": status,
            "due_date": due_date, "created_at": datetime.datetime.utcnow()}
    ref.set(data)
    return data

def list_tasks(status=None):
    ref = db.collection("tasks")
    if status:
        ref = ref.where("status", "==", status)
    return [d.to_dict() for d in ref.stream()]

def update_task(task_id, updates):
    db.collection("tasks").document(task_id).update(updates)
    return {"id": task_id, **updates}

def create_note(content, tags=[], pinned=False):
    ref = db.collection("notes").document()
    data = {"id": ref.id, "content": content, "tags": tags,
            "pinned": pinned, "created_at": datetime.datetime.utcnow()}
    ref.set(data)
    return data

def list_notes(pinned_only=False):
    ref = db.collection("notes")
    if pinned_only:
        ref = ref.where("pinned", "==", True)
    return [d.to_dict() for d in ref.stream()]

def create_event(title, start_time, end_time, attendees=[]):
    ref = db.collection("events").document()
    data = {"id": ref.id, "title": title, "start_time": start_time,
            "end_time": end_time, "attendees": attendees}
    ref.set(data)
    return data

def list_events():
    return [d.to_dict() for d in db.collection("events").stream()]

def save_workflow(workflow_id, result, status="complete"):
    db.collection("workflows").document(workflow_id).set({
        "id": workflow_id, "result": result, "status": status,
        "created_at": datetime.datetime.utcnow()
    })
