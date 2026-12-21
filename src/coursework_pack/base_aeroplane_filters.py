from abc import ABC, abstractmethod
from typing import Any


class AeroplaneFilters(ABC):
    """Базовый абстрактный класс фильтров самолётов."""

    ICAO24_INDEX = 0
    ORIGIN_COUNTRY_INDEX = 2
    BARO_ALTITUDE_INDEX = 7
    VELOCITY_INDEX = 9

    def __init__(self, aeroplanes: list[list[Any]]) -> None:
        self.aeroplanes = aeroplanes

    @abstractmethod
    def filter(self) -> list[list[Any]]:
        pass  # pragma: no cover


