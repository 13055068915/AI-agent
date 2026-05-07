from masys.agents.base import Agent
from masys.core.blackboard import Blackboard
from masys.core.schema import AgentResult, TaskSpec

class DebuggerAgent(Agent):
    name = "DebuggerAgent"
    role = "Identify bugs and debugging steps."
    def run(self, task: TaskSpec, blackboard: Blackboard) -> AgentResult:
        content = self._call_llm(task, blackboard, "List likely bugs and debugging checks.")
        return AgentResult(self.name, "Debug checklist generated.", content, score=0.78)
