---
name: coding
description: Use for coding tasks: plan, read, edit, test, summarize changes.
---

## When to use
- Any request涉及代码修改/调试/测试/重构/文档补全。
- 适用于本地或远程仓库（遵循执行模式配置）。

## Workflow
1) 规划
   - 用 `write_todos` 将需求拆成 3-7 个步骤（含读→改→测）。
   - 先 `ls` 再 `read_file`（分页 limit=200 左右），批量读取相关文件。
2) 修改
   - 优先 `edit_file`，只在必要时 `write_file` 新建。
   - 提供精确 old_string，保持缩进/空格；多处替换用 `replace_all`.
3) 测试/命令
   - 修改后调用 `run_tests` 或最小化 `execute`（带超时）；输出过长写入文件或摘要。
   - 如执行模式为 sandbox，遵循安全限制。
4) 总结
   - 说明改动点 + 受影响文件 + 测试结果（通过/未跑/失败）。

## Guardrails
- 未读文件前禁止编辑；避免大段生成，逐步改+测。
- 不要乱动无关文件；写入路径需合法，避免跨目录。
- 对危险命令/外网操作遵循 HITL（如启用）。
