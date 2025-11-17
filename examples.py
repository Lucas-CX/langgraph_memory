"""
ReAct Agent 使用示例
展示如何使用自定义的 ReAct Agent
"""

import asyncio
from react_agent import create_agent


def example_basic_usage():
    """示例 1: 基本使用"""
    print("\n" + "="*70)
    print("示例 1: 基本使用 - 单次查询")
    print("="*70)
    
    # 创建 agent
    agent = create_agent(
        model_name="qwen-plus",
        model_provider="dashscope",
        verbose=True
    )
    
    # 简单查询
    agent.invoke("北京的天气怎么样？", thread_id="example1")


def example_multi_step_reasoning():
    """示例 2: 多步推理"""
    print("\n" + "="*70)
    print("示例 2: 多步推理 - 需要使用多个工具")
    print("="*70)
    
    agent = create_agent(verbose=True)
    
    # 需要多步推理的任务
    agent.invoke(
        "请帮我查询上海的天气，如果温度超过15度，帮我计算 100 * 5",
        thread_id="example2"
    )


def example_conversation_memory():
    """示例 3: 对话记忆"""
    print("\n" + "="*70)
    print("示例 3: 对话记忆 - Agent 会记住之前的对话")
    print("="*70)
    
    agent = create_agent(verbose=True)
    
    # 第一轮对话
    agent.invoke("北京的天气怎么样？", thread_id="conversation1")
    
    # 第二轮对话 - Agent 应该记得之前问的是北京
    agent.invoke("那温度高吗？", thread_id="conversation1")
    
    # 第三轮对话
    agent.invoke("帮我计算一下这个温度乘以2是多少", thread_id="conversation1")


def example_different_threads():
    """示例 4: 不同的对话线程"""
    print("\n" + "="*70)
    print("示例 4: 不同的对话线程 - 使用不同的 thread_id 管理多个对话")
    print("="*70)
    
    agent = create_agent(verbose=True)
    
    # 线程 1
    print("\n--- 线程 1: 关于天气的对话 ---")
    agent.invoke("北京的天气怎么样？", thread_id="thread1")
    
    # 线程 2
    print("\n--- 线程 2: 关于计算的对话 ---")
    agent.invoke("帮我计算 123 + 456", thread_id="thread2")
    
    # 回到线程 1
    print("\n--- 回到线程 1 ---")
    agent.invoke("那上海呢？", thread_id="thread1")
    
    # 回到线程 2
    print("\n--- 回到线程 2 ---")
    agent.invoke("再乘以 10", thread_id="thread2")


def example_stream_mode():
    """示例 5: 流式输出"""
    print("\n" + "="*70)
    print("示例 5: 流式输出 - 实时查看 Agent 的思考过程")
    print("="*70)
    
    agent = create_agent(verbose=False)  # 关闭默认的 verbose，使用自定义输出
    
    print("\n👤 用户: 请查询广州的天气，然后搜索一下 LangGraph 的信息")
    print("\n🔄 Agent 处理过程：\n")
    
    for message in agent.stream(
        "请查询广州的天气，然后搜索一下 LangGraph 的信息",
        thread_id="stream_example"
    ):
        # 打印每一步的消息
        if hasattr(message, 'content') and message.content:
            msg_type = type(message).__name__
            if msg_type == "HumanMessage":
                print(f"  👤 [用户消息]: {message.content}")
            elif msg_type == "AIMessage":
                if hasattr(message, 'tool_calls') and message.tool_calls:
                    print(f"  🔧 [工具调用]:")
                    for tc in message.tool_calls:
                        print(f"     - {tc['name']}({tc['args']})")
                else:
                    print(f"  🤖 [AI 回复]: {message.content}")
            elif msg_type == "ToolMessage":
                print(f"  ✅ [工具结果]: {message.content[:100]}...")


def example_complex_task():
    """示例 6: 复杂任务"""
    print("\n" + "="*70)
    print("示例 6: 复杂任务 - 需要多个工具协作")
    print("="*70)
    
    agent = create_agent(verbose=True)
    
    # 复杂的任务
    agent.invoke(
        """请帮我完成以下任务：
        1. 查询深圳的天气
        2. 获取当前时间
        3. 从知识库中查询 ReAct 的相关信息
        4. 分析这段文本："LangGraph 是一个强大的框架，用于构建 AI Agent"
        """,
        thread_id="complex_task"
    )


def example_custom_tools():
    """示例 7: 使用自定义工具子集"""
    print("\n" + "="*70)
    print("示例 7: 自定义工具 - 只使用部分工具")
    print("="*70)
    
    from tools import get_weather, calculator
    
    # 创建只有特定工具的 agent
    agent = create_agent(
        tools=[get_weather, calculator],
        verbose=True
    )
    
    print("\n这个 Agent 只能使用天气查询和计算器工具")
    agent.invoke("北京的天气怎么样？温度乘以2是多少？", thread_id="custom_tools")


def example_error_handling():
    """示例 8: 错误处理"""
    print("\n" + "="*70)
    print("示例 8: 错误处理 - Agent 如何处理错误")
    print("="*70)
    
    agent = create_agent(verbose=True)
    
    # 测试除以零的错误
    agent.invoke("帮我计算 100 / 0", thread_id="error_test")
    
    # 测试不存在的城市
    agent.invoke("火星的天气怎么样？", thread_id="error_test")


