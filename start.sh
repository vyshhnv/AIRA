#!/bin/bash

echo "🚀 Starting Aira system..."

# Run scheduler in background
python scheduler.py &

# Run FastAPI server
uvicorn main:app --host 0.0.0.0 --port 8000