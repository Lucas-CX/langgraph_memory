# 阿里通义千问使用指南

本文档详细说明如何在 LangGraph ReAct Agent 项目中使用阿里通义千问模型。

## 📋 前置要求

1. 阿里云账号
2. 开通 DashScope 服务
3. 获取 API Key

## 🔑 获取 API Key

### 步骤 1: 注册阿里云账号

访问 [阿里云官网](https://www.aliyun.com/) 注册账号（如果还没有）。

### 步骤 2: 开通 DashScope 服务

1. 访问 [DashScope 控制台](https://dashscope.console.aliyun.com/)
2. 点击"开通服务"
3. 同意服务协议并开通

### 步骤 3: 获取 API Key

1. 访问 [API Key 管理页面](https://dashscope.console.aliyun.com/apiKey)
2. 点击"创建 API Key"
3. 复制生成的 API Key（只显示一次，请妥善保管）

## ⚙️ 配置项目

### 1. 安装依赖

确保已安装通义千问相关依赖：

```bash
pip install -r requirements.txt
```

这会自动安装 `dashscope>=1.14.0` 包。

### 2. 配置环境变量

在项目根目录创建 `.env` 文件（如果还没有）：

```bash
cp env.example .env
```

编辑 `.env` 文件，添加你的 API Key：

```env
# 阿里通义千问配置
DASHSCOPE_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

## 🚀 使用示例

### 基本使用

```python
from react_agent import create_agent

# 创建使用通义千问的 agent
agent = create_agent(
    model_name="qwen-plus",
    model_provider="dashscope",
    temperature=0,
    verbose=True
)

# 调用 agent
result = agent.invoke("北京的天气怎么样？", thread_id="test")
print(result['messages'][-1].content)
```

### 使用不同的模型

```python
# 使用 qwen-turbo（快速、便宜）
agent_turbo = create_agent(
    model_name="qwen-turbo",
    model_provider="dashscope"
)

# 使用 qwen-max（最强性能）
agent_max = create_agent(
    model_name="qwen-max",
    model_provider="dashscope"
)

# 使用 qwen-max-longcontext（长文本）
agent_long = create_agent(
    model_name="qwen-max-longcontext",
    model_provider="dashscope"
)
```

### 流式输出

```python
agent = create_agent(
    model_name="qwen-plus",
    model_provider="dashscope",
    verbose=False
)

print("用户: 查询广州的天气并搜索 LangGraph 信息")
print("\nAgent 处理过程：")

for message in agent.stream(
    "查询广州的天气并搜索 LangGraph 信息",
    thread_id="stream_demo"
):
    if hasattr(message, 'content') and message.content:
        print(f"[{type(message).__name__}]: {message.content}")
```

### 异步使用

```python
import asyncio
from react_agent import create_agent

async def main():
    agent = create_agent(
        model_name="qwen-plus",
        model_provider="dashscope"
    )
    
    # 异步调用
    result = await agent.ainvoke(
        "帮我计算 123 * 456",
        thread_id="async_demo"
    )
    print(result['messages'][-1].content)

asyncio.run(main())
```

## 📊 模型对比

| 模型 | 特点 | 适用场景 | 相对成本 |
|------|------|----------|----------|
| qwen-turbo | 快速响应，基础能力 | 简单对话、快速原型 | 💰 低 |
| qwen-plus | 平衡性能和成本 | 日常使用、生产环境 | 💰💰 中 |
| qwen-max | 最强性能 | 复杂推理、高质量输出 | 💰💰💰 高 |
| qwen-max-longcontext | 超长上下文 | 长文档分析、大量历史 | 💰💰💰 高 |

## 💡 最佳实践

### 1. 选择合适的模型

```python
# 开发测试阶段 - 使用 qwen-turbo
agent = create_agent(model_name="qwen-turbo", model_provider="dashscope")

# 生产环境 - 使用 qwen-plus
agent = create_agent(model_name="qwen-plus", model_provider="dashscope")

# 复杂任务 - 使用 qwen-max
agent = create_agent(model_name="qwen-max", model_provider="dashscope")
```

### 2. 控制温度参数

```python
# 需要确定性输出（如计算、事实查询）
agent = create_agent(
    model_name="qwen-plus",
    model_provider="dashscope",
    temperature=0  # 完全确定性
)

# 需要创造性输出（如写作、头脑风暴）
agent = create_agent(
    model_name="qwen-plus",
    model_provider="dashscope",
    temperature=0.7  # 更有创造性
)
```

### 3. 使用对话记忆

```python
agent = create_agent(model_name="qwen-plus", model_provider="dashscope")

# 第一轮对话
agent.invoke("我想去北京旅游", thread_id="travel_plan")

# 第二轮对话 - Agent 会记住上下文
agent.invoke("那里的天气怎么样？", thread_id="travel_plan")

# 第三轮对话
agent.invoke("推荐几个景点", thread_id="travel_plan")
```

### 4. 错误处理

```python
from react_agent import create_agent

try:
    agent = create_agent(
        model_name="qwen-plus",
        model_provider="dashscope"
    )
    result = agent.invoke("你好", thread_id="test")
except ValueError as e:
    if "DASHSCOPE_API_KEY" in str(e):
        print("错误: 请在 .env 文件中配置 DASHSCOPE_API_KEY")
    else:
        print(f"错误: {e}")
except Exception as e:
    print(f"未知错误: {e}")
```

## 🔧 高级配置

### 自定义工具集

```python
from react_agent import create_agent
from tools import get_weather, calculator, search_web

# 只使用特定工具
agent = create_agent(
    model_name="qwen-plus",
    model_provider="dashscope",
    tools=[get_weather, calculator, search_web]  # 只使用这三个工具
)
```

### 多模型混合使用

```python
# 创建不同模型的 agent
agent_fast = create_agent(model_name="qwen-turbo", model_provider="dashscope")
agent_smart = create_agent(model_name="qwen-max", model_provider="dashscope")

# 简单任务用快速模型
if task_complexity == "simple":
    result = agent_fast.invoke(user_input, thread_id=thread_id)
else:
    result = agent_smart.invoke(user_input, thread_id=thread_id)
```

## 🐛 常见问题

### Q1: 提示 "未设置 DASHSCOPE_API_KEY"

**解决方案：**
1. 确保 `.env` 文件存在于项目根目录
2. 检查 `.env` 文件中是否正确配置了 `DASHSCOPE_API_KEY=your-key`
3. 重启 Python 程序

### Q2: API 调用失败

**可能原因：**
1. API Key 无效或过期
2. 账户余额不足
3. 网络连接问题

**解决方案：**
1. 访问 [DashScope 控制台](https://dashscope.console.aliyun.com/) 检查 API Key 状态
2. 检查账户余额
3. 确认网络可以访问阿里云服务

### Q3: 如何查看 API 使用情况？

访问 [DashScope 控制台 - 用量统计](https://dashscope.console.aliyun.com/usage) 查看详细的 API 调用统计。

### Q4: 模型响应速度慢

**优化建议：**
1. 使用 `qwen-turbo` 模型（速度最快）
2. 减少工具数量
3. 使用流式输出提升用户体验
4. 考虑使用异步调用

### Q5: 如何切换回 OpenAI 或 Claude？

只需修改 `model_provider` 参数：

```python
# 切换到 OpenAI
agent = create_agent(
    model_name="gpt-4o-mini",
    model_provider="openai"  # 改这里
)

# 切换到 Claude
agent = create_agent(
    model_name="claude-3-5-sonnet-20241022",
    model_provider="anthropic"  # 改这里
)
```

## 📚 相关资源

- [通义千问官方文档](https://help.aliyun.com/zh/dashscope/)
- [DashScope API 文档](https://help.aliyun.com/zh/dashscope/developer-reference/api-details)
- [模型定价](https://help.aliyun.com/zh/dashscope/developer-reference/tongyi-thousand-questions-metering-and-billing)
- [DashScope 控制台](https://dashscope.console.aliyun.com/)

## 💬 技术支持

如果遇到问题：
1. 查看 [DashScope 常见问题](https://help.aliyun.com/zh/dashscope/support/)
2. 访问 [阿里云社区](https://developer.aliyun.com/ask/)
3. 提交工单到阿里云技术支持

---

**祝你使用愉快！** 🎉

