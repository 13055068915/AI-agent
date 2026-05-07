from pathlib import Path
from typing import Any, Dict
import pandas as pd
from masys.tools.base import Tool

class CsvMetricAnalyzerTool(Tool):
    name = "csv_metric_analyzer"
    description = "Analyze video coding CSV metrics and rank checkpoints."
    def run(self, csv_path: str, qp: int = 42, topk: int = 20, target_iter: int | None = None, neighbors: int = 10) -> Dict[str, Any]:
        p = Path(csv_path)
        if not p.exists(): return {"ok": False, "error": f"CSV not found: {csv_path}"}
        df = pd.read_csv(p); df.columns = df.columns.str.strip(); df = df.reset_index(drop=False)
        required = ["iter_num", "qp", "bpp_sur", "bpp_H266", "ssim_M", "ms_ssim_M", "vmaf_M"]
        missing = [c for c in required if c not in df.columns]
        if missing: return {"ok": False, "error": f"missing columns: {missing}"}
        df["ssim_m_plus_ms_ssim_m"] = df["ssim_M"] + df["ms_ssim_M"]
        cols = ["index", "iter_num", "qp", "bpp_sur", "bpp_H266", "ssim_M", "ms_ssim_M", "ssim_m_plus_ms_ssim_m", "vmaf_M"]
        df_qp = df[df["qp"] == qp].copy()
        top = df_qp.sort_values("ssim_m_plus_ms_ssim_m", ascending=False).head(topk)
        result = {"ok": True, "csv_path": str(p), "qp": qp, "top": top[cols].to_dict(orient="records")}
        if target_iter is not None:
            target = df_qp[df_qp["iter_num"] == target_iter].copy()
            if not target.empty:
                target_bpp = target.iloc[0]["bpp_sur"]
                sorted_bpp = df_qp.sort_values("bpp_sur").reset_index(drop=True)
                original_index = target.iloc[0]["index"]
                pos_list = sorted_bpp.index[sorted_bpp["index"] == original_index].tolist()
                if pos_list:
                    pos = pos_list[0]
                    near = sorted_bpp.iloc[max(0, pos - neighbors):pos + neighbors + 1].copy()
                    near["bpp_diff_from_target"] = near["bpp_sur"] - target_bpp
                    near["abs_bpp_diff_from_target"] = near["bpp_diff_from_target"].abs()
                    near = near.sort_values("ssim_m_plus_ms_ssim_m", ascending=False)
                    result["target"] = target[cols].to_dict(orient="records")
                    result["near_bpp_ranked"] = near[cols + ["bpp_diff_from_target", "abs_bpp_diff_from_target"]].to_dict(orient="records")
        return result
