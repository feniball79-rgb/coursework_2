from abc import ABC, abstractmethod
from typing import Any, Self


class BaseAeroplanes(ABC):
    """ Базовый абстрактный класс Aeroplanes """

    @classmethod
    @abstractmethod
    def get_aeroplanes(cls, *args: Any, **kwargs: Any) -> Self:
        pass  # pragma: no cover