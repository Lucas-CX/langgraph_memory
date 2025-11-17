"""
自定义工具定义
使用 @tool 装饰器定义各种工具供 ReAct Agent 使用
"""

from langchain_core.tools import tool
from typing import Optional
import json


@tool
def get_weather(city: str) -> str:
    """获取指定城市的天气信息
    
    Args:
        city: 城市名称，例如：北京、上海、广州等
    
    Returns:
        该城市的天气信息字符串
    """
    # 模拟天气数据
    weather_data = {
        "北京": {"temperature": 15, "condition": "晴天", "humidity": "45%"},
        "上海": {"temperature": 18, "condition": "多云", "humidity": "60%"},
        "广州": {"temperature": 22, "condition": "小雨", "humidity": "75%"},
        "深圳": {"temperature": 20, "condition": "阴天", "humidity": "70%"},
        "成都": {"temperature": 16, "condition": "多云", "humidity": "55%"},
        "杭州": {"temperature": 17, "condition": "晴天", "humidity": "50%"},
    }
    
    if city in weather_data:
        data = weather_data[city]
        return f"{city}的天气：{data['condition']}，温度 {data['temperature']}°C，湿度 {data['humidity']}"
    else:
        return f"抱歉，暂时没有 {city} 的天气信息。目前支持的城市有：{', '.join(weather_data.keys())}"


@tool
def search_web(query: str) -> str:
    """在网络上搜索信息
    
    Args:
        query: 搜索查询字符串
    
    Returns:
        搜索结果摘要
    """
    # 模拟搜索结果
    search_results = {
        "python": "Python 是一种高级编程语言，以其简洁的语法和强大的功能而闻名。",
        "langgraph": "LangGraph 是一个用于构建有状态、多参与者应用程序的库，基于 LangChain 构建。",
        "react": "ReAct（Reasoning and Acting）是一种结合推理和行动的 AI 代理框架。",
        "天气": "天气是指某一地区在某一时间的大气状态，包括温度、湿度、降水等。",
    }
    
    # 简单的关键词匹配
    for key, value in search_results.items():
        if key.lower() in query.lower():
            return f"搜索 '{query}' 的结果：{value}"
    
    return f"搜索 '{query}' 的结果：找到了一些相关信息，这是一个模拟的搜索结果。"


@tool
def calculator(expression: str) -> str:
    """计算数学表达式
    
    Args:
        expression: 数学表达式字符串，例如：'2 + 2', '10 * 5', '100 / 4'
    
    Returns:
        计算结果
    """
    try:
        # 安全地评估数学表达式
        # 注意：在生产环境中应该使用更安全的方法
        allowed_chars = set('0123456789+-*/(). ')
        if not all(c in allowed_chars for c in expression):
            return "错误：表达式包含不允许的字符。只支持数字和基本运算符 (+, -, *, /, ())"
        
        result = eval(expression)
        return f"计算结果：{expression} = {result}"
    except ZeroDivisionError:
        return "错误：除数不能为零"
    except Exception as e:
        return f"计算错误：{str(e)}"


@tool
def get_current_time() -> str:
    """获取当前时间
    
    Returns:
        当前的日期和时间
    """
    from datetime import datetime
    now = datetime.now()
    return f"当前时间：{now.strftime('%Y年%m月%d日 %H:%M:%S')}"


@tool
def text_analyzer(text: str) -> str:
    """分析文本并返回统计信息
    
    Args:
        text: 要分析的文本
    
    Returns:
        文本的统计信息（字符数、单词数等）
    """
    char_count = len(text)
    word_count = len(text.split())
    
    # 统计中文字符
    chinese_chars = sum(1 for c in text if '\u4e00' <= c <= '\u9fff')
    
    result = {
        "总字符数": char_count,
        "单词/词语数": word_count,
        "中文字符数": chinese_chars,
        "是否包含数字": any(c.isdigit() for c in text),
    }
    
    return f"文本分析结果：{json.dumps(result, ensure_ascii=False, indent=2)}"


@tool
def knowledge_base(topic: str) -> str:
    """从知识库中查询特定主题的信息
    
    Args:
        topic: 要查询的主题
    
    Returns:
        关于该主题的知识信息
    """
    knowledge = {
        "langgraph": """
        LangGraph 是一个用于构建有状态、多参与者应用程序的框架：
        - 基于图的架构，节点代表计算步骤
        - 支持状态管理和检查点
        - 可以创建复杂的 Agent 工作流
        - 与 LangChain 生态系统完全集成
        """,
        "react": """
        ReAct (Reasoning and Acting) 是一种 AI 代理模式：
        - 结合推理（Reasoning）和行动（Acting）
        - Agent 会思考、决定使用哪个工具、执行工具、观察结果
        - 循环进行直到完成任务
        - 提高了 LLM 的可解释性和可控性
        """,
        "llm": """
        大语言模型 (LLM - Large Language Model)：
        - 基于 Transformer 架构的深度学习模型
        - 在大量文本数据上训练
        - 能够理解和生成自然语言
        - 常见的 LLM 包括 GPT-4、Claude、Llama 等
        """,
    }
    
    topic_lower = topic.lower()
    for key, value in knowledge.items():
        if key in topic_lower:
            return f"关于 '{topic}' 的知识：{value.strip()}"
    
    return f"抱歉，知识库中暂时没有关于 '{topic}' 的信息。可用主题：{', '.join(knowledge.keys())}"


# 导出所有工具
ALL_TOOLS = [
    get_weather,
    search_web,
    calculator,
    get_current_time,
    text_analyzer,
    knowledge_base,
]

