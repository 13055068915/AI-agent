from masys.agents.base import Agent
from masys.core.blackboard import Blackboard
from masys.core.schema import AgentResult, TaskSpec

class EvaluatorAgent(Agent):
    name = "EvaluatorAgent"
    role = "Analyze metrics and checkpoint ranking."
    def run(self, task: TaskSpec, blackboard: Blackboard) -> AgentResult:
        content = self._call_llm(task, blackboard, "Evaluate metrics and propose selection criteria.")
        return AgentResult(self.name, "Evaluation strategy generated.", content, score=0.81)
