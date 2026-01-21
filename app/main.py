import os

from langchain_openai import ChatOpenAI

from app.agents import IntentDecomposerAgent, PlannerAgent, Orchestrator


def run_demo(user_intent: str) -> None:
    llm = build_llm()
    decomposer = IntentDecomposerAgent(llm=llm)
    planner = PlannerAgent(llm=llm)
    orchestrator = Orchestrator(decomposer=decomposer, planner=planner)

    print("用户意图:", user_intent)
    print("\n子意图:")
    sub_intents = decomposer.decompose(user_intent)
    for item in sub_intents:
        print(f"- {item}")

    print("\n执行结果:")
    for result in orchestrator.run(user_intent):
        print(result)


def build_llm() -> ChatOpenAI | None:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return None
    return ChatOpenAI(
        model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        temperature=0,
    )


if __name__ == "__main__":
    run_demo("帮我查询北京天气，然后搜索附近的咖啡店并创建一个待办提醒")
