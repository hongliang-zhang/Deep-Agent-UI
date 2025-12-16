from __future__ import annotations

from pathlib import Path

from dotenv import load_dotenv

# Load the repo-level .env if present so tests can use provided keys (GLM, etc.)
ROOT_ENV = Path(__file__).resolve().parents[2] / ".env"
if ROOT_ENV.exists():
    load_dotenv(ROOT_ENV)
