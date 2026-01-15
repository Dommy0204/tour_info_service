#!/bin/bash
set -e

# Run initial data (this creates tables if not exist)
# It's safe to run multiple times as it checks if data exists
python initial_data.py

# Start the application
exec uvicorn main:app --host 0.0.0.0 --port 8000

