import subprocess
from typing import Any, Dict
from masys.tools.base import Tool

class ShellTool(Tool):
    name = "shell"
    description = "Run shell command; disabled unless config allows."
    def __init__(self, allow_shell: bool = False): self.allow_shell = allow_shell
    def run(self, command: str, cwd: str | None = None, timeout: int = 300) -> Dict[str, Any]:
        if not self.allow_shell: return {"ok": False, "error": "shell disabled", "command": command}
        try:
            p = subprocess.run(command, cwd=cwd, shell=True, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout)
            return {"ok": p.returncode == 0, "returncode": p.returncode, "stdout": p.stdout, "stderr": p.stderr}
        except subprocess.TimeoutExpired as e:
            return {"ok": False, "returncode": 124, "stdout": e.stdout or "", "stderr": e.stderr or "timeout"}
