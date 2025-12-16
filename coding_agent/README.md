## Coding Agent Quickstart

本目录提供一个面向编码任务的 DeepAgents 部署，默认使用 GLM-4.6（OpenAI 协议）。

### 1. 准备环境
```bash
# 进入仓库根目录
cd coding_agent

# 准备环境变量（复制 .env.example 后填入密钥）
cp .env.example .env
```

需要的关键变量：
- `GLM_API_KEY`（或 `OPENAI_API_KEY`）：必填
- `GLM_API_BASE`：默认 `https://open.bigmodel.cn/api/coding/paas/v4`
- 可选：`LANGSMITH_API_KEY` 用于追踪，`TAVILY_API_KEY` 用于 web 搜索

### 2. 启动后端（LangGraph）
确保安装了 deepagents 及依赖（可以在仓库根用 uv/pip 安装 `libs/deepagents`）。
```bash
# 从仓库根目录启动（langgraph CLI 会读取 langgraph.json）
# 方式 A：直接运行
langgraph dev --config coding_agent/langgraph.json

# 方式 B：使用脚本（会检查 .env 是否存在）
./coding_agent/start_backend.sh
```
成功后终端会输出 API 地址（默认 2024 端口）。

### 3. 启动前端 UI
使用已有的 `deep-agents-ui`：
```bash
cd ../deep-agents-ui
yarn dev
# 在浏览器打开 http://localhost:3000
```
配置弹窗中填写：
- Deployment URL: `http://127.0.0.1:2024`
- Assistant ID: `coding`
- LangSmith API Key: 若需要追踪则填，否则留空

### 4. Agent 特性
- 强制 “读→改→测” 流程，默认工具：`ls/read/edit/write/glob/grep/execute/task/todos`。
- 额外工具：
  - `git_status` / `git_branch`：查看当前 Git 状态和分支。
  - `run_tests(command="npm test", timeout_seconds=300)`：在仓库根目录运行命令，超时与输出截断。
- 默认模型：GLM-4.6（可通过环境变量改 base/model/key）。
- 技能：`skills/coding/SKILL.md`（规划→读→改→测→总结的编码工作流提示）。

### 5. 使用建议
- 修改前先 read/ls，修改后尽量 run_tests 并总结输出。
- 若开启 HITL，写文件、执行命令、task delegation 时会请求批准。
- 输出过长会被截断；超长结果可写入文件再引用。

### 6. 远程沙箱（可选）
- Daytona: `DAYTONA_API_KEY=...`
- Runloop: `RUNLOOP_API_KEY=...`
- Modal: `MODAL_TOKEN_ID=...`, `MODAL_TOKEN_SECRET=...`
结合 Harbor/CLI 可选用上述凭据跑回归或远程执行。
