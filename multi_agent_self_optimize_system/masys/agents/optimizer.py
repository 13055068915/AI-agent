from masys.agents.base import Agent
from masys.core.blackboard import Blackboard
from masys.core.schema import AgentResult, TaskSpec
import re

class OptimizerAgent(Agent):
    name = "OptimizerAgent"
    role = "Synthesize next iteration."
    def run(self, task: TaskSpec, blackboard: Blackboard) -> AgentResult:
        content = self._call_llm(task, blackboard, "Generate next optimization plan and estimate round score.")
        m = re.search(r"score:\s*([0-9.]+)", content, flags=re.I)
        score = float(m.group(1)) if m else 0.88
        return AgentResult(self.name, "Next-round optimization plan generated.", content, score=score)
