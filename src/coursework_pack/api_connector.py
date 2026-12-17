from abc import ABC, abstractmethod
from typing import Self


class APIConnector(ABC):
    """Базовый абстрактный класс для работы с API"""

    @abstractmethod
    def get_aeroplanes(self, country: str) -> Self:
        pass  # pragma: no cover
