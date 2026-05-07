from pathlib import Path
from typing import Any, Dict
from masys.tools.base import Tool

class ReadFileTool(Tool):
    name = "read_file"
    description = "Read text file."
    def run(self, path: str, max_chars: int = 12000) -> Dict[str, Any]:
        p = Path(path)
        if not p.exists(): return {"ok": False, "error": f"file not found: {path}"}
        text = p.read_text(encoding="utf-8", errors="ignore")
        return {"ok": True, "path": str(p), "text": text[:max_chars], "truncated": len(text) > max_chars}

class WriteFileTool(Tool):
    name = "write_file"
    description = "Write text file."
    def run(self, path: str, text: str) -> Dict[str, Any]:
        p = Path(path); p.parent.mkdir(parents=True, exist_ok=True); p.write_text(text, encoding="utf-8")
        return {"ok": True, "path": str(p)}
