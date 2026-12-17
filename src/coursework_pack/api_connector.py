from abc import ABC, abstractmethod
from typing import Any


class APIConnector(ABC):
    """Базовый абстрактный класс для работы с API"""

    @abstractmethod
    def get_aeroplanes(self, country: str) ->  list[Any]:
        pass  # pragma: no cover
