# AI Agent 学习教程

> 本教程适合AI Agent初学者，通过实践项目理解Agent的核心概念和实现原理

## 目录
1. [什么是AI Agent](#什么是ai-agent)
2. [核心概念](#核心概念)
3. [项目架构](#项目架构)
4. [代码详解](#代码详解)
5. [运行示例](#运行示例)
6. [扩展学习](#扩展学习)

---

## 什么是AI Agent

### 定义
**AI Agent（人工智能代理）** 是一个能够：
- **感知环境**：理解用户输入或外部信息
- **推理决策**：分析问题并制定行动计划
- **执行行动**：调用工具或API完成任务
- **学习改进**：根据反馈优化表现

的自主智能系统。

### Agent vs 传统Chatbot

| 特性 | 传统Chatbot | AI Agent |
|------|-------------|----------|
| 能力 | 对话交流 | 对话+行动 |
| 工具使用 | ❌ | ✅ 可调用外部工具 |
| 决策能力 | 简单回复 | 多步推理规划 |
| 自主性 | 被动回答 | 主动执行 |

### 经典模式：ReAct

**ReAct = Reasoning（推理） + Acting（行动）**

```
用户输入 → 推理（需要什么工具）→ 行动（调用工具）→ 观察（获取结果）→ 回答用户
```

**示例流程**：
```
用户: "北京今天天气怎么样?"

┌─ 推理阶段
│  Agent思考: 用户想知道天气 → 需要调用天气工具
│
├─ 行动阶段
│  Agent调用: get_weather(city="北京")
│
├─ 观察阶段
│  工具返回: "北京今天晴朗，温度15度"
│
└─ 回答阶段
   Agent回复: "北京今天天气晴朗，温度15度，很适合出行！"
```

---

## 核心概念

### 1. LLM（大语言模型）
- Agent的"大脑"
- 负责理解意图、推理决策
- 我们使用OpenAI API或兼容服务

### 2. 工具（Tools）
- Agent可以调用的函数
- 扩展LLM的能力边界
- 例如：计算器、天气API、数据库查询

### 3. Function Calling
- OpenAI提供的机制
- 让LLM能够结构化地调用工具
- 流程：
  ```
  LLM分析意图 → 返回工具名称和参数 → 执行工具 → 将结果返回给LLM → 生成最终回答
  ```

### 4. 提示词工程
- 设计合适的系统提示词
- 告诉Agent：它是谁、能做什么、如何工作

---

## 项目架构

```
simple_agent/
│
├── src/                          # 源代码
│   ├── agent.py                  # Agent核心类
│   ├── llm_client.py             # LLM客户端封装
│   ├── tools.py                  # 工具系统框架
│   └── tools/
│       └── builtin_tools.py      # 内置工具实现
│
├── examples/                     # 示例代码
│   └── demo.py                   # 使用示例
│
├── main.py                       # 主入口（交互式对话）
├── requirements.txt              # 依赖列表
├── .env.example                  # 环境变量模板
└── config.example.yaml           # 配置文件模板
```

### 核心文件说明

#### `llm_client.py` - LLM客户端
```python
# 封装OpenAI API调用
class LLMClient:
    - chat(): 发送消息，支持Function Calling
    - _parse_response(): 解析LLM响应
```

#### `tools.py` - 工具系统
```python
# 工具定义和管理
class Tool:           # 单个工具
class ToolRegistry:   # 工具注册表
@tool                # 装饰器：快速定义工具
```

#### `agent.py` - Agent核心
```python
# ReAct Agent实现
class Agent:
    - run(): 执行推理-行动循环
    - chat(): 对话接口
    - reset(): 重置对话
```

---

## 代码详解

### 1. LLM客户端 (`llm_client.py`)

#### 初始化
```python
client = LLMClient(
    api_base="https://api.openai.com/v1",  # API地址
    api_key="sk-xxx",                       # API密钥
    model="gpt-3.5-turbo",                  # 模型
    temperature=0.7                          # 创造性程度
)
```

#### 发送消息
```python
response = client.chat(
    messages=[
        {"role": "system", "content": "你是一个助手"},
        {"role": "user", "content": "你好"}
    ],
    tools=tool_specs  # 可用工具列表
)
```

#### 响应格式
```python
{
    "content": "你好！有什么可以帮你的？",  # 文本回复
    "tool_calls": [                        # 工具调用（如果有）
        {
            "id": "call_xxx",
            "name": "get_weather",
            "arguments": '{"city": "北京"}'
        }
    ]
}
```

### 2. 工具定义 (`tools/builtin_tools.py`)

#### 定义工具函数
```python
def get_weather(city: str) -> str:
    """获取天气信息"""
    # 实际应用中调用真实API
    return f"{city}今天晴朗，温度15度"
```

#### 定义工具Schema（OpenAI格式）
```python
tool_spec = {
    "type": "function",
    "function": {
        "name": "get_weather",              # 工具名
        "description": "获取城市天气信息",    # 描述（给LLM看）
        "parameters": {                      # 参数定义
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "城市名称"
                }
            },
            "required": ["city"]
        }
    }
}
```

#### 执行工具
```python
arguments = {"city": "北京"}
result = execute_tool("get_weather", arguments)
# result = "北京今天晴朗，温度15度"
```

### 3. Agent核心 (`agent.py`)

#### 初始化
```python
agent = Agent(
    llm_client=client,
    name="小助手",
    description="我可以帮你计算、查天气等",
    max_iterations=5  # 最多执行5次工具调用
)
```

#### 推理-行动循环
```python
def run(self, user_input: str) -> str:
    # 1. 添加用户消息到历史
    self.messages.append({"role": "user", "content": user_input})

    # 2. 循环执行（最多max_iterations次）
    for iteration in range(self.max_iterations):
        # 2.1 调用LLM
        response = self.llm_client.chat(
            messages=self.messages,
            tools=self.tools
        )

        # 2.2 检查是否需要调用工具
        if response["tool_calls"]:
            # 执行工具并添加结果到消息历史
            for tool_call in response["tool_calls"]:
                result = execute_tool(
                    tool_call["name"],
                    json.loads(tool_call["arguments"])
                )
                self.messages.append({
                    "role": "tool",
                    "content": result
                })
            # 继续循环，让LLM基于工具结果生成最终答案
            continue
        else:
            # 2.3 没有工具调用，说明是最终答案
            return response["content"]
```

#### 消息历史示例
```python
[
    # 系统提示
    {"role": "system", "content": "你是一个助手..."},

    # 用户输入
    {"role": "user", "content": "北京天气怎么样?"},

    # Agent决定调用工具
    {
        "role": "assistant",
        "content": None,
        "tool_calls": [{
            "name": "get_weather",
            "arguments": '{"city": "北京"}'
        }]
    },

    # 工具返回结果
    {
        "role": "tool",
        "content": "北京今天晴朗，温度15度"
    },

    # Agent基于结果回答
    {
        "role": "assistant",
        "content": "北京今天天气晴朗，温度15度，很适合出行！"
    }
]
```

---

## 运行示例

### 安装依赖
```bash
pip install -r requirements.txt
```

### 配置API

1. 复制环境变量模板
```bash
cp .env.example .env
```

2. 编辑 `.env` 文件
```env
API_BASE=https://api.openai.com/v1  # 或其他兼容API
API_KEY=sk-your-api-key-here
MODEL=gpt-3.5-turbo
```

### 运行交互式程序
```bash
python main.py
```

**示例对话**：
```
👤 你: 现在几点了?
🤖 助手: 现在是 2026-01-17 15:30:45

👤 你: 帮我算一下 125 乘以 37
🤖 助手: 125 乘以 37 等于 4625

👤 你: 北京今天天气怎么样?
🤖 助手: 北京今天多云，温度12度，建议你穿件外套。

👤 你: 记下来：今天天气不错，适合散步
🤖 助手: 已保存笔记: 今天天气不错，适合散步
```

### 运行示例代码
编辑 `examples/demo.py`，取消注释想运行的示例：
```python
example_basic_usage()  # 基本使用
example_multi_turn()   # 多轮对话
example_complex_task() # 复杂任务
example_reset_conversation()  # 重置对话
```

然后运行：
```bash
python examples/demo.py
```

---

## 扩展学习

### 如何添加新工具

#### 步骤1: 实现工具函数
在 `src/tools/builtin_tools.py` 中添加：

```python
def send_email(to: str, subject: str, body: str) -> str:
    """
    发送邮件

    Args:
        to: 收件人邮箱
        subject: 邮件主题
        body: 邮件内容

    Returns:
        发送结果
    """
    # 实际实现中调用邮件API
    return f"邮件已发送至 {to}"
```

#### 步骤2: 添加工具Schema
在 `BUILTIN_TOOLS_SPECS` 中添加：

```python
{
    "type": "function",
    "function": {
        "name": "send_email",
        "description": "发送邮件给指定收件人",
        "parameters": {
            "type": "object",
            "properties": {
                "to": {
                    "type": "string",
                    "description": "收件人邮箱地址"
                },
                "subject": {
                    "type": "string",
                    "description": "邮件主题"
                },
                "body": {
                    "type": "string",
                    "description": "邮件内容"
                }
            },
            "required": ["to", "subject", "body"]
        }
    }
}
```

#### 步骤3: 注册工具映射
在 `TOOL_FUNCTIONS` 中添加：

```python
TOOL_FUNCTIONS = {
    # ... 其他工具
    "send_email": send_email,
}
```

完成！现在Agent可以使用新工具了。

### 进阶方向

#### 1. 增加记忆能力
```python
# 使用向量数据库存储长期记忆
class AgentWithMemory(Agent):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.memory = []  # 或使用向量数据库

    def save_to_memory(self, information: str):
        """保存重要信息到记忆"""
        self.memory.append(information)

    def recall(self, query: str) -> str:
        """从记忆中检索相关信息"""
        # 实现语义搜索
        pass
```

#### 2. 任务规划（Planning）
```python
# 在行动前先制定完整计划
def plan_before_action(self, task: str) -> List[str]:
    """制定任务计划"""
    prompt = f"""
    请为以下任务制定执行计划：
    {task}

    请逐步列出需要执行的步骤。
    """
    response = self.llm_client.chat([{"role": "user", "content": prompt}])
    return parse_plan(response["content"])
```

#### 3. 多Agent协作
```python
# 不同Agent负责不同任务
class CalculatorAgent(Agent):
    """专门处理计算的Agent"""
    pass

class WeatherAgent(Agent):
    """专门处理天气的Agent"""
    pass

class CoordinatorAgent(Agent):
    """协调其他Agent的调度器"""
    def __init__(self):
        self.sub_agents = {
            "calculator": CalculatorAgent(),
            "weather": WeatherAgent()
        }

    def route_task(self, task: str):
        """将任务路由给合适的Agent"""
        agent_type = self.classify_task(task)
        return self.sub_agents[agent_type].run(task)
```

#### 4. 自我反思（Self-Reflection）
```python
# 让Agent评估自己的回答并改进
def reflect_and_improve(self, response: str, user_feedback: str = None):
    """反思并改进回答"""
    reflection_prompt = f"""
    原始回答: {response}
    用户反馈: {user_feedback or "无"}

    请评估回答质量，如有问题请改进。
    """
    # ...
```

### 学习资源

**论文**：
- "ReAct: Synergizing Reasoning and Acting in Language Models"
- "Reflexion: Language Agents with Verbal Reinforcement Learning"

**开源项目**：
- LangChain: https://github.com/langchain-ai/langchain
- AutoGPT: https://github.com/Significant-Gravitas/AutoGPT
- AgentGPT: https://github.com/reworkd/AgentGPT

**实践建议**：
1. 从简单任务开始，逐步增加复杂度
2. 善用日志，观察Agent的思考过程
3. 测试各种边界情况
4. 优化提示词，提升Agent表现
5. 关注工具的错误处理

---

## 总结

通过这个项目，你已经学习了：

✅ AI Agent的基本概念（ReAct模式）
✅ 如何使用LLM API（OpenAI兼容接口）
✅ Function Calling机制
✅ 工具定义和调用
✅ 推理-行动循环的实现

**下一步**：
- 尝试添加新工具
- 实现更复杂的多步任务
- 探索记忆和规划功能
- 集成真实的外部API

祝学习愉快！🎉
