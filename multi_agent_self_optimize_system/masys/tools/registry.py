from typing import Dict
from masys.tools.base import Tool

class ToolRegistry:
    def __init__(self):
        self.tools: Dict[str, Tool] = {}
    def register(self, tool: Tool) -> None:
        self.tools[tool.name] = tool
    def get(self, name: str) -> Tool:
        return self.tools[name]
    def describe(self) -> str:
        return "\n".join(f"- {n}: {t.description}" for n, t in self.tools.items())
