# CLAUDE_ZH.md

本文件为 Claude Code (claude.ai/code) 在此代码库中工作时提供指导。

## 项目概述

这是一个面向初学者的 AI Agent 学习项目，实现了基于 ReAct（推理+行动）模式的个人助手。该 Agent 使用兼容 OpenAI 的 API，通过简单的工具系统展示函数调用能力。

## 核心命令

**运行交互式 Agent：**
```bash
python main.py
```

**运行示例：**
编辑 `examples/demo.py` 取消注释想要运行的示例，然后：
```bash
python examples/demo.py
```

**环境配置：**
1. 复制 `.env.example` 为 `.env`
2. 在 `.env` 中配置 `API_BASE`、`API_KEY` 和 `MODEL`
3. 安装依赖：
```bash
pip install -r requirements.txt
```

## 架构设计

### 核心组件

代码库实现了 **ReAct Agent**，包含以下关键层次：

1. **LLMClient** (`src/llm_client.py`)：兼容 OpenAI 的 API 封装
   - 通过 `tools` 参数处理函数调用
   - 返回包含 `content` 和 `tool_calls` 的结构化响应
   - 解析 tool_calls 时保持完整的 OpenAI 格式：`{id, type, function: {name, arguments}}`

2. **Agent** (`src/agent.py`)：主要的编排逻辑
   - 实现推理-行动循环（最多 `max_iterations` 次）
   - 在 `self.messages` 中维护对话历史
   - 从可用工具动态生成系统提示词
   - 核心方法：`run(user_input)` - 执行完整的 ReAct 循环

3. **工具系统**：
   - `src/tools.py`：抽象工具框架（Tool 类、ToolRegistry、@tool 装饰器）
   - `src/tools/builtin_tools.py`：具体实现（计算器、时间、天气、笔记）

### 消息流转

```
system (系统提示词)
  ↓
user (用户输入)
  ↓
assistant (含 tool_calls) → tool (工具结果)
  ↓
assistant (最终回复)
```

**关键点**：当 assistant 消息包含 tool_calls 时，下一条消息必须是来自工具的、带有匹配 `tool_call_id` 的响应，然后 assistant 才能再次回复。

### 添加新工具

要添加新工具，需更新 `src/tools/builtin_tools.py`：

1. 实现工具函数（需要正确的类型注解）
2. 将其 schema 添加到 `BUILTIN_TOOLS_SPECS` 列表（OpenAI 函数格式）
3. 在 `TOOL_FUNCTIONS` 字典中注册函数

Schema 必须遵循 OpenAI 格式，包含 `type: "function"`、嵌套的 `function` 对象（包含 `name`、`description` 和 `parameters`，即 JSON Schema）。

### 路径处理

`main.py` 将 `src/` 添加到 `sys.path`，以支持直接导入（例如使用 `from llm_client import LLMClient` 而不是 `from src.llm_client import LLMClient`）。整个代码库都使用这种模式。

## 常见问题

**工具调用格式错误**：确保 `tool_calls` 包含所有必需字段：`id`、`type` 和嵌套的 `function` 对象。LLMClient 中的 `_parse_response()` 方法必须保留完整的结构。

**缺少 .env 变量**：项目使用 `python-dotenv` 在 `llm_client.py` 的模块导入时加载 `.env`。确保导入前 `.env` 文件已存在。

**消息内容处理**：在将内容添加到消息之前，始终检查 `response["content"]` 是否为 `None` - 仅工具调用的响应不会有 content。

## ReAct 循环详解

Agent 的核心逻辑在 `src/agent.py:84-154` 的 `run()` 方法中：

1. **添加用户消息**到历史
2. **循环**（最多 max_iterations 次）：
   - 调用 LLM，传入消息历史和工具列表
   - 检查响应是否包含 tool_calls
   - **如果有工具调用**：
     - 构建 assistant 消息（仅在有 content 时添加该字段）
     - 执行每个工具调用（从 `tool_call["function"]` 中提取 name 和 arguments）
     - 将工具结果作为 `role: "tool"` 的消息添加回历史
     - 继续循环，让 LLM 基于工具结果生成最终答案
   - **如果没有工具调用**：
     - 这是最终答案，返回给用户

这种模式允许 Agent 进行多步推理，每次使用一个或多个工具来收集信息，最后综合所有结果给出答案。
