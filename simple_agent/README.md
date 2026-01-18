# Simple Agent - AI Agent 学习示例

一个适合初学者的AI Agent学习项目，实现了一个基于ReAct模式的个人助手Agent。

## 特性

- 🧠 **ReAct模式**：推理（Reasoning）+ 行动（Acting）
- 🔧 **工具调用**：支持Function Calling，可调用外部工具
- 💬 **多轮对话**：保持对话上下文
- 📚 **简单易懂**：代码结构清晰，适合学习
- 🎯 **实战导向**：包含完整的示例和文档

## 功能演示

Agent可以帮助你：
- 🧮 数学计算："125 * 37 是多少?"
- 🕐 时间查询："现在几点了?"
- 🌤️ 天气查询："北京今天天气怎么样?"
- 📝 笔记管理："帮我记一下：明天3点开会"

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置API

复制环境变量模板：
```bash
cp .env.example .env
```

编辑 `.env` 文件，填入你的API配置：

```env
# API地址（支持OpenAI或兼容格式的API）
API_BASE=https://api.openai.com/v1

# API密钥
API_KEY=sk-your-api-key-here

# 模型名称
MODEL=gpt-3.5-turbo
```

### 3. 运行交互式程序

```bash
python main.py
```

## 项目结构

```
simple_agent/
├── src/                          # 源代码
│   ├── agent.py                  # Agent核心类
│   ├── llm_client.py             # LLM客户端封装
│   ├── tools.py                  # 工具系统框架
│   └── tools/
│       └── builtin_tools.py      # 内置工具实现
├── examples/                     # 示例代码
│   └── demo.py                   # 使用示例
├── main.py                       # 主入口
├── requirements.txt              # 依赖列表
├── .env.example                  # 环境变量模板
├── config.example.yaml           # 配置文件模板
├── README.md                     # 本文件
└── TUTORIAL.md                   # 详细学习教程
```

## 核心概念

### ReAct模式

Agent的思考过程：
```
用户提问 → 理解意图 → 选择工具 → 执行工具 → 分析结果 → 回答用户
```

### 工具调用流程

1. LLM分析用户意图
2. 返回需要调用的工具和参数
3. 执行工具获取结果
4. 将结果返回给LLM
5. LLM基于结果生成最终答案

## 使用示例

### 基本使用

```python
from llm_client import LLMClient
from agent import Agent
import os

# 初始化
client = LLMClient(
    api_key=os.getenv("API_KEY"),
    api_base=os.getenv("API_BASE"),
    model=os.getenv("MODEL", "gpt-3.5-turbo")
)

agent = Agent(client)

# 对话
response = agent.chat("现在几点了?")
print(response)  # 现在是 2026-01-17 15:30:45
```

### 运行示例代码

编辑 `examples/demo.py`，取消注释想运行的示例：

```python
# example_basic_usage()      # 基本使用
# example_multi_turn()       # 多轮对话
# example_complex_task()     # 复杂任务
# example_reset_conversation()  # 重置对话
```

然后运行：
```bash
python examples/demo.py
```

## 扩展功能

### 添加新工具

在 `src/tools/builtin_tools.py` 中添加：

1. 定义工具函数：
```python
def your_tool(param: str) -> str:
    """工具功能描述"""
    # 实现工具逻辑
    return "结果"
```

2. 添加工具Schema：
```python
{
    "type": "function",
    "function": {
        "name": "your_tool",
        "description": "工具描述",
        "parameters": {
            "type": "object",
            "properties": {
                "param": {"type": "string", "description": "参数描述"}
            },
            "required": ["param"]
        }
    }
}
```

3. 注册到工具映射：
```python
TOOL_FUNCTIONS = {
    # ...
    "your_tool": your_tool,
}
```

详细说明请参考 [TUTORIAL.md](TUTORIAL.md)。

## 学习资源

- 📖 **详细教程**：查看 [TUTORIAL.md](TUTORIAL.md) 了解：
  - Agent核心概念
  - 代码详解
  - 实现原理
  - 扩展方向

## 常见问题

**Q: 支持哪些API？**
A: 支持OpenAI API或遵循OpenAI格式的API（如Azure OpenAI、各种国内大模型API）。

**Q: 如何更换模型？**
A: 在 `.env` 文件中修改 `MODEL` 参数，如 `gpt-4`、`gpt-3.5-turbo-16k` 等。

**Q: 工具调用失败怎么办？**
A: 检查工具函数是否正确注册，参数Schema是否定义正确。

**Q: 如何查看Agent的思考过程？**
A: 可以通过 `agent.get_history()` 查看完整的对话历史，包括工具调用。

## 许可证

MIT License

## 贡献

欢迎提交Issue和Pull Request！

---

**开始你的AI Agent学习之旅吧！** 🚀

如有问题，请查看 [TUTORIAL.md](TUTORIAL.md) 或提交Issue。
