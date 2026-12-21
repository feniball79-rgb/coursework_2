from typing import Any

from coursework_pack.base_aeroplane_filters import AeroplaneFilters


class SearchByAircraftNumber(AeroplaneFilters):
    """Ищет самолёт по его бортовому номеру (icao24)"""

    def __init__(self, aeroplanes: list[list[Any]], aircraft_num: str) -> None:
        super().__init__(aeroplanes)
        self.aircraft_num = aircraft_num.casefold()

    def filter(self) -> list[list[Any]]:
        return [p for p in self.aeroplanes if p[self.ICAO24_INDEX].casefold() == self.aircraft_num]


class SearchByCountryReg(AeroplaneFilters):
    """Ищет самолёты по стране регистрации."""

    def __init__(self, aeroplanes: list[list[Any]], orig_country: str) -> None:
        super().__init__(aeroplanes)
        self.orig_country = orig_country.casefold()

    def filter(self) -> list[list[Any]]:
        return [p for p in self.aeroplanes if p[self.ORIGIN_COUNTRY_INDEX].casefold() == self.orig_country]


class FilterByVelocity(AeroplaneFilters):
    """Фильтрует самолёты по диапазону горизонтальной скорости."""

    def __init__(self, aeroplanes: list[list[Any]], min_velocity: float, max_velocity: float) -> None:
        super().__init__(aeroplanes)
        self.min_velocity = min_velocity
        self.max_velocity = max_velocity

    def filter(self) -> list[list[Any]]:
        result = []
        for plane in self.aeroplanes:
            row = plane[self.VELOCITY_INDEX]
            if isinstance(row, bool):
                continue
            try:
                velocity = float(row)
            except (TypeError, ValueError):
                continue
            if self.min_velocity <= velocity <= self.max_velocity:
                result.append(plane)
        return result


class FilterByBaroAltitude(AeroplaneFilters):
    """Фильтрует самолёты по высоте полёта"""

    def __init__(self, aeroplanes: list[list[Any]], min_alt: float, max_alt: float) -> None:
        super().__init__(aeroplanes)
        self.min_alt = min_alt
        self.max_alt = max_alt

    def filter(self) -> list[Any]:
        result = []
        for plane in self.aeroplanes:
            row = plane[self.BARO_ALTITUDE_INDEX]
            if isinstance(row, bool):
                continue
            try:
                altitude = float(row)
            except (TypeError, ValueError):
                continue
            if self.min_alt <= altitude <= self.max_alt:
                result.append(plane)
        return result


if __name__ == "__main__":
    import json
    from pathlib import Path

    # Открытие файла с данными самолётов для проверки работы фильтров
    BASE_DIR = Path(__file__).resolve().parent.parent.parent
    path_file = BASE_DIR / "data" / "under_canada_aeroplanes.json"
    with open(path_file, "r") as f:
        aeroplanes = json.load(f)

    # # # Поиск по позывному самолёта
    # search_aircraft_num = SearchByAircraftNumber(aeroplanes, "3965b3")
    # print(search_aircraft_num.filter())
    #
    # # поиск самолётов по регистрации в определённой стране
    # orig_country_search = SearchByCountryReg(aeroplanes, "France")
    # res = orig_country_search.filter()
    # print(res)
    #
    # # запись нужного результата в файл, в директорию data/
    # path_file = BASE_DIR/"data"/"france_reg_aeroplanes.json"
    # with open(path_file,"w", encoding="utf-8") as file:
    #     json.dump(res, file, ensure_ascii=False, indent=4)

    # # Список самолётов для проверки фильтрации в разных ситуациях, например под индексом [9] velocity = str, Bool, а не float
    # aeroplanes = [['300ab0', 'ITY618  ', 'Italy', 1797535047, 1797535047, -70.386, 45.5158, 12192, False, "199.4", 217.14, 0, None, 12100.56, '0772', False, 0],
    #                ['a3ed7c', 'DAL2482 ', 'United States', 1797535048, 1797535048, -116.4916, 47.604, 9753.6, False, 190, 283.44, -0.33, None, 9829.8, '3036', False, 0],
    #                ['500504', 'T7G600  ', 'San Marino', 1797535047, 1797535047, -73.2018, 41.9921, 5113.02, False, True, 217.77, 8.13, None, 5113.02, '2462', False, 0],
    #                ['c07c92', 'WEN3824 ', 'Canada', 1797535047, 1797535047, -100.4117, 48.596, 7620, False, 186.66, "", 0.65, None, 7513.32, '0203', False, 0],
    #                ['a3696e', 'DAL2333 ', 'United States', 1797535048, 1797535048, -83.2944, 42.0857, 3048, False, 143.26, 308.15, -5.85, None, 2926.08, '5516', False, 0],
    #                ['a7cfb7', 'EDV5147 ', 'United States', 1797535047, 1797535048, -82.8535, 42.5018, 2125.98, False, 122.82, 254.45, 0, None, 2042.16, '4620', False, 0],
    #                ['c07e32', 'ACA341  ', 'Canada', 1797535048, 1797535048, -123.0639, 49.2826, 1897.38, False, 126.54, 280.3, -3.9, None, 1912.62, '1071', False, 0]]

    # ## Фильтрация по минимальной-максимальной горизонтальной скорости самолётов
    # filter_velocity = FilterByVelocity(aeroplanes, 130.0, 140.0)
    # print(filter_velocity.filter())

    # ## Фильтрация по минимальной-максимальной высоте
    # filter_altitude = FilterByBaroAltitude(aeroplanes, 1000.0, 3000.0)
    # print(filter_altitude.filter())
