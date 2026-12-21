from typing import Any


class Aeroplane:
    """Хранит информацию о самолёте и валидирует данные при создании."""

    _velocity: float
    _baro_altitude: float
    _origin_country: str
    _aircraft_num: str

    def __init__(self, velocity: Any, baro_altitude: Any, origin_country: Any, aircraft_num: Any) -> None:
        self.velocity = velocity
        self.baro_altitude = baro_altitude
        self.origin_country = origin_country
        self.aircraft_num = aircraft_num








#
#     # def filter_by_min_speed(aeroplanes: list, min_speed: float) -> list:
#     #     return [a for a in aeroplanes if a.velocity >= min_speed]
#
#     ## Преобразование набора данных в список объектов
#     # aeroplanes = Aeroplane.cast_to_object_list(aeroplanes)
#
#
# if __name__ == "__main__":
#     pass
