from masys.llm.base import LLMBackend
from masys.llm.mock import MockLLM

def build_llm_backend(name: str) -> LLMBackend:
    name = (name or "mock").lower()
    if name == "mock":
        return MockLLM()
    raise ValueError(f"Unknown LLM backend: {name}")
