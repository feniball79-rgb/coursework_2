from typing import Any


class Aeroplane:
    """Хранит информацию о самолёте и валидирует данные при создании."""

    ICAO24_INDEX = 0
    ORIGIN_COUNTRY_INDEX = 2
    BARO_ALTITUDE_INDEX = 7
    VELOCITY_INDEX = 9

    _aircraft_num: str
    _origin_country: str
    _baro_altitude: float
    _velocity: float


    def __init__(self,
                 aircraft_num: Any,
                 origin_country: Any,
                 baro_altitude: Any,
                 velocity: Any) -> None:

        self.aircraft_num = aircraft_num
        self.origin_country = origin_country
        self.baro_altitude = baro_altitude
        self.velocity = velocity


    @classmethod
    def from_row(cls, row: list) -> "Aeroplane":
        return cls(
            aircraft_num=row[cls.ICAO24_INDEX],
            origin_country=row[cls.ORIGIN_COUNTRY_INDEX],
            baro_altitude=row[cls.BARO_ALTITUDE_INDEX],
            velocity=row[cls.VELOCITY_INDEX],
        )

    @property
    def aircraft_num(self):
        return self._aircraft_num

    @property
    def origin_country(self):
        return self._origin_country

    @property
    def baro_altitude(self):
        return self._baro_altitude

    @property
    def velocity(self):
        return self._velocity

    @aircraft_num.setter
    def aircraft_num(self, value: Any) -> None:
        if value is None:
            raise ValueError("Бортовой номер (icao24) не может быть None")
        value = value.strip()
        if not value:
            raise ValueError("Бортовой номер (icao24) не может быть пустым")
        self._aircraft_num = value

    @origin_country.setter
    def origin_country(self, value: Any) -> None:
        if value is None:
            raise ValueError("Страна регистрации не может быть None")
        value = value.strip()
        if not value:
            raise ValueError("Страна регистрации не может быть пустой")
        self._origin_country = value

    @baro_altitude.setter
    def baro_altitude(self, value: float) -> None:
        if value is None:
            raise ValueError("Высота не может быть None")
        try:
            value = float(value)
        except (TypeError, ValueError) as e:
            raise ValueError(
                f"Высота: значение {value!r} не является числом"
            ) from e

        self._baro_altitude = value


    @velocity.setter
    def velocity(self, value: Any) -> None:
        if value is None:
            raise ValueError("Скорость не может быть None")

        try:
            value = float(value)
        except (TypeError, ValueError) as e:
            raise ValueError(
                f"Скорость: значение {value!r} не является числом"
            ) from e

        if value < 0:
            raise ValueError(f"Скорость не может быть отрицательной: {value}")

        self._velocity = value


#     ## Преобразование набора данных в список объектов
#     # aeroplanes = Aeroplane.cast_to_object_list(aeroplanes)


if __name__ == "__main__":
    airplane = Aeroplane("av767c", "Cuba", 100, 200)
    print(airplane.aircraft_num)
    print(airplane.origin_country)
    print(airplane.baro_altitude)
    print(airplane.velocity)

