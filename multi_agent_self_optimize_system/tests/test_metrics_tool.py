from pathlib import Path
from masys.tools.metrics_tools import CsvMetricAnalyzerTool

def test_metrics_tool():
    p = Path("examples/sample_metrics.csv")
    out = CsvMetricAnalyzerTool().run(str(p), qp=42, topk=3, target_iter=9100)
    assert out["ok"]
    assert len(out["top"]) == 3
