#!/usr/bin/env bash
set -euo pipefail

# Run a 10-task regression on Daytona. Requires DAYTONA_API_KEY and LangSmith creds.

if [ -z "${DAYTONA_API_KEY:-}" ]; then
  echo "DAYTONA_API_KEY not set; skipping regression."
  exit 1
fi

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

echo "Running Harbor regression on Daytona (10 tasks)..."
uv run harbor run \
  --agent-import-path deepagents_harbor:DeepAgentsWrapper \
  --dataset terminal-bench@2.0 \
  -n 10 \
  --jobs-dir jobs/terminal-bench \
  --env daytona
