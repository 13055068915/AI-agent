from abc import ABC, abstractmethod
from typing import Any, Dict

class Tool(ABC):
    name: str
    description: str
    @abstractmethod
    def run(self, **kwargs) -> Dict[str, Any]:
        raise NotImplementedError
