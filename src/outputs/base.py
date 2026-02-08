from abc import ABC, abstractmethod
from typing import Any


class OutputStrategy(ABC):
    @property
    @abstractmethod
    def name(self) -> str:
        ...

    @abstractmethod
    def build_output_group(self, destination: str) -> dict[str, Any]:
        ...
