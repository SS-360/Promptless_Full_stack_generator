"""
Simple runner script for Windows
Run this with: python run.py
"""

import sys
import os
from pathlib import Path

# Add app to path
sys.path.insert(0, os.path.dirname(__file__))

# Load .env BEFORE importing anything else
_env_path = Path(__file__).parent / ".env"
if _env_path.exists():
    with open(_env_path, encoding="utf-8", errors="ignore") as _f:
        for _line in _f:
            _line = _line.strip()
            if _line and not _line.startswith("#") and "=" in _line:
                _key, _val = _line.split("=", 1)
                os.environ.setdefault(_key.strip(), _val.strip())
    print(f"Loaded .env from: {_env_path}")
else:
    print(f"WARNING: .env not found at: {_env_path}")

if __name__ == "__main__":
    import uvicorn

    print("=" * 60)
    print("Promptless Backend Server")
    print("=" * 60)
    print("Server starting on http://127.0.0.1:8000")
    print("API docs available at http://127.0.0.1:8000/docs")
    print("=" * 60)
    print("\nPress Ctrl+C to stop the server\n")

    uvicorn.run(
        "app.main:app",
        host="127.0.0.1",
        port=8000,
        reload=True,
        log_level="info"
    )
