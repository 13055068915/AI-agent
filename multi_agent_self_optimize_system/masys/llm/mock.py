from typing import Dict, List
from masys.llm.base import LLMBackend

class MockLLM(LLMBackend):
    def generate(self, messages: List[Dict[str, str]], **kwargs) -> str:
        system = messages[0]["content"] if messages else ""
        if "PlannerAgent" in system:
            return "Plan:\n1. Clarify metrics.\n2. Inspect experiment signals.\n3. Design low-risk model change.\n4. Debug likely tensor/flow issues.\n5. Evaluate checkpoint selection.\n6. Review risks.\n7. Produce next experiment plan."
        if "ResearchAgent" in system:
            return "Research summary:\n- Multi-frame references should be reliability-weighted.\n- Propagated feature is safer than propagated pixels.\n- Use temporal cue and match confidence to suppress far-frame ghosting."
        if "EngineerAgent" in system:
            return "Engineering proposal:\n- Keep MCTF fusion formula.\n- Direct warp Y references.\n- Propagate far reference features through near frames.\n- Use propagated ref_feat in shared pair evaluator."
        if "DebuggerAgent" in system:
            return "Debug checklist:\n- Verify flow direction.\n- Check [B,T,C,H,W].\n- For invalid refs use strength=0.\n- If feature resolution differs, rescale flow before feature warp."
        if "EvaluatorAgent" in system:
            return "Evaluation summary:\n- Rank qp=42 by ssim_M+ms_ssim_M.\n- Also check nearest-bpp neighborhood.\n- Final selection should use multi-QP RD/BD-rate."
        if "ReviewerAgent" in system:
            return "Review:\nStrengths: modular and stable.\nRisks: far-frame occlusion and bitrate increase.\nVerdict: proceed, then add match_conf if ghosting appears."
        if "OptimizerAgent" in system:
            return "Next optimization plan:\nRound score: 0.88\n1. Train propfeat variant.\n2. Compare with 5F temporalcue.\n3. If bpp rises, lower far ref_strength to 0.35.\n4. If ghosting appears, multiply far weights by match_conf."
        return "Generic response."
