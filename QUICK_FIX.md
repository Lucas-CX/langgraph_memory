# 快速修复指南

## 问题：未设置 DASHSCOPE_API_KEY 环境变量

### 原因
项目需要从 `.env` 文件加载 API 密钥，但 `.env` 文件不存在或未正确配置。

### 解决方案

#### 方法一：使用配置助手（最简单）✨

```bash
python setup_env.py
```

然后按照提示操作：
1. 选择你要使用的模型提供商（OpenAI / Anthropic / 阿里通义千问）
2. 输入对应的 API Key
3. 完成！

#### 方法二：手动配置

**步骤 1：创建 .env 文件**

Windows PowerShell:
```powershell
copy env.example .env
```

Linux/Mac:
```bash
cp env.example .env
```

**步骤 2：编辑 .env 文件**

用文本编辑器打开 `.env` 文件，根据你使用的模型填入对应的 API Key：

```env
# 如果使用阿里通义千问（推荐国内用户）
DASHSCOPE_API_KEY=sk-your-actual-dashscope-key-here

# 如果使用 OpenAI
# OPENAI_API_KEY=your-openai-key-here

# 如果使用 Anthropic Claude
# ANTHROPIC_API_KEY=your-anthropic-key-here
```

**步骤 3：获取 API Key**

- **阿里通义千问**: https://dashscope.console.aliyun.com/apiKey
- **OpenAI**: https://platform.openai.com/api-keys
- **Anthropic**: https://console.anthropic.com/settings/keys

**步骤 4：运行示例**

```bash
python quick_start.py
```

### 已修复的问题

✅ **在 `react_agent.py` 中添加了环境变量加载**
- 自动从项目目录或当前工作目录加载 `.env` 文件
- 支持多种路径查找

✅ **改进了 `quick_start.py` 的错误提示**
- 在运行前检查 `.env` 文件是否存在
- 提供清晰的配置步骤说明

✅ **创建了 `setup_env.py` 配置助手**
- 交互式配置向导
- 自动创建和更新 `.env` 文件
- 支持所有三种模型提供商

### 验证配置

运行以下命令验证配置是否正确：

```bash
python -c "from dotenv import load_dotenv; import os; load_dotenv(); print('DASHSCOPE_API_KEY:', 'OK' if os.getenv('DASHSCOPE_API_KEY') else 'NOT SET')"
```

如果显示 `DASHSCOPE_API_KEY: OK`，说明配置成功！

### 切换模型提供商

如果想使用其他模型，修改 `quick_start.py` 或 `examples.py` 中的参数：

```python
# 使用 OpenAI
agent = create_agent(
    model_name="gpt-4o-mini",
    model_provider="openai"
)

# 使用 Anthropic Claude
agent = create_agent(
    model_name="claude-3-5-sonnet-20241022",
    model_provider="anthropic"
)

# 使用阿里通义千问
agent = create_agent(
    model_name="qwen-plus",
    model_provider="dashscope"
)
```

### 常见问题

**Q: 我已经创建了 .env 文件，为什么还是报错？**

A: 确保：
1. `.env` 文件在项目根目录（与 `react_agent.py` 同级）
2. API Key 格式正确，没有多余的空格或引号
3. 重启 Python 程序

**Q: 如何验证 API Key 是否有效？**

A: 运行 `python quick_start.py`，如果能成功初始化 Agent 并执行任务，说明 API Key 有效。

**Q: 可以同时配置多个 API Key 吗？**

A: 可以！在 `.env` 文件中配置多个 Key，然后在代码中通过 `model_provider` 参数选择使用哪个。

---

**需要更多帮助？** 查看 [README.md](./README.md) 或 [USAGE_DASHSCOPE.md](./USAGE_DASHSCOPE.md)

