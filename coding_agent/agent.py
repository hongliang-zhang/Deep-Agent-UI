"""Coding Agent - LangGraph deployment for code editing workflows.

This agent is tailored for coding tasks:
- 强制读→改→测的工作流
- Git 状态与分支查看
- 运行测试/命令（带超时与输出截断）
"""

from __future__ import annotations

import os
import shlex
import subprocess
import textwrap
from pathlib import Path

from langchain_core.tools import tool
from langchain_openai import ChatOpenAI

from deepagents import create_deep_agent

# 根目录（假定 coding_agent 位于仓库根目录下）
REPO_ROOT = Path(__file__).resolve().parent.parent

CODING_SKILL_PATH = str(Path(__file__).resolve().parent / "skills" / "coding" / "SKILL.md")

# ----------------------------- #
# 工具定义
# ----------------------------- #


def _run_cmd(cmd: str, cwd: Path, timeout: int = 120) -> str:
    """Run a command with timeout, returning combined stdout/stderr (truncated)."""
    try:
        proc = subprocess.run(
            shlex.split(cmd),
            cwd=str(cwd),
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        output = proc.stdout + proc.stderr
        if len(output) > 8000:
            output = output[:8000] + "\n...[truncated]..."
        return f"cmd: {cmd}\ncode: {proc.returncode}\n{output}"
    except subprocess.TimeoutExpired:
        return f"cmd: {cmd}\nerror: timeout after {timeout}s"
    except FileNotFoundError:
        return f"cmd: {cmd}\nerror: command not found"
    except Exception as e:  # noqa: BLE001
        return f"cmd: {cmd}\nerror: {e}"


@tool
def git_status(path: str | None = None) -> str:
    """Show git status (short format) in the repo. path defaults to repo root."""
    cwd = Path(path) if path else REPO_ROOT
    return _run_cmd("git status -sb", cwd)


@tool
def git_branch(path: str | None = None) -> str:
    """Show current git branch and recent branches."""
    cwd = Path(path) if path else REPO_ROOT
    return _run_cmd("git branch --show-current", cwd) + "\n" + _run_cmd("git branch --list", cwd)


@tool
def run_tests(command: str = "npm test", path: str | None = None, timeout_seconds: int = 300) -> str:
    """Run tests/commands with timeout and truncated output.

    Args:
        command: The command to run (e.g., 'npm test', 'pytest -q', 'yarn test').
        path: Working directory (defaults to repo root).
        timeout_seconds: Max seconds before force timeout.
    """
    cwd = Path(path) if path else REPO_ROOT
    return _run_cmd(command, cwd, timeout=timeout_seconds)


# ----------------------------- #
# 模型配置
# ----------------------------- #


def _build_model() -> ChatOpenAI:
    """Use GLM-4.6 via OpenAI-compatible endpoint; allow overrides via env."""
    api_key = os.environ.get("GLM_API_KEY") or os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("GLM_API_KEY (or OPENAI_API_KEY) must be set.")

    base_url = os.environ.get("GLM_API_BASE", "https://open.bigmodel.cn/api/coding/paas/v4")
    model_name = os.environ.get("GLM_MODEL", "glm-4.6")
    return ChatOpenAI(model=model_name, api_key=api_key, base_url=base_url, temperature=0)


# ----------------------------- #
# 系统提示词
# ----------------------------- #

CODING_SYSTEM_PROMPT = textwrap.dedent(
    """
    你是一名代码助手，必须遵循“读→改→测”流程：
    - 任何修改前，先用 ls/read 了解文件；必要时批量读取。
    - 编辑时保持精确；优先用 edit，而不是写新文件。
    - 修改后尽量运行测试或最小可行命令（run_tests 或 execute），并总结输出。
    - 提供可审查的 diff/变更要点，注明测试结论。
    - 对未知路径先 ls；对 git 操作用 git_status/git_branch 了解当前状态。
    - 长输出需截断或写入文件（避免上下文爆炸）。
    - 对潜在危险操作，若 HITL 开启应请求批准。
    """
).strip()

# ----------------------------- #
# Agent 构建
# ----------------------------- #

agent = create_deep_agent(
    model=_build_model(),
    tools=[git_status, git_branch, run_tests],
    system_prompt=CODING_SYSTEM_PROMPT,
    middleware=[],
    subagents=None,
    name="coding-agent",
)

# Note: Skills are loaded at the LangGraph layer (see SKILL.md). Ensure the runtime
# reads project/global skills when running via CLI/UI.
