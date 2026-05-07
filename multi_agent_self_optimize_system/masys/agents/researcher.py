from masys.agents.base import Agent
from masys.core.blackboard import Blackboard
from masys.core.schema import AgentResult, TaskSpec

class ResearchAgent(Agent):
    name = "ResearchAgent"
    role = "Extract research insights."
    def run(self, task: TaskSpec, blackboard: Blackboard) -> AgentResult:
        content = self._call_llm(task, blackboard, "Analyze the research direction and propose model-level insights.")
        return AgentResult(self.name, "Research insights generated.", content, score=0.8)
