#!/bin/bash

cd "$(dirname "$0")"

if [ ! -f config.py ]; then
    echo "config.py not found. Please copy config.py.example to config.py and configure your API key."
    exit 1
fi

exec uvicorn main:app --host 0.0.0.0 --port 8000
