"""
主入口文件 - 启动个人助手Agent
"""
import os
import sys

# 将 src 目录添加到 Python 路径中，以便能导入 src 下的模块
current_dir = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.join(current_dir, "src")
sys.path.append(src_dir)

from llm_client import LLMClient
from agent import Agent


def main():
    """主函数"""
    print("=" * 60)
    print("🤖 个人助手 Agent - 初学者学习示例")
    print("=" * 60)
    print()

    # 检查环境变量
    api_key = os.getenv("API_KEY")
    if not api_key or api_key == "your-api-key-here":
        print("❌ 错误: 未配置API_KEY")
        print()
        print("请按以下步骤配置:")
        print("1. 复制 .env.example 为 .env")
        print("2. 在 .env 文件中填入你的API配置:")
        print("   - API_BASE: API地址（OpenAI或兼容服务的地址）")
        print("   - API_KEY: 你的API密钥")
        print("   - MODEL: 模型名称（如 gpt-3.5-turbo）")
        print()
        return

    # 创建LLM客户端
    print("⏳ 正在初始化Agent...")
    try:
        llm_client = LLMClient(
            api_base=os.getenv("API_BASE"),
            api_key=api_key,
            model=os.getenv("MODEL", "gpt-3.5-turbo")
        )
    except Exception as e:
        print(f"❌ 初始化失败: {e}")
        return

    # 创建Agent
    agent = Agent(
        llm_client=llm_client,
        name="小助手",
        description="我可以帮你计算、查时间、查天气、记笔记等",
        max_iterations=5
    )

    print("✅ Agent初始化完成!")
    print()
    print("💡 我可以帮你:")
    print("   - 数学计算: 如 '125 * 37 是多少?'")
    print("   - 查询时间: 如 '现在几点了?'")
    print("   - 查询天气: 如 '北京今天天气怎么样?'")
    print("   - 保存笔记: 如 '帮我记一下: 明天3点开会'")
    print("   - 查看笔记: 如 '查看我保存的笔记'")
    print()
    print("-" * 60)
    print("输入 'quit' 或 'exit' 退出")
    print("-" * 60)
    print()

    # 主循环
    while True:
        try:
            # 获取用户输入
            user_input = input("👤 你: ").strip()

            # 退出命令
            if user_input.lower() in ["quit", "exit", "退出"]:
                print()
                print("👋 再见!")
                break

            # 空输入跳过
            if not user_input:
                continue

            # Agent处理
            print()
            print("🤖 助手: ", end="", flush=True)
            response = agent.chat(user_input)
            print(response)
            print()

        except KeyboardInterrupt:
            print()
            print()
            print("👋 再见!")
            break
        except Exception as e:
            print()
            print(f"❌ 发生错误: {e}")
            print()


if __name__ == "__main__":
    main()
