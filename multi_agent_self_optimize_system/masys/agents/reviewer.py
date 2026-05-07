from masys.agents.base import Agent
from masys.core.blackboard import Blackboard
from masys.core.schema import AgentResult, TaskSpec

class ReviewerAgent(Agent):
    name = "ReviewerAgent"
    role = "Review changes and risks."
    def run(self, task: TaskSpec, blackboard: Blackboard) -> AgentResult:
        content = self._call_llm(task, blackboard, "Review the current plan and identify major risks.")
        return AgentResult(self.name, "Review completed.", content, score=0.86)
