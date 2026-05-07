from abc import ABC, abstractmethod
from masys.core.blackboard import Blackboard
from masys.core.schema import AgentResult, TaskSpec
from masys.llm.base import LLMBackend
from masys.tools.registry import ToolRegistry

class Agent(ABC):
    name = "Agent"
    role = "Generic agent"
    def __init__(self, llm: LLMBackend, tools: ToolRegistry):
        self.llm = llm; self.tools = tools
    def _call_llm(self, task: TaskSpec, blackboard: Blackboard, instruction: str) -> str:
        system = f"You are {self.name}.\nRole: {self.role}\nYou are part of a multi-agent self-optimization system."
        user = f"Task: {task.title}\n\nDescription:\n{task.description}\n\nContext:\n{task.context}\n\nBlackboard:\n{blackboard.get_recent_context()}\n\nInstruction:\n{instruction}"
        return self.llm.generate([{"role": "system", "content": system}, {"role": "user", "content": user}])
    @abstractmethod
    def run(self, task: TaskSpec, blackboard: Blackboard) -> AgentResult:
        raise NotImplementedError
