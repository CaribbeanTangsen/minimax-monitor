import os
import requests
from datetime import datetime, timezone
from typing import List, Dict, Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

app = FastAPI(title="MiniMax Usage Dashboard")

# API Configuration
API_URL = "https://www.minimaxi.com/v1/api/openplatform/coding_plan/remains"

# Load API key from environment variable or config.py
API_KEY = os.environ.get("API_KEY")
if not API_KEY:
    try:
        from config import API_KEY
    except ImportError:
        raise RuntimeError("API_KEY not set in environment and config.py not found.")

# Mount static files and templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


class ModelUsage(BaseModel):
    model_name: str
    current_interval_total: int
    current_interval_usage: int
    current_interval_remain: int
    current_weekly_total: int
    current_weekly_usage: int
    current_weekly_remain: int
    interval_start: str
    interval_end: str
    weekly_start: str
    weekly_end: str


class UsageResponse(BaseModel):
    models: List[ModelUsage]
    updated_at: str


def format_timestamp(ms: int) -> str:
    return datetime.fromtimestamp(ms / 1000, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def fetch_usage() -> Dict[str, Any]:
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    response = requests.get(API_URL, headers=headers)
    response.raise_for_status()
    return response.json()


def parse_model_data(data: Dict[str, Any]) -> List[ModelUsage]:
    models = []
    for item in data.get("model_remains", []):
        interval_total = item.get("current_interval_total_count", 0)
        interval_usage = item.get("current_interval_usage_count", 0)
        weekly_total = item.get("current_weekly_total_count", 0)
        weekly_usage = item.get("current_weekly_usage_count", 0)

        model = ModelUsage(
            model_name=item.get("model_name", "Unknown"),
            current_interval_total=interval_total,
            current_interval_usage=interval_usage,
            current_interval_remain=interval_total - interval_usage,
            current_weekly_total=weekly_total,
            current_weekly_usage=weekly_usage,
            current_weekly_remain=weekly_total - weekly_usage,
            interval_start=format_timestamp(item.get("start_time", 0)),
            interval_end=format_timestamp(item.get("end_time", 0)),
            weekly_start=format_timestamp(item.get("weekly_start_time", 0)),
            weekly_end=format_timestamp(item.get("weekly_end_time", 0)),
        )
        models.append(model)
    return models


@app.get("/api/usage", response_model=UsageResponse)
async def get_usage():
    try:
        data = fetch_usage()
        models = parse_model_data(data)
        return UsageResponse(
            models=models,
            updated_at=datetime.now(tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        )
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=f"API request failed: {str(e)}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/", response_class=HTMLResponse)
async def root():
    with open("templates/index.html", "r", encoding="utf-8") as f:
        return f.read()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
