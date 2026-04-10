# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

This is a Python CLI tool that monitors MiniMax API usage quotas in real-time. It polls the MiniMax API every 3 seconds and displays remaining quota for MiniMax-M* models with visual progress bars.

## Running

```bash
# Install dependencies
pip install -r requirements.txt

# Run the monitor
python main.py
```

**Note:** The API key is hardcoded in `main.py`. Create a `config.py` file (gitignored) to override it:
```python
API_KEY = 'your-key-here'
```

## Architecture

- `main.py` - Single-file application with:
  - `fetch_usage()` - Calls MiniMax API to get quota data
  - `filter_minimax_m_star()` - Filters response to MiniMax-M* models only
  - `display_usage()` - Renders TUI with ANSI-colored progress bars
  - `main()` - Event loop that refreshes every 3 seconds

## Key Files

- `main.py` - Entry point
- `requirements.txt` - Dependencies (only `requests`)
