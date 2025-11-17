"""
配置文件
管理环境变量和全局配置
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# 加载 .env 文件
env_path = Path(__file__).parent / ".env"
if env_path.exists():
    load_dotenv(env_path)
    print(f"✅ 已加载配置文件: {env_path}")
else:
    print(f"⚠️  未找到 .env 文件，请复制 .env.example 并配置你的 API 密钥")


class Config:
    """配置类"""
    
    # OpenAI 配置
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    OPENAI_API_BASE = os.getenv("OPENAI_API_BASE", "https://api.openai.com/v1")
    
    # Anthropic 配置
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
    
    # 阿里通义千问配置
    DASHSCOPE_API_KEY = os.getenv("DASHSCOPE_API_KEY", "")
    
    # LangSmith 配置（可选）
    LANGCHAIN_TRACING_V2 = os.getenv("LANGCHAIN_TRACING_V2", "false").lower() == "true"
    LANGCHAIN_API_KEY = os.getenv("LANGCHAIN_API_KEY", "")
    LANGCHAIN_PROJECT = os.getenv("LANGCHAIN_PROJECT", "langgraph-react-agent")
    
    # 默认模型配置
    DEFAULT_MODEL_PROVIDER = "openai"  # "openai", "anthropic" 或 "dashscope"
    DEFAULT_OPENAI_MODEL = "gpt-4o-mini"
    DEFAULT_ANTHROPIC_MODEL = "claude-3-5-sonnet-20241022"
    DEFAULT_DASHSCOPE_MODEL = "qwen-plus"  # 或 "qwen-turbo", "qwen-max"
    DEFAULT_TEMPERATURE = 0
    
    @classmethod
    def validate(cls) -> bool:
        """验证配置是否有效"""
        if cls.DEFAULT_MODEL_PROVIDER == "openai":
            if not cls.OPENAI_API_KEY:
                print("❌ 错误: 未设置 OPENAI_API_KEY")
                return False
        elif cls.DEFAULT_MODEL_PROVIDER == "anthropic":
            if not cls.ANTHROPIC_API_KEY:
                print("❌ 错误: 未设置 ANTHROPIC_API_KEY")
                return False
        elif cls.DEFAULT_MODEL_PROVIDER == "dashscope":
            if not cls.DASHSCOPE_API_KEY:
                print("❌ 错误: 未设置 DASHSCOPE_API_KEY")
                return False
        
        return True
    
    @classmethod
    def print_config(cls):
        """打印当前配置"""
        print("\n" + "="*60)
        print("当前配置:")
        print("="*60)
        print(f"模型提供商: {cls.DEFAULT_MODEL_PROVIDER}")
        
        if cls.DEFAULT_MODEL_PROVIDER == "openai":
            print(f"OpenAI API Key: {'已设置' if cls.OPENAI_API_KEY else '未设置'}")
            print(f"OpenAI 模型: {cls.DEFAULT_OPENAI_MODEL}")
        elif cls.DEFAULT_MODEL_PROVIDER == "anthropic":
            print(f"Anthropic API Key: {'已设置' if cls.ANTHROPIC_API_KEY else '未设置'}")
            print(f"Anthropic 模型: {cls.DEFAULT_ANTHROPIC_MODEL}")
        elif cls.DEFAULT_MODEL_PROVIDER == "dashscope":
            print(f"DashScope API Key: {'已设置' if cls.DASHSCOPE_API_KEY else '未设置'}")
            print(f"通义千问模型: {cls.DEFAULT_DASHSCOPE_MODEL}")
        
        print(f"温度参数: {cls.DEFAULT_TEMPERATURE}")
        print(f"LangSmith 追踪: {'启用' if cls.LANGCHAIN_TRACING_V2 else '禁用'}")
        print("="*60 + "\n")


# 在导入时验证配置
if __name__ != "__main__":
    Config.validate()

