#!/usr/bin/env bash
set -euo pipefail

# Start the coding agent backend with langgraph dev using the local config.
# Usage: ./start_backend.sh

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT/coding_agent"

if [ ! -f ".env" ]; then
  echo "No .env found in coding_agent/. Please copy .env.example to .env and fill in keys."
  exit 1
fi

echo "Starting LangGraph dev server with coding_agent/langgraph.json..."
langgraph dev --config langgraph.json
