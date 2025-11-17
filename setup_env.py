"""
环境配置助手
帮助用户快速创建和配置 .env 文件
"""

import os
from pathlib import Path
import shutil


def setup_env():
    """设置环境变量文件"""
    
    project_root = Path(__file__).parent
    env_file = project_root / ".env"
    env_example = project_root / "env.example"
    
    print("\n" + "="*70)
    print("LangGraph ReAct Agent - 环境配置助手")
    print("="*70 + "\n")
    
    # 检查 .env 是否已存在
    if env_file.exists():
        print("⚠️  .env 文件已存在！")
        overwrite = input("是否要覆盖现有配置？(y/N): ").strip().lower()
        if overwrite != 'y':
            print("\n✅ 保持现有配置")
            return
        print()
    
    # 检查 env.example 是否存在
    if not env_example.exists():
        print("❌ 错误: 找不到 env.example 文件")
        return
    
    # 复制 env.example 到 .env
    shutil.copy(env_example, env_file)
    print(f"✅ 已创建 .env 文件: {env_file}\n")
    
    # 交互式配置
    print("请选择你要使用的模型提供商：")
    print("1. OpenAI (GPT-4, GPT-4o, GPT-4o-mini)")
    print("2. Anthropic (Claude)")
    print("3. 阿里通义千问 (Qwen)")
    print("4. 稍后手动配置")
    
    choice = input("\n请输入选项 (1-4): ").strip()
    
    if choice == "1":
        print("\n配置 OpenAI:")
        api_key = input("请输入你的 OPENAI_API_KEY: ").strip()
        if api_key:
            update_env_file(env_file, "OPENAI_API_KEY", api_key)
            print("✅ OpenAI API Key 已配置")
    
    elif choice == "2":
        print("\n配置 Anthropic Claude:")
        api_key = input("请输入你的 ANTHROPIC_API_KEY: ").strip()
        if api_key:
            update_env_file(env_file, "ANTHROPIC_API_KEY", api_key)
            print("✅ Anthropic API Key 已配置")
    
    elif choice == "3":
        print("\n配置阿里通义千问:")
        print("获取 API Key: https://dashscope.console.aliyun.com/apiKey")
        api_key = input("请输入你的 DASHSCOPE_API_KEY: ").strip()
        if api_key:
            update_env_file(env_file, "DASHSCOPE_API_KEY", api_key)
            print("✅ DashScope API Key 已配置")
    
    elif choice == "4":
        print(f"\n请手动编辑 {env_file} 文件配置 API 密钥")
    
    else:
        print("\n⚠️  无效的选项，请手动编辑 .env 文件")
    
    print("\n" + "="*70)
    print("配置完成！")
    print("="*70)
    print("\n下一步：")
    print("1. 如果需要修改配置，直接编辑 .env 文件")
    print("2. 运行示例: python quick_start.py")
    print("3. 或进入交互模式: python examples.py\n")


def update_env_file(env_file: Path, key: str, value: str):
    """更新 .env 文件中的配置项"""
    
    # 读取文件内容
    with open(env_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    # 更新或添加配置
    key_found = False
    for i, line in enumerate(lines):
        if line.strip().startswith(f"{key}=") or line.strip().startswith(f"# {key}="):
            lines[i] = f"{key}={value}\n"
            key_found = True
            break
    
    if not key_found:
        lines.append(f"\n{key}={value}\n")
    
    # 写回文件
    with open(env_file, 'w', encoding='utf-8') as f:
        f.writelines(lines)


if __name__ == "__main__":
    try:
        setup_env()
    except KeyboardInterrupt:
        print("\n\n已取消配置")
    except Exception as e:
        print(f"\n❌ 错误: {e}")

