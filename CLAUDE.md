# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

A real-time MiniMax API usage monitoring dashboard with an elegant web UI.

## Running

```bash
# Install dependencies
pip install -r requirements.txt

# Start the server
uvicorn main:app --host 0.0.0.0 --port 8000 --reload

# Open in browser
open http://localhost:8000
```

## Architecture

```
main.py              # FastAPI backend, serves /api/usage endpoint
templates/
  index.html         # Web dashboard (Jinja2 template)
static/
  style.css          # Dark theme CSS
```

### API Endpoints

- `GET /` - Returns the web dashboard HTML
- `GET /api/usage` - Returns JSON with all model usage data
- `GET /static/{file}` - Serves static assets

### Configuration

Create `config.py` from `config.py.example`:
```python
API_KEY = "your-api-key-here"
```

### Data Model

Each model in `/api/usage` response contains:
- `model_name` - Model identifier
- `current_interval_total/usage/remain` - Current billing interval stats
- `current_weekly_total/usage/remain` - Current week stats
- `interval_start/end` - Interval time range
- `weekly_start/end` - Week time range
