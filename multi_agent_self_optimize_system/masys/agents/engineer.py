from masys.agents.base import Agent
from masys.core.blackboard import Blackboard
from masys.core.schema import AgentResult, TaskSpec

class EngineerAgent(Agent):
    name = "EngineerAgent"
    role = "Translate research ideas into implementation changes."
    def run(self, task: TaskSpec, blackboard: Blackboard) -> AgentResult:
        content = self._call_llm(task, blackboard, "Propose concrete code and architecture changes.")
        return AgentResult(self.name, "Engineering proposal generated.", content, score=0.82)
