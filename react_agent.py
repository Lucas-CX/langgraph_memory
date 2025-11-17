"""
自定义 ReAct Agent 实现
使用 LangGraph 的高级用法，完全自定义 Agent 的行为
"""

import os
from pathlib import Path
from typing import Annotated, Literal, TypedDict
from dotenv import load_dotenv
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage, ToolMessage
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_community.chat_models.tongyi import ChatTongyi
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode
from langgraph.checkpoint.memory import MemorySaver
from tools import ALL_TOOLS

# 加载环境变量
env_path = Path(__file__).parent / ".env"
if env_path.exists():
    load_dotenv(env_path)
else:
    # 尝试从当前工作目录加载
    load_dotenv()


# 定义 Agent 的状态
class AgentState(TypedDict):
    """Agent 的状态定义
    
    messages: 对话消息列表，使用 add_messages 函数来合并新消息
    """
    messages: Annotated[list[BaseMessage], add_messages]


class CustomReActAgent:
    """自定义 ReAct Agent 类
    
    这个类实现了一个完全自定义的 ReAct Agent，包括：
    - 自定义状态管理
    - 自定义节点函数
    - 自定义条件边
    - 记忆功能
    """
    
    def __init__(
        self,
        model_name: str = "qwen-plus",
        model_provider: Literal["openai", "anthropic", "dashscope"] = "dashscope",
        temperature: float = 0,
        tools: list = None,
        verbose: bool = True,
    ):
        """初始化 ReAct Agent
        
        Args:
            model_name: 模型名称
            model_provider: 模型提供商 ("openai", "anthropic" 或 "dashscope")
            temperature: 温度参数，控制输出的随机性
            tools: 工具列表，如果为 None 则使用所有默认工具
            verbose: 是否打印详细信息
        """
        self.verbose = verbose
        self.tools = tools if tools is not None else ALL_TOOLS
        
        # 初始化模型
        if model_provider == "openai":
            self.model = ChatOpenAI(
                model=model_name,
                temperature=temperature,
            )
        elif model_provider == "anthropic":
            self.model = ChatAnthropic(
                model=model_name,
                temperature=temperature,
            )
        elif model_provider == "dashscope":
            # 通义千问模型
            dashscope_api_key = os.getenv("DASHSCOPE_API_KEY")
            if not dashscope_api_key:
                raise ValueError("未设置 DASHSCOPE_API_KEY 环境变量，请在 .env 文件中配置")
            
            self.model = ChatTongyi(
                model=model_name,
                temperature=temperature,
                dashscope_api_key=dashscope_api_key,
            )
        else:
            raise ValueError(f"不支持的模型提供商: {model_provider}。支持的提供商: openai, anthropic, dashscope")
        
        # 将工具绑定到模型
        self.model_with_tools = self.model.bind_tools(self.tools)
        
        # 创建工具节点
        self.tool_node = ToolNode(self.tools)
        
        # 创建记忆检查点
        self.memory = MemorySaver()
        
        # 构建图
        self.app = self._build_graph()
        
        if self.verbose:
            print(f"✅ ReAct Agent 初始化完成")
            print(f"   模型: {model_provider} - {model_name}")
            print(f"   工具数量: {len(self.tools)}")
            print(f"   可用工具: {', '.join([tool.name for tool in self.tools])}")
    
    def _call_model(self, state: AgentState) -> dict:
        """调用模型节点
        
        这个函数会：
        1. 获取当前的消息历史
        2. 调用 LLM 生成响应
        3. 返回新的消息
        """
        messages = state["messages"]
        
        if self.verbose:
            print(f"\n🤔 Agent 正在思考...")
        
        response = self.model_with_tools.invoke(messages)
        
        if self.verbose:
            if hasattr(response, 'tool_calls') and response.tool_calls:
                print(f"🔧 Agent 决定调用工具: {[tc['name'] for tc in response.tool_calls]}")
            else:
                print(f"💬 Agent 生成回复")
        
        return {"messages": [response]}
    
    def _should_continue(self, state: AgentState) -> Literal["tools", "end"]:
        """条件边：决定是继续调用工具还是结束
        
        检查最后一条消息是否包含工具调用：
        - 如果有工具调用，返回 "tools" 继续执行工具
        - 如果没有工具调用，返回 "end" 结束流程
        """
        messages = state["messages"]
        last_message = messages[-1]
        
        # 如果最后一条消息有工具调用，继续执行工具
        if hasattr(last_message, 'tool_calls') and last_message.tool_calls:
            return "tools"
        
        # 否则结束
        return "end"
    
    def _build_graph(self) -> StateGraph:
        """构建 Agent 的图结构
        
        图的结构：
        START -> agent -> [条件判断] -> tools -> agent -> ... -> END
        
        Returns:
            编译后的图应用
        """
        # 创建状态图
        workflow = StateGraph(AgentState)
        
        # 添加节点
        workflow.add_node("agent", self._call_model)
        workflow.add_node("tools", self.tool_node)
        
        # 设置入口点
        workflow.add_edge(START, "agent")
        
        # 添加条件边：从 agent 到 tools 或 END
        workflow.add_conditional_edges(
            "agent",
            self._should_continue,
            {
                "tools": "tools",
                "end": END,
            }
        )
        
        # 从 tools 返回到 agent（形成循环）
        workflow.add_edge("tools", "agent")
        
        # 编译图，添加记忆功能
        app = workflow.compile(checkpointer=self.memory)
        
        return app
    
    def invoke(self, message: str, thread_id: str = "default") -> dict:
        """同步调用 Agent
        
        Args:
            message: 用户输入的消息
            thread_id: 线程 ID，用于区分不同的对话会话
        
        Returns:
            包含所有消息的字典
        """
        config = {"configurable": {"thread_id": thread_id}}
        
        if self.verbose:
            print(f"\n{'='*60}")
            print(f"👤 用户: {message}")
            print(f"{'='*60}")
        
        # 调用图
        result = self.app.invoke(
            {"messages": [HumanMessage(content=message)]},
            config=config
        )
        
        if self.verbose:
            print(f"\n{'='*60}")
            print(f"🤖 Agent 最终回复: {result['messages'][-1].content}")
            print(f"{'='*60}\n")
        
        return result
    
    def stream(self, message: str, thread_id: str = "default"):
        """流式调用 Agent
        
        Args:
            message: 用户输入的消息
            thread_id: 线程 ID，用于区分不同的对话会话
        
        Yields:
            每一步的状态更新
        """
        config = {"configurable": {"thread_id": thread_id}}
        
        if self.verbose:
            print(f"\n{'='*60}")
            print(f"👤 用户: {message}")
            print(f"{'='*60}")
        
        # 流式调用图
        for chunk in self.app.stream(
            {"messages": [HumanMessage(content=message)]},
            config=config,
            stream_mode="values"
        ):
            if "messages" in chunk:
                last_message = chunk["messages"][-1]
                yield last_message
    
    async def ainvoke(self, message: str, thread_id: str = "default") -> dict:
        """异步调用 Agent
        
        Args:
            message: 用户输入的消息
            thread_id: 线程 ID，用于区分不同的对话会话
        
        Returns:
            包含所有消息的字典
        """
        config = {"configurable": {"thread_id": thread_id}}
        
        if self.verbose:
            print(f"\n{'='*60}")
            print(f"👤 用户: {message}")
            print(f"{'='*60}")
        
        # 异步调用图
        result = await self.app.ainvoke(
            {"messages": [HumanMessage(content=message)]},
            config=config
        )
        
        if self.verbose:
            print(f"\n{'='*60}")
            print(f"🤖 Agent 最终回复: {result['messages'][-1].content}")
            print(f"{'='*60}\n")
        
        return result
    
    async def astream(self, message: str, thread_id: str = "default"):
        """异步流式调用 Agent
        
        Args:
            message: 用户输入的消息
            thread_id: 线程 ID，用于区分不同的对话会话
        
        Yields:
            每一步的状态更新
        """
        config = {"configurable": {"thread_id": thread_id}}
        
        if self.verbose:
            print(f"\n{'='*60}")
            print(f"👤 用户: {message}")
            print(f"{'='*60}")
        
        # 异步流式调用图
        async for chunk in self.app.astream(
            {"messages": [HumanMessage(content=message)]},
            config=config,
            stream_mode="values"
        ):
            if "messages" in chunk:
                last_message = chunk["messages"][-1]
                yield last_message
    
    def get_state(self, thread_id: str = "default") -> dict:
        """获取指定线程的状态
        
        Args:
            thread_id: 线程 ID
        
        Returns:
            该线程的当前状态
        """
        config = {"configurable": {"thread_id": thread_id}}
        return self.app.get_state(config)
    
    def visualize(self, output_path: str = "agent_graph.png"):
        """可视化 Agent 的图结构
        
        Args:
            output_path: 输出图片的路径
        
        Note:
            需要安装可选依赖: pip install ipython
        """
        try:
            # 生成图的可视化
            graph_image = self.app.get_graph().draw_mermaid_png()
            
            # 保存图片
            with open(output_path, "wb") as f:
                f.write(graph_image)
            
            print(f"✅ 图结构已保存到: {output_path}")
            
            # 如果在 Jupyter 环境中，尝试显示
            try:
                from IPython.display import Image, display  # type: ignore
                display(Image(graph_image))
            except ImportError:
                # IPython 未安装，跳过显示
                pass
            except Exception:
                # 不在 Jupyter 环境中，跳过显示
                pass
                
        except ImportError as e:
            print(f"⚠️  需要安装可视化依赖: pip install pygraphviz 或 graphviz")
            print(f"   错误详情: {e}")
        except Exception as e:
            print(f"⚠️  可视化失败: {e}")


def create_agent(
    model_name: str = "qwen-plus",
    model_provider: Literal["openai", "anthropic", "dashscope"] = "dashscope",
    temperature: float = 0,
    tools: list = None,
    verbose: bool = True,
) -> CustomReActAgent:
    """创建 ReAct Agent 的便捷函数
    
    Args:
        model_name: 模型名称
        model_provider: 模型提供商 ("openai", "anthropic" 或 "dashscope")
        temperature: 温度参数
        tools: 工具列表
        verbose: 是否打印详细信息
    
    Returns:
        CustomReActAgent 实例
    """
    return CustomReActAgent(
        model_name=model_name,
        model_provider=model_provider,
        temperature=temperature,
        tools=tools,
        verbose=verbose,
    )

