# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a beginner-friendly AI Agent learning project implementing a ReAct (Reasoning + Acting) pattern personal assistant. The Agent uses OpenAI-compatible APIs and demonstrates function calling capabilities through a simple tool system.

## Essential Commands

**Run the interactive agent:**
```bash
python main.py
```

**Run examples:**
Edit `examples/demo.py` to uncomment desired examples, then:
```bash
python examples/demo.py
```

**Setup:**
1. Copy `.env.example` to `.env`
2. Configure `API_BASE`, `API_KEY`, and `MODEL` in `.env`
3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Architecture

### Core Components

The codebase implements a **ReAct Agent** with these key layers:

1. **LLMClient** (`src/llm_client.py`): Wrapper for OpenAI-compatible APIs
   - Handles function calling via the `tools` parameter
   - Returns structured responses with `content` and `tool_calls`
   - Parses tool_calls in full OpenAI format: `{id, type, function: {name, arguments}}`

2. **Agent** (`src/agent.py`): Main orchestration logic
   - Implements reasoning-action loop (up to `max_iterations`)
   - Maintains conversation history in `self.messages`
   - Dynamically generates system prompt from available tools
   - Key method: `run(user_input)` - executes the full ReAct cycle

3. **Tool System**:
   - `src/tools.py`: Abstract tool framework (Tool class, ToolRegistry, @tool decorator)
   - `src/tools/builtin_tools.py`: Concrete implementations (calculator, datetime, weather, notes)

### Message Flow

```
system (prompt)
  ↓
user (input)
  ↓
assistant (with tool_calls) → tool (results)
  ↓
assistant (final response)
```

Critical: When an assistant message contains tool_calls, the next message(s) must be from tools with matching `tool_call_id` before the assistant can respond again.

### Adding New Tools

To add a new tool, update `src/tools/builtin_tools.py`:

1. Implement the function with proper type hints
2. Add its schema to `BUILTIN_TOOLS_SPECS` list (OpenAI function format)
3. Register the function in `TOOL_FUNCTIONS` dict

The schema must follow OpenAI's format with `type: "function"`, nested `function` object containing `name`, `description`, and `parameters` (JSON Schema).

### Path Handling

`main.py` appends `src/` to `sys.path` to enable direct imports (e.g., `from llm_client import LLMClient` instead of `from src.llm_client import LLMClient`). This pattern is used throughout the codebase.

## Common Issues

**Tool call format errors:** Ensure `tool_calls` include all required fields: `id`, `type`, and nested `function` object. The `_parse_response()` method in LLMClient must preserve the full structure.

**Missing .env variables:** The project uses `python-dotenv` to load `.env` at module import time in `llm_client.py`. Ensure the `.env` file exists before importing.

**Message content handling:** Always check if `response["content"]` is `None` before adding to messages - tool-only responses will not have content.
