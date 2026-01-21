from langchain_core.prompts import PromptTemplate

DECOMPOSE_PROMPT = PromptTemplate.from_template(
    """
你是一个任务拆解助手。请将用户意图拆解为多个子意图列表。
要求：
- 输出使用中文
- 每个子意图保持自然语言
- 只返回列表，每行一个子意图

用户意图：{intent}
""".strip()
)

PLAN_PROMPT = PromptTemplate.from_template(
    """
你是一个任务编排助手。你会根据子意图列表构建执行计划。
要求：
- 输出为 JSON
- 包含 nodes 和 edges 两个字段
- nodes: 每个节点包含 id、intent、skill
- edges: 每条边包含 from、to

子意图列表：
{sub_intents}
""".strip()
)
