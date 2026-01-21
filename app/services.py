from dataclasses import dataclass
from typing import Callable


@dataclass(frozen=True)
class ServiceResult:
    service: str
    payload: dict


def query_weather(city: str) -> ServiceResult:
    return ServiceResult(service="weather", payload={"city": city, "forecast": "sunny"})


def search_web(query: str) -> ServiceResult:
    return ServiceResult(service="web_search", payload={"query": query, "top_result": "示例结果"})


def create_todo(task: str) -> ServiceResult:
    return ServiceResult(service="todo", payload={"task": task, "status": "created"})


def schedule_meeting(topic: str) -> ServiceResult:
    return ServiceResult(service="calendar", payload={"topic": topic, "time": "tomorrow 10:00"})


def run_service(service: Callable[..., ServiceResult], **kwargs) -> ServiceResult:
    return service(**kwargs)
