#!/usr/bin/env bash
set -euo pipefail

# Run a single Terminal Bench task locally via docker (smoke test).
# Prereqs: uv installed, docker available, LANGSMITH/ANTHROPIC keys in env or .env.

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

echo "Running Harbor docker smoke test (1 task)..."
uv run harbor run \
  --agent-import-path deepagents_harbor:DeepAgentsWrapper \
  --dataset terminal-bench@2.0 \
  -n 1 \
  --jobs-dir jobs/terminal-bench \
  --env docker
