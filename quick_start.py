"""
快速开始脚本
这是一个最简单的示例，帮助你快速上手
"""

import os
from pathlib import Path
from react_agent import create_agent


def check_env_setup():
    """检查环境配置"""
    env_file = Path(__file__).parent / ".env"
    
    if not env_file.exists():
        print("⚠️  未找到 .env 文件！")
        print("\n请按以下步骤配置：")
        print("1. 复制 env.example 为 .env:")
        print("   cp env.example .env")
        print("\n2. 编辑 .env 文件，填入你的 API 密钥")
        print("   - 使用 OpenAI: 设置 OPENAI_API_KEY")
        print("   - 使用 Claude: 设置 ANTHROPIC_API_KEY")
        print("   - 使用通义千问: 设置 DASHSCOPE_API_KEY")
        print("\n3. 重新运行此脚本\n")
        return False
    
    return True


def main():
    """快速开始示例"""
    
    print("\n" + "🚀 "*25)
    print("欢迎使用 LangGraph ReAct Agent!")
    print("🚀 "*25 + "\n")
    
    # 检查环境配置
    if not check_env_setup():
        return
    
    print("正在初始化 Agent...\n")
    
    # 创建 agent
    # 注意：请确保在 .env 文件中配置了相应的 API KEY
    agent = create_agent(
        model_name="qwen-plus",         # 使用通义千问 qwen-plus
        model_provider="dashscope",     # 或使用 "openai" 或 "anthropic"
        temperature=0,                  # 0 表示确定性输出
        verbose=True                    # 显示详细信息
    )
    
    print("\n" + "="*70)
    print("示例 1: 查询天气")
    print("="*70)
    
    # 示例 1: 简单的工具调用
    agent.invoke(
        "北京的天气怎么样？",
        thread_id="quick_start"
    )
    
    print("\n" + "="*70)
    print("示例 2: 数学计算")
    print("="*70)
    
    # 示例 2: 使用计算器
    agent.invoke(
        "帮我计算 123 * 456 等于多少",
        thread_id="quick_start"
    )
    
    print("\n" + "="*70)
    print("示例 3: 多步推理")
    print("="*70)
    
    # 示例 3: 需要多个工具协作
    agent.invoke(
        "查询上海的天气，如果温度超过15度，帮我计算 100 + 200",
        thread_id="quick_start"
    )
    
    print("\n" + "✅ "*25)
    print("快速开始示例完成！")
    print("✅ "*25 + "\n")
    
    print("接下来你可以：")
    print("  1. 运行 'python examples.py' 查看更多示例")
    print("  2. 运行 'python examples.py interactive' 进入交互模式")
    print("  3. 查看 README.md 了解详细文档")
    print("  4. 修改 tools.py 添加自己的工具")
    print("  5. 修改 react_agent.py 自定义 Agent 行为\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 再见！")
    except Exception as e:
        print(f"\n❌ 错误: {e}")
        print("\n请确保：")
        print("  1. 已安装所有依赖: pip install -r requirements.txt")
        print("  2. 已配置 API 密钥: 复制 env.example 为 .env 并填入密钥")
        print("  3. API 密钥有效且有足够的额度\n")