async def example_async_usage():
    """示例 9: 异步使用"""
    print("\n" + "="*70)
    print("示例 9: 异步使用 - 使用 async/await")
    print("="*70)
    
    agent = create_agent(verbose=True)
    
    # 异步调用
    result = await agent.ainvoke("北京的天气怎么样？", thread_id="async_example")
    
    print("\n使用异步流式输出：")
    async for message in agent.astream(
        "帮我计算 50 * 20",
        thread_id="async_stream"
    ):
        if hasattr(message, 'content') and message.content:
            print(f"  收到消息: {type(message).__name__}")


def example_state_inspection():
    """示例 10: 状态检查"""
    print("\n" + "="*70)
    print("示例 10: 状态检查 - 查看 Agent 的内部状态")
    print("="*70)
    
    agent = create_agent(verbose=False)
    
    # 进行一些对话
    agent.invoke("北京的天气怎么样？", thread_id="state_test")
    agent.invoke("帮我计算 10 + 20", thread_id="state_test")
    
    # 获取状态
    state = agent.get_state(thread_id="state_test")
    
    print("\n📊 当前状态信息：")
    print(f"  消息数量: {len(state.values['messages'])}")
    print(f"\n  消息历史:")
    for i, msg in enumerate(state.values['messages'], 1):
        msg_type = type(msg).__name__
        content = msg.content if hasattr(msg, 'content') else str(msg)
        print(f"    {i}. [{msg_type}]: {content[:80]}...")


def run_all_examples():
    """运行所有示例"""
    examples = [
        ("基本使用", example_basic_usage),
        ("多步推理", example_multi_step_reasoning),
        ("对话记忆", example_conversation_memory),
        ("不同的对话线程", example_different_threads),
        ("流式输出", example_stream_mode),
        ("复杂任务", example_complex_task),
        ("自定义工具", example_custom_tools),
        ("错误处理", example_error_handling),
        ("状态检查", example_state_inspection),
    ]
    
    print("\n" + "🚀 "*20)
    print("LangGraph ReAct Agent 示例集合")
    print("🚀 "*20)
    
    for i, (name, func) in enumerate(examples, 1):
        print(f"\n正在运行示例 {i}/{len(examples)}: {name}")
        try:
            func()
        except Exception as e:
            print(f"❌ 示例 {i} 运行出错: {e}")
        
        input("\n按 Enter 继续下一个示例...")
    
    print("\n" + "✅ "*20)
    print("所有示例运行完成！")
    print("✅ "*20)


def interactive_mode():
    """交互模式 - 与 Agent 进行对话"""
    print("\n" + "="*70)
    print("🤖 交互模式 - 与 ReAct Agent 对话")
    print("="*70)
    print("\n提示：")
    print("  - 输入你的问题，Agent 会自动选择合适的工具来回答")
    print("  - 输入 'quit' 或 'exit' 退出")
    print("  - 输入 'state' 查看当前对话状态")
    print("  - 输入 'clear' 开始新的对话线程")
    print("="*70 + "\n")
    
    agent = create_agent(verbose=True)
    thread_id = "interactive"
    
    while True:
        try:
            user_input = input("\n👤 你: ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() in ['quit', 'exit', '退出']:
                print("\n👋 再见！")
                break
            
            if user_input.lower() == 'state':
                state = agent.get_state(thread_id=thread_id)
                print(f"\n📊 当前对话有 {len(state.values['messages'])} 条消息")
                continue
            
            if user_input.lower() == 'clear':
                import uuid
                thread_id = f"interactive_{uuid.uuid4().hex[:8]}"
                print(f"\n🔄 已开始新的对话线程: {thread_id}")
                continue
            
            # 调用 agent
            agent.invoke(user_input, thread_id=thread_id)
            
        except KeyboardInterrupt:
            print("\n\n👋 再见！")
            break
        except Exception as e:
            print(f"\n❌ 错误: {e}")


if __name__ == "__main__":
    import sys
    
    # 检查命令行参数
    if len(sys.argv) > 1:
        example_num = sys.argv[1]
        
        examples_map = {
            "1": example_basic_usage,
            "2": example_multi_step_reasoning,
            "3": example_conversation_memory,
            "4": example_different_threads,
            "5": example_stream_mode,
            "6": example_complex_task,
            "7": example_custom_tools,
            "8": example_error_handling,
            "9": lambda: asyncio.run(example_async_usage()),
            "10": example_state_inspection,
            "all": run_all_examples,
            "interactive": interactive_mode,
            "i": interactive_mode,
        }
        
        if example_num in examples_map:
            examples_map[example_num]()
        else:
            print(f"未知的示例编号: {example_num}")
            print("可用的选项: 1-10, all, interactive (或 i)")
    else:
        # 默认运行交互模式
        print("\n使用方法:")
        print("  python examples.py [选项]")
        print("\n选项:")
        print("  1-10        运行指定编号的示例")
        print("  all         运行所有示例")
        print("  interactive 或 i   进入交互模式（默认）")
        print("\n示例:")
        print("  python examples.py 1")
        print("  python examples.py all")
        print("  python examples.py interactive")
        print("\n" + "="*70)
        
        interactive_mode()

