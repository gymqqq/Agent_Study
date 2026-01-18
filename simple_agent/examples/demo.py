"""
示例：如何使用Agent
"""
import os
from llm_client import LLMClient
from agent import Agent


def example_basic_usage():
    """示例1: 基本使用"""
    print("\n" + "="*60)
    print("示例1: 基本使用")
    print("="*60 + "\n")

    # 初始化
    llm_client = LLMClient(
        api_key=os.getenv("API_KEY"),
        api_base=os.getenv("API_BASE"),
        model=os.getenv("MODEL", "gpt-3.5-turbo")
    )

    agent = Agent(llm_client=llm_client)

    # 单次对话
    response = agent.chat("现在几点了?")
    print(f"用户: 现在几点了?")
    print(f"助手: {response}\n")


def example_multi_turn():
    """示例2: 多轮对话"""
    print("\n" + "="*60)
    print("示例2: 多轮对话")
    print("="*60 + "\n")

    llm_client = LLMClient(
        api_key=os.getenv("API_KEY"),
        api_base=os.getenv("API_BASE"),
        model=os.getenv("MODEL", "gpt-3.5-turbo")
    )

    agent = Agent(llm_client=llm_client)

    # 多轮对话
    conversations = [
        "帮我算一下 125 乘以 37",
        "那结果除以 5 是多少?",
        "记下来: 计算结果是 925"
    ]

    for user_input in conversations:
        response = agent.chat(user_input)
        print(f"用户: {user_input}")
        print(f"助手: {response}\n")


def example_complex_task():
    """示例3: 复杂任务（多步推理）"""
    print("\n" + "="*60)
    print("示例3: 复杂任务")
    print("="*60 + "\n")

    llm_client = LLMClient(
        api_key=os.getenv("API_KEY"),
        api_base=os.getenv("API_BASE"),
        model=os.getenv("MODEL", "gpt-3.5-turbo")
    )

    agent = Agent(llm_client=llm_client)

    # 复杂任务
    response = agent.chat(
        "帮我查一下北京的天气，然后根据温度决定是否需要带伞，"
        "最后把建议记到笔记里，标题叫'今日出行建议'"
    )
    print(f"用户: 帮我查一下北京的天气，然后根据温度决定是否需要带伞，最后把建议记到笔记里")
    print(f"助手: {response}\n")


def example_reset_conversation():
    """示例4: 重置对话"""
    print("\n" + "="*60)
    print("示例4: 重置对话")
    print("="*60 + "\n")

    llm_client = LLMClient(
        api_key=os.getenv("API_KEY"),
        api_base=os.getenv("API_BASE"),
        model=os.getenv("MODEL", "gpt-3.5-turbo")
    )

    agent = Agent(llm_client=llm_client)

    # 第一段对话
    print("第一段对话:")
    agent.chat("我的名字是小明")
    response = agent.chat("我叫什么名字?")
    print(f"用户: 我叫什么名字?")
    print(f"助手: {response}\n")

    # 重置
    agent.reset()
    print("重置后:")
    response = agent.chat("我叫什么名字?")
    print(f"用户: 我叫什么名字?")
    print(f"助手: {response}\n")


if __name__ == "__main__":
    # 运行示例前请确保已配置.env文件

    print("\n" + "="*60)
    print("Agent 使用示例")
    print("="*60)

    # 取消注释以运行示例

    # example_basic_usage()
    # example_multi_turn()
    # example_complex_task()
    # example_reset_conversation()

    print("\n提示: 取消注释上面的函数调用来运行示例")
