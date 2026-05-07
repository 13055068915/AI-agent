from dataclasses import dataclass, field
from typing import Any, Dict, Optional

@dataclass
class AgentResult:
    agent_name: str
    summary: str
    content: str
    score: float = 0.0
    metadata: Dict[str, Any] = field(default_factory=dict)

@dataclass
class TaskSpec:
    title: str
    description: str
    context: Dict[str, Any] = field(default_factory=dict)

@dataclass
class RoundReport:
    round_id: int
    final_score: float = 0.0
    planner: Optional[AgentResult] = None
    research: Optional[AgentResult] = None
    engineering: Optional[AgentResult] = None
    debugging: Optional[AgentResult] = None
    evaluation: Optional[AgentResult] = None
    review: Optional[AgentResult] = None
    optimization: Optional[AgentResult] = None
