import json
from pathlib import Path
from typing import Any, Dict, List
from masys.core.schema import AgentResult

class Blackboard:
    def __init__(self, output_dir: str | Path):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.state: Dict[str, Any] = {"observations": [], "artifacts": {}, "agent_results": [], "rounds": []}

    def add_observation(self, text: str, source: str = "system") -> None:
        self.state["observations"].append({"source": source, "text": text})

    def add_artifact(self, name: str, value: Any) -> None:
        self.state["artifacts"][name] = value

    def add_result(self, result: AgentResult) -> None:
        self.state["agent_results"].append({
            "agent_name": result.agent_name,
            "summary": result.summary,
            "content": result.content,
            "score": result.score,
            "metadata": result.metadata,
        })

    def get_recent_context(self, max_chars: int = 8000) -> str:
        parts: List[str] = []
        for obs in self.state.get("observations", [])[-10:]:
            parts.append(f"[Observation:{obs['source']}]\n{obs['text']}")
        for res in self.state.get("agent_results", [])[-10:]:
            parts.append(f"[Agent:{res['agent_name']} score={res['score']}]\nSummary: {res['summary']}\n{res['content']}")
        text = "\n\n".join(parts)
        return text[-max_chars:] if len(text) > max_chars else text

    def save(self) -> None:
        (self.output_dir / "blackboard.json").write_text(json.dumps(self.state, ensure_ascii=False, indent=2), encoding="utf-8")
