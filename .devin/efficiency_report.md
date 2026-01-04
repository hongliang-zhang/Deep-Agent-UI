# Efficiency Analysis Report for Deep-Agent-UI

This report documents several areas in the codebase where efficiency could be improved.

## 1. Repeated Diff Line Counting (file_ops.py)

**Location:** `libs/deepagents-cli/deepagents_cli/file_ops.py` lines 163-170, 210-222, 372-384

**Issue:** The code iterates over diff lines multiple times to count additions and deletions separately:

```python
additions = sum(
    1
    for line in diff.splitlines()
    if line.startswith("+") and not line.startswith("+++")
)
deletions = sum(
    1
    for line in diff.splitlines()
    if line.startswith("-") and not line.startswith("---")
)
```

This pattern appears three times in the file and iterates over the diff twice each time.

**Impact:** For large diffs, this doubles the iteration cost unnecessarily.

**Recommendation:** Create a helper function that counts both additions and deletions in a single pass:

```python
def count_diff_changes(diff: str) -> tuple[int, int]:
    additions = 0
    deletions = 0
    for line in diff.splitlines():
        if line.startswith("+") and not line.startswith("+++"):
            additions += 1
        elif line.startswith("-") and not line.startswith("---"):
            deletions += 1
    return additions, deletions
```

## 2. Duplicate Functions Across Modules (config.py and project_utils.py)

**Location:** 
- `libs/deepagents-cli/deepagents_cli/config.py` lines 63-113
- `libs/deepagents-cli/deepagents_cli/project_utils.py` lines 6-56

**Issue:** The functions `_find_project_root` and `_find_project_agent_md` are duplicated in both files with identical implementations.

**Impact:** Code duplication increases maintenance burden and risk of inconsistencies.

**Recommendation:** Keep the functions in `project_utils.py` and import them in `config.py`.

## 3. Tool Icons Dictionary Recreated on Every Call (execution.py)

**Location:** `libs/deepagents-cli/deepagents_cli/execution.py` lines 224-237

**Issue:** The `tool_icons` dictionary is defined inside the `execute_task` function, meaning it's recreated on every function call:

```python
async def execute_task(...):
    ...
    tool_icons = {
        "read_file": "...",
        "write_file": "...",
        ...
    }
```

**Impact:** Minor memory allocation overhead on each task execution.

**Recommendation:** Move `tool_icons` to module level as a constant.

## 4. Duplicated Middleware Setup (agent.py)

**Location:** `libs/deepagents-cli/deepagents_cli/agent.py` lines 394-417 vs 425-439

**Issue:** The middleware setup code for `AgentMemoryMiddleware` and `SkillsMiddleware` is nearly identical between local mode and sandbox mode branches.

**Impact:** Code duplication makes maintenance harder and increases risk of bugs when updating one branch but not the other.

**Recommendation:** Extract the common middleware setup code before the if/else branch.

## 5. Duplicated Code in FilesystemBackend (backends/filesystem.py)

**Location:** `libs/deepagents/deepagents/backends/filesystem.py` lines 90-194 (ls_info) and 421-480 (glob_info)

**Issue:** Both `ls_info` and `glob_info` methods have significant code duplication between virtual_mode and non-virtual_mode branches. The stat() calls and FileInfo construction are nearly identical.

**Impact:** Increases maintenance burden and risk of inconsistencies.

**Recommendation:** Extract common FileInfo construction logic into a helper method.

## 6. Multiple Iterations in format_diff_rich (ui.py)

**Location:** `libs/deepagents-cli/deepagents_cli/ui.py` lines 408-468

**Issue:** The function iterates through diff_lines twice - first to find max_line for width calculation, then to format each line.

**Impact:** For large diffs, this doubles the iteration cost.

**Recommendation:** Combine into a single pass or use a reasonable default width.

## Summary

| Issue | File | Impact | Effort to Fix |
|-------|------|--------|---------------|
| Repeated diff counting | file_ops.py | Medium | Low |
| Duplicate functions | config.py, project_utils.py | Low | Low |
| Tool icons recreation | execution.py | Low | Low |
| Duplicated middleware setup | agent.py | Low | Medium |
| Duplicated FileInfo construction | filesystem.py | Low | Medium |
| Multiple iterations in format_diff_rich | ui.py | Low | Low |

## Selected Fix

For this PR, I will fix Issue #1 (Repeated Diff Line Counting) as it has the highest impact-to-effort ratio and affects a hot path in file operations.
