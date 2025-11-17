# LangGraph ReAct Agent - 高级自定义实现

这是一个使用 LangGraph 最新 API 实现的自定义 ReAct Agent 项目。该项目展示了如何使用 LangGraph 的高级功能来构建一个功能强大、可扩展的 AI Agent。

## 🌟 特性

- ✅ **完全自定义的 ReAct 循环**：使用 LangGraph 的 StateGraph 从零构建
- ✅ **多工具支持**：内置 6 个实用工具，可轻松扩展
- ✅ **对话记忆**：使用 MemorySaver 保存对话历史
- ✅ **多线程管理**：支持同时管理多个独立的对话会话
- ✅ **流式输出**：实时查看 Agent 的思考和执行过程
- ✅ **异步支持**：提供完整的 async/await API
- ✅ **状态检查**：可以查看和调试 Agent 的内部状态
- ✅ **灵活配置**：支持 OpenAI、Anthropic 和阿里通义千问模型

## 📁 项目结构

```
langgraph_memory/
├── react_agent.py      # ReAct Agent 核心实现
├── tools.py            # 工具定义
├── examples.py         # 使用示例和交互模式
├── config.py           # 配置管理
├── requirements.txt    # 项目依赖
├── env.example         # 环境变量示例
└── README.md          # 项目文档
```

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置 API 密钥

**方法一：使用配置助手（推荐）**

```bash
python setup_env.py
```

按照提示选择模型提供商并输入 API Key。

**方法二：手动配置**

```bash
# Windows PowerShell
copy env.example .env

# Linux/Mac
cp env.example .env
```

编辑 `.env` 文件：

```env
# 使用 OpenAI
OPENAI_API_KEY=your-openai-api-key-here

# 或使用 Anthropic Claude
ANTHROPIC_API_KEY=your-anthropic-api-key-here

# 或使用阿里通义千问
DASHSCOPE_API_KEY=your-dashscope-api-key-here
```

### 3. 运行示例

```bash
# 进入交互模式（默认）
python examples.py

# 运行特定示例
python examples.py 1    # 基本使用
python examples.py 2    # 多步推理
python examples.py 3    # 对话记忆
python examples.py all  # 运行所有示例
```

## 💡 核心概念

### ReAct 模式

ReAct（Reasoning and Acting）是一种将推理和行动结合的 AI Agent 模式：

1. **Reasoning（推理）**：Agent 思考需要做什么
2. **Acting（行动）**：Agent 调用工具执行操作
3. **Observation（观察）**：Agent 观察工具的执行结果
4. **循环**：重复上述过程直到完成任务

### 图结构

```
START → agent → [条件判断] → tools → agent → ... → END
                    ↓
                   end
```

- **agent 节点**：调用 LLM 进行推理和决策
- **tools 节点**：执行工具调用
- **条件边**：根据是否需要调用工具来决定流程

## 📚 使用指南

### 基本使用

```python
from react_agent import create_agent

# 创建 agent
agent = create_agent(
    model_name="gpt-4o-mini",
    model_provider="openai",
    verbose=True
)

# 调用 agent
result = agent.invoke("北京的天气怎么样？", thread_id="my-conversation")
```

### 使用 Claude 模型

```python
agent = create_agent(
    model_name="claude-3-5-sonnet-20241022",
    model_provider="anthropic",
    verbose=True
)
```

### 使用阿里通义千问模型

```python
agent = create_agent(
    model_name="qwen-plus",  # 或 "qwen-turbo", "qwen-max", "qwen-max-longcontext"
    model_provider="dashscope",
    verbose=True
)
```

**可用的通义千问模型：**
- `qwen-turbo`: 快速响应，适合简单任务
- `qwen-plus`: 平衡性能和成本（推荐）
- `qwen-max`: 最强性能
- `qwen-max-longcontext`: 支持长文本上下文

