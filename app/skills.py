from dataclasses import dataclass
from typing import Callable, Dict

from app import services


@dataclass(frozen=True)
class Skill:
    name: str
    description: str
    handler: Callable[[str], services.ServiceResult]


def _weather_skill(intent: str) -> services.ServiceResult:
    return services.run_service(services.query_weather, city=intent)


def _search_skill(intent: str) -> services.ServiceResult:
    return services.run_service(services.search_web, query=intent)


def _todo_skill(intent: str) -> services.ServiceResult:
    return services.run_service(services.create_todo, task=intent)


def _meeting_skill(intent: str) -> services.ServiceResult:
    return services.run_service(services.schedule_meeting, topic=intent)


SKILL_REGISTRY: Dict[str, Skill] = {
    "weather": Skill(
        name="weather",
        description="查询天气",
        handler=_weather_skill,
    ),
    "search": Skill(
        name="search",
        description="搜索信息",
        handler=_search_skill,
    ),
    "todo": Skill(
        name="todo",
        description="创建待办",
        handler=_todo_skill,
    ),
    "meeting": Skill(
        name="meeting",
        description="安排会议",
        handler=_meeting_skill,
    ),
}
