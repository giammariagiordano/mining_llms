#!/bin/bash
set -e
cd "$(dirname "$0")"

# On Windows, `python3` may resolve to a Microsoft Store stub that fails
# at runtime even though it's on PATH — probe it, don't just check PATH.
PYTHON=python3
if ! python3 --version >/dev/null 2>&1; then
  PYTHON=python
fi

if [ ! -d ".venv" ]; then
  echo "Creating virtual environment..."
  "$PYTHON" -m venv .venv
fi

# venv layout differs: bin/ on macOS/Linux, Scripts/ on native Windows Python.
if [ -f ".venv/bin/activate" ]; then
  source .venv/bin/activate
else
  source .venv/Scripts/activate
fi

pip install -r requirements.txt -q

echo ""
echo "Starting ML Smell Activity Analyzer..."
echo "Open: http://localhost:8000"
echo ""

python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload \
  --reload-dir backend --reload-dir frontend
