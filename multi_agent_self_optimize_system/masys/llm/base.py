from abc import ABC, abstractmethod
from typing import Dict, List

class LLMBackend(ABC):
    @abstractmethod
    def generate(self, messages: List[Dict[str, str]], **kwargs) -> str:
        raise NotImplementedError
