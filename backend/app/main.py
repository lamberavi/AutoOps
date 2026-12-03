
from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime, timezone
from pathlib import Path
import json

app = FastAPI(
    title="AutoOps API",
    description="Intelligent Infrastructure Automation Platform",
    version="1.0.0"
)

LOG_FILE = Path(__file__).resolve().parents[1] / "logs" / "incidents.jsonl"
LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
LOG_FILE.touch(exist_ok=True)


class Alert(BaseModel):
    host_name: str
    service_name: str
    state: str
    output: str = ""


@app.get("/")
def home():
    return {
        "project": "AutoOps",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


@app.post("/api/v1/alerts")
def receive_alert(alert: Alert):
    incident = {
        "host_name": alert.host_name,
        "service_name": alert.service_name,
        "state": alert.state.upper(),
        "output": alert.output,
        "received_at": datetime.now(timezone.utc).isoformat()
    }

    with LOG_FILE.open("a", encoding="utf-8") as file:
        file.write(json.dumps(incident) + "\n")

    return {
        "message": "Alert received successfully",
        "incident": incident
    }


@app.get("/api/v1/incidents")
def get_incidents():
    incidents = []

    with LOG_FILE.open("r", encoding="utf-8") as file:
        for line in file:
            if line.strip():
                incidents.append(json.loads(line))

    return {
        "total": len(incidents),
        "incidents": incidents
    }

