## Web Coding 产品规划（初版）

### 1. 产品目标
- 打造一个基于 DeepAgents 的代码助手，提供 Claude Code / Lovable 级体验：多轮对话、自动规划、读写代码、运行/测试、文件树与 diff 可视化。
- 支持本地和远程沙箱（可选），默认 OpenAI 协议 GLM-4.6。
- 关注安全性：写入/执行可配置 HITL 审批，文件作用域隔离。

### 2. 用户旅程（最小可用）
- 第一次使用：填写模型密钥/端点 → 选择本地或远程执行 → 加载项目 → 看到文件树和聊天框。
- 常规循环：用户提需求 → Agent 规划 TODO → 读代码 → 生成改动 → 运行测试/命令 → 展示 diff + 输出 → 用户确认写入。
- 记录：任务历史、工具轨迹、测试日志、项目记忆（可持久化）。

### 3. 核心功能里程碑
1) 交互层
   - 聊天 + 工具轨迹视图、文件树、diff/内联编辑预览、命令/测试输出面板。
   - 配置弹窗：模型、端点、API Key，执行模式（本地/沙箱），项目根目录。
2) Agent 能力
   - 默认工具：ls/read/edit/write/glob/grep/execute/task/todos。
   - 强约束提示词：必须先读后改，批量读文件，改后跑测试或 linter，生成可审查 diff。
   - 技能/剧本：代码生成、重构、调试、测试补全、文档查询。
3) 执行与安全
   - 本地执行：限定工作目录、资源限额；沙箱模式（modal/runloop/daytona 可选）。
   - HITL：对写文件、执行命令、外网访问、task delegation 可配置审批。
   - 日志与追踪：LangSmith 可选；本地日志面板默认开启。
4) 记忆与项目感知
   - `.deepagents/` 项目记忆：agent.md + skill 指令；支持持久化存储路由（/memories）。
   - Git 集成：状态/分支工具，提示提交信息建议。
5) 部署与评测
   - LangGraph 部署模板（docker/k8s）、前后端一键启动脚本。
   - Harbor/自建回归任务，覆盖代码编辑 + 测试执行场景。

### 4. 技术方案概览
- 后端：延用 `libs/deepagents`，默认模型 `GLM-4.6`（OpenAI 协议）。扩展：代码提示词、git 工具、测试命令封装、CompositeBackend（工作目录 → FS，/memories → Store）。
- 前端：基于 `deep-agents-ui`（Next.js + LangGraph SDK），新增文件树、diff 预览、命令输出 pane、可视化工具时间线、配置面板。
- CLI：基于 `deepagents-cli` 扩展编码技能包，提供本地工作流（无 UI 时使用）。

### 5. 近期迭代计划（建议顺序）
- Sprint 1：基础可用
  - 后端：提示词强化（读→改→测），添加 git status/branch 工具，测试命令封装，配置 GLM 端点。
  - 前端：配置弹窗、聊天 + 工具轨迹、文件树 + 只读预览、命令输出 pane。
  - 集成：一键启动脚本（langgraph dev + UI）。
- Sprint 2：审查与安全
  - Diff 预览与逐块应用，HITL 审批面板，资源限额/超时处理。
  - 记忆：`.deepagents` 读取与展示，/memories 路由持久化。
- Sprint 3：生产化
  - 远程沙箱支持，部署模板（docker/k8s），Harbor/自测用例。
  - 性能与稳定性：自动压缩长上下文、日志/追踪开关。

### 6. 配置依赖
- 模型：GLM-4.6（OpenAI 协议，base_url=https://open.bigmodel.cn/api/coding/paas/v4，API Key 必填）。
- 可选：Tavily（web 搜索）、LangSmith（追踪）、远程沙箱凭据（modal/runloop/daytona）。

### 7. 风险与注意
- 模型兼容性：确保工具调用/函数调用在 GLM 端点正常；必要时 fallback 策略。
- 文件写入安全：强制路径校验、HITL，避免跨目录写入。
- 资源控制：执行命令需超时与输出截断，避免长输出占用上下文。
