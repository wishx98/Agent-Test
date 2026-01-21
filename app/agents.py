import json
import re
from dataclasses import dataclass
from typing import Any, List, Optional

from langchain_core.runnables import RunnableLambda
from langchain_core.output_parsers import StrOutputParser

from app.graph import TaskGraph, Node
from app.prompts import DECOMPOSE_PROMPT, PLAN_PROMPT
from app.skills import SKILL_REGISTRY


_SPLIT_PATTERN = re.compile(r"[，,。.;；\n]|然后|再|以及|并且|并")


@dataclass
class IntentDecomposerAgent:
    llm: Optional[Any] = None

    def decompose(self, intent: str) -> List[str]:
        if self.llm:
            chain = DECOMPOSE_PROMPT | self.llm | StrOutputParser()
            raw = chain.invoke({"intent": intent})
        else:
            chain = DECOMPOSE_PROMPT | RunnableLambda(self._simulate_llm)
            raw = chain.invoke({"intent": intent})
        return [line.strip() for line in raw.splitlines() if line.strip()]

    def _simulate_llm(self, prompt: str) -> str:
        intent_line = prompt.split("用户意图：")[-1].strip()
        chunks = [piece.strip() for piece in _SPLIT_PATTERN.split(intent_line) if piece.strip()]
        if not chunks:
            return intent_line
        return "\n".join(chunks)


@dataclass
class PlannerAgent:
    llm: Optional[Any] = None

    def plan(self, sub_intents: List[str]) -> TaskGraph:
        if self.llm:
            chain = PLAN_PROMPT | self.llm | StrOutputParser()
            payload = chain.invoke({"sub_intents": "\n".join(sub_intents)})
        else:
            chain = PLAN_PROMPT | RunnableLambda(self._simulate_llm)
            payload = chain.invoke({"sub_intents": "\n".join(sub_intents)})
        data = json.loads(payload)
        graph = TaskGraph()
        for node in data["nodes"]:
            graph.add_node(Node(node_id=node["id"], intent=node["intent"], skill=node["skill"]))
        for edge in data["edges"]:
            graph.add_edge(edge["from"], edge["to"])
        return graph

    def _simulate_llm(self, prompt: str) -> str:
        marker = "子意图列表："
        content = prompt.split(marker)[-1]
        intents = [line.strip() for line in content.splitlines() if line.strip()]
        nodes = []
        edges = []
        for index, intent in enumerate(intents, start=1):
            skill = self._match_skill(intent)
            nodes.append({"id": f"n{index}", "intent": intent, "skill": skill})
            if index > 1:
                edges.append({"from": f"n{index - 1}", "to": f"n{index}"})
        return json.dumps({"nodes": nodes, "edges": edges}, ensure_ascii=False)

    def _match_skill(self, intent: str) -> str:
        if any(keyword in intent for keyword in ["天气", "温度", "气象"]):
            return "weather"
        if any(keyword in intent for keyword in ["会议", "日程", "安排"]):
            return "meeting"
        if any(keyword in intent for keyword in ["待办", "记录", "提醒"]):
            return "todo"
        if any(keyword in intent for keyword in ["搜索", "查询", "查找"]):
            return "search"
        return "search"


@dataclass
class Orchestrator:
    decomposer: IntentDecomposerAgent
    planner: PlannerAgent

    def run(self, intent: str) -> List[str]:
        sub_intents = self.decomposer.decompose(intent)
        graph = self.planner.plan(sub_intents)
        results = []
        for node in graph.ordered_nodes():
            skill = SKILL_REGISTRY[node.skill]
            outcome = skill.handler(node.intent)
            results.append(f"{node.node_id}:{node.intent}:{outcome.payload}")
        return results
