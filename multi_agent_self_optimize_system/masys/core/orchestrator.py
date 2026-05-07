from pathlib import Path
from typing import List
from masys.agents import PlannerAgent, ResearchAgent, EngineerAgent, DebuggerAgent, EvaluatorAgent, ReviewerAgent, OptimizerAgent
from masys.core.blackboard import Blackboard
from masys.core.logger import JsonlLogger
from masys.core.schema import RoundReport, TaskSpec

class Orchestrator:
    def __init__(self, task: TaskSpec, llm, tools, output_dir, max_rounds: int = 3, stop_if_score_above: float = 0.95):
        self.task = task; self.llm = llm; self.tools = tools
        self.output_dir = Path(output_dir); self.output_dir.mkdir(parents=True, exist_ok=True)
        self.blackboard = Blackboard(self.output_dir)
        self.logger = JsonlLogger(self.output_dir / "events.jsonl")
        self.max_rounds = max_rounds; self.stop_if_score_above = stop_if_score_above
        self.agents = [PlannerAgent(llm, tools), ResearchAgent(llm, tools), EngineerAgent(llm, tools), DebuggerAgent(llm, tools), EvaluatorAgent(llm, tools), ReviewerAgent(llm, tools), OptimizerAgent(llm, tools)]

    def run(self) -> List[RoundReport]:
        self.blackboard.add_observation(self.task.description, source="task")
        self.logger.log("task_started", {"title": self.task.title})
        reports = []
        for rid in range(1, self.max_rounds + 1):
            report = RoundReport(round_id=rid)
            for agent in self.agents:
                result = agent.run(self.task, self.blackboard)
                self.blackboard.add_result(result)
                self.logger.log("agent_result", {"round_id": rid, "agent": agent.name, "score": result.score})
                attr = {
                    "PlannerAgent": "planner", "ResearchAgent": "research", "EngineerAgent": "engineering",
                    "DebuggerAgent": "debugging", "EvaluatorAgent": "evaluation", "ReviewerAgent": "review",
                    "OptimizerAgent": "optimization",
                }[agent.name]
                setattr(report, attr, result)
                if agent.name == "OptimizerAgent": report.final_score = result.score
            reports.append(report)
            self.blackboard.state["rounds"].append({"round_id": rid, "final_score": report.final_score})
            self.blackboard.save(); self._write_round(report)
            if report.final_score >= self.stop_if_score_above: break
        self._write_final(reports)
        return reports

    def _write_round(self, r: RoundReport):
        parts = [f"# Round {r.round_id}", f"Final score: {r.final_score:.3f}"]
        for name in ["planner", "research", "engineering", "debugging", "evaluation", "review", "optimization"]:
            res = getattr(r, name)
            if res: parts.append(f"\n## {name}\n\n**Summary:** {res.summary}\n\n{res.content}\n")
        (self.output_dir / f"round_{r.round_id:02d}.md").write_text("\n".join(parts), encoding="utf-8")

    def _write_final(self, reports):
        parts = ["# Final Multi-Agent Self-Optimization Report", ""]
        for r in reports:
            parts.append(f"- Round {r.round_id}: score={r.final_score:.3f}")
        (self.output_dir / "final_report.md").write_text("\n".join(parts), encoding="utf-8")
