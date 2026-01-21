# LangChain 模拟 Agent 框架

该示例展示了一个基于 LangChain 的多子代理框架：

1. **IntentDecomposerAgent**：把用户自然语言意图拆成多个子意图。
2. **PlannerAgent**：将子意图编排为任务图，并匹配对应的技能。
3. **Orchestrator**：根据任务图调用模拟服务（skills）。

## 目录结构

```
app/
  agents.py      # 子代理与编排器
  graph.py       # 任务图定义
  main.py        # 示例入口
  prompts.py     # LangChain Prompt 模板
  services.py    # 模拟服务
  skills.py      # 技能注册
```

## 运行示例

```bash
python -m app.main
```

如果希望启用 `ChatOpenAI`，请先设置环境变量（示例）： 

```bash
export OPENAI_API_KEY="your_api_key"
export OPENAI_BASE_URL="https://your-base-url/v1"
export OPENAI_MODEL="gpt-4o-mini"
```

## 设计要点

- **Prompt + Skills**：所有子代理都由 Prompt 驱动，并通过技能注册表映射到服务。
- **任务图建模**：PlannerAgent 输出 JSON，构建节点与依赖边。
- **模拟执行**：通过 mock 服务体现完整的调用链。

## 兼容的 LLM 接入方式（示例）

如果你已有自定义的 `api key` 与 `base_url`，除了 `ChatOpenAI`，LangChain 还有其他选择：

- **兼容 OpenAI API 的模型**：仍可使用 `ChatOpenAI`，通过 `base_url`/`api_base` 指向自定义网关。
- **其他官方集成**：例如 `ChatAnthropic`、`ChatGoogleGenerativeAI`、`ChatVertexAI` 等，各有独立的认证方式。
- **自定义/第三方**：如果服务实现了 OpenAI 兼容协议，可继续使用 `ChatOpenAI`；否则可实现自定义 `BaseChatModel` 适配器。

> 说明：具体模型包与参数略有差异，建议在你的环境中按实际供应商的 SDK/文档进行配置。
