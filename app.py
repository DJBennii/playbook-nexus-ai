from fastapi import FastAPI, Request, Body
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import llm_agent
import ansible_runner
import os

app = FastAPI(title="AI Ansible Assistant")

# Ensure static and templates directories exist
os.makedirs("static", exist_ok=True)
os.makedirs("templates", exist_ok=True)

app.mount("/static", StaticFiles(directory="static"), name="static")

class GenerateRequest(BaseModel):
    prompt: str

class ExecuteRequest(BaseModel):
    playbook_yaml: str

@app.get("/", response_class=HTMLResponse)
async def index():
    # Read the index.html from static folder directly to avoid Jinja dependency if not needed,
    # but since it's an API fallback, we can just return the raw HTML string
    with open("static/index.html", "r", encoding="utf-8") as f:
        html_content = f.read()
    return HTMLResponse(content=html_content)

@app.post("/api/generate")
async def generate_playbook(req: GenerateRequest):
    """Generates an Ansible playbook YAML and reasoning using Ollama."""
    result = llm_agent.generate_playbook(req.prompt)
    return result

@app.post("/api/execute")
async def execute_playbook(req: ExecuteRequest):
    """Executes the given YAML string as an ansible playbook."""
    result = ansible_runner.run_playbook_sync(req.playbook_yaml)
    return result
