import subprocess
from typing import Any, Dict
from masys.tools.base import Tool

class GitDiffTool(Tool):
    name = "git_diff"
    description = "Get git status and diff."
    def run(self, repo_dir: str = ".", max_chars: int = 16000) -> Dict[str, Any]:
        def cmd(c): return subprocess.run(c, cwd=repo_dir, shell=True, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        status = cmd("git status --short")
        diff = cmd("git diff --stat && git diff")
        text = diff.stdout[:max_chars]
        return {"ok": status.returncode == 0, "status": status.stdout, "diff": text, "truncated": len(diff.stdout) > max_chars, "stderr": status.stderr + diff.stderr}
