from masys.agents.base import Agent
from masys.core.blackboard import Blackboard
from masys.core.schema import AgentResult, TaskSpec

class PlannerAgent(Agent):
    name = "PlannerAgent"
    role = "Plan multi-step workflow."
    def run(self, task: TaskSpec, blackboard: Blackboard) -> AgentResult:
        content = self._call_llm(task, blackboard, "Create a concrete multi-agent execution plan.")
        return AgentResult(self.name, "Execution plan created.", content, score=0.75)
