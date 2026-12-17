from typing import Any
from requests import get
from requests.exceptions import RequestException
from coursework_pack.api_connector import APIConnector


class APIAeroplanes(APIConnector):

    def __init__(self) -> None:
        self.openstreetmap_url = "https://nominatim.openstreetmap.org/search"
        self.opensky_url = "https://opensky-network.org/api/states/all?"
        self.aeroplanes = None

    @staticmethod
    def _get_json(url: str, headers: dict|None=None, params: dict|None=None) -> Any:
        """Вызывает GET-запрос, возвращает разобранный JSON или кидает RequestException"""
        response = get(url=url, headers=headers, params=params, timeout=3)
        response.raise_for_status()
        return response.json()


    def __get_aeroplanes(self, country: str) -> dict:
        headers_nominatim = {"User-Agent": "Test-app"}
        params_nominatim = {
            "country": country,
            "format": "json",
            "limit": 1}
        try:
            geo_state = self._get_json(
                url=self.openstreetmap_url,
                headers=headers_nominatim,
                params=params_nominatim)

            geo_coordinates = geo_state[0].get("boundingbox")

            params = {
                "lamin": float(geo_coordinates[0]),
                "lamax": float(geo_coordinates[1]),
                "lomin": float(geo_coordinates[2]),
                "lomax": float(geo_coordinates[3]),
            }

            sky_flot = self._get_json(
            url=self.opensky_url,
            headers=None,
            params=params)

            self.aeroplanes = sky_flot
            return self.aeroplanes

        except RequestException as r:
            print(f"Возникла ошибка: {r}")

    def get_aeroplanes(self, country: str) -> dict:
        """
        Запускает приватный метод __get_aeroplanes
        :param country:
        :return: dict
        """
        return self.__get_aeroplanes(country).get("states", [])


if __name__ == "__main__":
    api = APIAeroplanes()
    print(api.get_aeroplanes("Canada"))

    print(type(api.get_aeroplanes("Canada")))
    # print(len(api.get_aeroplanes('Canada')))
