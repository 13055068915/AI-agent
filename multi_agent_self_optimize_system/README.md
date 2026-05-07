# Multi-Agent Self-Optimization System

一个复杂一些、可扩展的多 Agent 协同自优化系统模板，适合科研代码迭代、实验分析、模型结构设计、自动 Debug、方案评审和循环优化。

默认使用 `MockLLM`，不接入任何外部 API 也能跑通完整流程。后续你可以把 `masys/llm` 下的 backend 替换成 Claude / OpenAI / 本地大模型接口。

## Agents

- PlannerAgent：任务拆解与路线规划
- ResearchAgent：论文/背景/方案分析
- EngineerAgent：代码修改方案生成
- DebuggerAgent：报错定位与修复建议
- EvaluatorAgent：实验指标分析
- ReviewerAgent：质量审查与风险评估
- OptimizerAgent：根据反馈生成下一轮优化方向

## Quick Start

```bash
pip install -r requirements.txt
python -m masys.cli --config configs/video_coding_demo.yaml
```

输出目录：

```text
runs/demo_run/
```

## For video coding research

这个系统适合做：

- 5F MCTF / share pair / temporal cue / propagated feature 方案推演
- 训练日志和 CSV 结果分析
- checkpoint 选择
- RD / BD-rate 分析思路整理
- 报错定位
- 下一轮实验计划生成

## Replace MockLLM

实现一个新的 `LLMBackend`：

```python
class YourBackend(LLMBackend):
    def generate(self, messages, **kwargs):
        return your_model_call(messages)
```

然后在 `masys/llm/factory.py` 注册。