**获取 API Key：**
访问 [阿里云 DashScope 控制台](https://dashscope.console.aliyun.com/apiKey) 获取 API Key

### 流式输出

```python
for message in agent.stream("查询天气并计算温度", thread_id="stream-demo"):
    print(message)
```

### 异步使用

```python
import asyncio

async def main():
    result = await agent.ainvoke("你好", thread_id="async-demo")
    print(result)

asyncio.run(main())
```

### 对话记忆

```python
# 第一轮对话
agent.invoke("我叫张三", thread_id="conversation1")

# 第二轮对话 - Agent 会记住你的名字
agent.invoke("我叫什么名字？", thread_id="conversation1")
```

### 多线程管理

```python
# 线程 1
agent.invoke("北京天气", thread_id="thread1")

# 线程 2（独立的对话）
agent.invoke("上海天气", thread_id="thread2")

# 回到线程 1
agent.invoke("温度多少？", thread_id="thread1")  # Agent 记得是问北京
```

### 自定义工具

```python
from langchain_core.tools import tool

@tool
def my_custom_tool(input: str) -> str:
    """我的自定义工具"""
    return f"处理结果: {input}"

# 创建使用自定义工具的 agent
agent = create_agent(tools=[my_custom_tool])
```

## 🛠️ 内置工具

项目包含 6 个内置工具：

1. **get_weather**: 查询城市天气信息
2. **search_web**: 网络搜索（模拟）
3. **calculator**: 数学计算器
4. **get_current_time**: 获取当前时间
5. **text_analyzer**: 文本分析工具
6. **knowledge_base**: 知识库查询

## 🎯 示例场景

### 示例 1: 简单查询

```python
agent.invoke("北京的天气怎么样？")
```

### 示例 2: 多步推理

```python
agent.invoke("查询上海天气，如果温度超过15度，计算 100 * 5")
```

### 示例 3: 复杂任务

```python
agent.invoke("""
请帮我完成以下任务：
1. 查询深圳的天气
2. 获取当前时间
3. 从知识库查询 ReAct 的信息
4. 分析这段文本："LangGraph 是一个强大的框架"
""")
```

## 🔧 高级功能

### 状态检查

```python
# 查看对话状态
state = agent.get_state(thread_id="my-conversation")
print(f"消息数量: {len(state.values['messages'])}")
```

### 图可视化

```python
# 生成并保存图结构
agent.visualize("agent_graph.png")
```

## 📖 代码架构

### CustomReActAgent 类

核心类，实现了完整的 ReAct Agent：

- `__init__`: 初始化模型、工具和图结构
- `_call_model`: 调用 LLM 进行推理
- `_should_continue`: 条件判断，决定是否继续调用工具
- `_build_graph`: 构建状态图
- `invoke`: 同步调用
- `stream`: 流式调用
- `ainvoke`: 异步调用
- `astream`: 异步流式调用

### 状态定义

```python
class AgentState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]
```

使用 `add_messages` 函数自动合并新消息到历史记录。

## 🎨 自定义扩展

### 添加新工具

在 `tools.py` 中添加：

```python
@tool
def my_new_tool(param: str) -> str:
    """工具描述"""
    # 实现逻辑
    return result

# 添加到 ALL_TOOLS
ALL_TOOLS.append(my_new_tool)
```

### 自定义状态

```python
class CustomAgentState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]
    custom_field: str  # 添加自定义字段
```

### 添加新节点

```python
def custom_node(state: AgentState) -> dict:
    # 自定义逻辑
    return {"messages": [...]}

workflow.add_node("custom", custom_node)
workflow.add_edge("agent", "custom")
```

## 🐛 调试技巧

### 启用详细输出

```python
agent = create_agent(verbose=True)
```

### 使用 LangSmith 追踪

在 `.env` 中配置：

```env
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=your-langsmith-api-key
LANGCHAIN_PROJECT=my-project
```

### 查看消息历史

```python
state = agent.get_state(thread_id="debug")
for msg in state.values['messages']:
    print(f"{type(msg).__name__}: {msg.content}")
```

## 📝 最佳实践

1. **使用有意义的 thread_id**：便于管理不同的对话会话
2. **合理设置 temperature**：0 表示确定性输出，适合需要精确结果的场景
3. **工具描述要清晰**：帮助 LLM 正确选择工具
4. **处理错误**：工具应该返回友好的错误信息而不是抛出异常
5. **使用流式输出**：提升用户体验，实时查看进度

## 🔍 常见问题

### Q: 如何更换模型？

A: 在创建 agent 时指定：

```python
# OpenAI 模型
agent = create_agent(
    model_name="gpt-4",
    model_provider="openai"
)

# Anthropic Claude 模型
agent = create_agent(
    model_name="claude-3-5-sonnet-20241022",
    model_provider="anthropic"
)

# 阿里通义千问模型
agent = create_agent(
    model_name="qwen-plus",
    model_provider="dashscope"
)
```

### Q: 如何清除对话历史？

A: 使用新的 thread_id：

```python
agent.invoke("新对话", thread_id="new-conversation")
```

### Q: 如何限制工具使用？

A: 创建 agent 时只传入需要的工具：

```python
from tools import get_weather, calculator
agent = create_agent(tools=[get_weather, calculator])
```

### Q: 如何处理长时间运行的任务？

A: 使用流式输出或异步调用：

```python
async for message in agent.astream("长任务", thread_id="long-task"):
    print(f"进度: {message}")
```

## 🚀 性能优化

1. **使用较小的模型**：
   - OpenAI: `gpt-4o-mini` 而不是 `gpt-4`
   - 通义千问: `qwen-turbo` 而不是 `qwen-max`（成本更低，速度更快）
2. **减少工具数量**：只加载必要的工具
3. **使用异步**：处理多个并发请求
4. **缓存结果**：对于重复的查询

## 💰 模型选择建议

### OpenAI
- **开发/测试**: `gpt-4o-mini` - 性价比高
- **生产环境**: `gpt-4o` 或 `gpt-4` - 性能最佳

### Anthropic Claude
- **通用任务**: `claude-3-5-sonnet` - 平衡性能和成本
- **复杂任务**: `claude-3-opus` - 最强性能

### 阿里通义千问
- **快速响应**: `qwen-turbo` - 速度快，成本低
- **推荐使用**: `qwen-plus` - 性能和成本平衡（推荐）
- **复杂任务**: `qwen-max` - 最强性能
- **长文本**: `qwen-max-longcontext` - 支持超长上下文

## 📚 相关资源

- [LangGraph 官方文档](https://langchain-ai.github.io/langgraph/)
- [LangChain 文档](https://python.langchain.com/)
- [ReAct 论文](https://arxiv.org/abs/2210.03629)
- [阿里通义千问使用指南](./USAGE_DASHSCOPE.md) - 详细的通义千问配置和使用说明

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

MIT License

## 🙏 致谢

- LangChain 团队开发的优秀框架
- OpenAI 和 Anthropic 提供的强大模型

---

**祝你使用愉快！如果有任何问题，欢迎提 Issue。** 🎉

