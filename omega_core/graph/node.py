from dataclasses import dataclass, field
from typing import Any, Dict, List

@dataclass
class Node:
    id: str
    type: str
    inputs: Dict[str, Any] = field(default_factory=dict)
    outputs: Dict[str, Any] = field(default_factory=dict)
    deps: List[str] = field(default_factory=list)
    status: str = "pending"
    retries: int = 0
