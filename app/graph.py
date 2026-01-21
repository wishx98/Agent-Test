from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class Node:
    node_id: str
    intent: str
    skill: str


@dataclass
class Edge:
    source: str
    target: str


@dataclass
class TaskGraph:
    nodes: Dict[str, Node] = field(default_factory=dict)
    edges: List[Edge] = field(default_factory=list)

    def add_node(self, node: Node) -> None:
        self.nodes[node.node_id] = node

    def add_edge(self, source: str, target: str) -> None:
        self.edges.append(Edge(source=source, target=target))

    def ordered_nodes(self) -> List[Node]:
        return list(self.nodes.values())
