import os
import httpx

PROJECT_ID = "hackethon-492406"
LOCATION = "us-central1"

def call_gemini(prompt: str) -> str:
    token = os.popen("gcloud auth print-access-token").read().strip()
    url = f"https://{LOCATION}-aiplatform.googleapis.com/v1/projects/{PROJECT_ID}/locations/{LOCATION}/publishers/google/models/gemini-2.0-flash-001:generateContent"
    payload = {"contents": [{"role": "user", "parts": [{"text": prompt}]}]}
    response = httpx.post(url, json=payload, headers={"Authorization": f"Bearer {token}"}, timeout=30)
    return response.json()["candidates"][0]["content"]["parts"][0]["text"]

class BaseAgent:
    def __init__(self, name: str, system_prompt: str, tools: list):
        self.name = name
        self.system_prompt = system_prompt

    def run(self, message: str) -> dict:
        result = call_gemini(f"{self.system_prompt}\n\nUser: {message}")
        return {"agent": self.name, "result": result}
