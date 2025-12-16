先启动后端 deep agent，再启动前端 UI。

1. 启动 deep agent（后端，2024 端口）：

cd /Users/zhanghongliang/Documents/deepagents/deepagents-quickstarts/deep_research
#（如果还没装依赖，先按 README 用 uv sync 一次）
langgraph dev
看到终端里有 API: http://127.0.0.1 (line 2024) 就 OK。

2. 启动 Deepagents UI（前端，3000 端口）：
打开一个新的终端：

cd /Users/zhanghongliang/Documents/deepagents/deep-agents-ui
npm run dev
日志里会显示：
Local: http://localhost (line 3000)

然后在浏览器里访问 http://localhost:3000，弹出的配置框里填：

Deployment URL: http://127.0.0.1:2024
Assistant ID: research
LangSmith API Key: 填你的 lsv2_pt_...