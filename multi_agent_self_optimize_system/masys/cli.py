import argparse
from pathlib import Path
import yaml
from masys.core.orchestrator import Orchestrator
from masys.core.schema import TaskSpec
from masys.llm.factory import build_llm_backend
from masys.tools.registry import ToolRegistry
from masys.tools.file_tools import ReadFileTool, WriteFileTool
from masys.tools.shell_tools import ShellTool
from masys.tools.metrics_tools import CsvMetricAnalyzerTool
from masys.tools.git_tools import GitDiffTool

def build_tools(config):
    tool_cfg = config.get("tools", {})
    reg = ToolRegistry()
    reg.register(ReadFileTool()); reg.register(WriteFileTool())
    reg.register(ShellTool(allow_shell=bool(tool_cfg.get("allow_shell", False))))
    reg.register(CsvMetricAnalyzerTool()); reg.register(GitDiffTool())
    return reg

def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--config", required=True)
    args = parser.parse_args()
    config = yaml.safe_load(Path(args.config).read_text(encoding="utf-8"))
    task_cfg = config.get("task", {}); run_cfg = config.get("run", {}); llm_cfg = config.get("llm", {})
    task = TaskSpec(task_cfg.get("title", "Untitled"), task_cfg.get("description", ""), config.get("context", {}))
    orch = Orchestrator(task, build_llm_backend(llm_cfg.get("backend", "mock")), build_tools(config), run_cfg.get("output_dir", "runs/default"), int(run_cfg.get("max_rounds", 3)), float(run_cfg.get("stop_if_score_above", 0.95)))
    reports = orch.run()
    print(f"Finished {len(reports)} round(s). Output dir: {run_cfg.get('output_dir', 'runs/default')}")

if __name__ == "__main__": main()
