from coursework_pack.api_connector import APIConnector
from requests import get


class APIAdapter(APIConnector):

    def __init__(self, country) -> dict:
        self.openstreetmap_url = 'https://nominatim.openstreetmap.org/search?<params>'
        self.opensky_url = 'https://opensky-network.org/api/states/all?'
        self.aeroplanes = None
        self.country = country

    def get_aeroplanes(self, country):
        self.__get_aeroplanes(country)

    def __get_aeroplanes(self, country):
        headers_nominatim = {'User-Agent': 'learning'}
        params_nominatim = {
            'country': country,
            'format': 'json',
            'limit': 1,
        }
        response = get(url= self.openstreetmap_url, headers= headers_nominatim, params= params_nominatim)
        data = response.json()

        geo_coordinates = data[0].get('boundingbox')

        params = {
            'lamin': geo_coordinates[0],
            'lamax': geo_coordinates[1],
            'lomin': geo_coordinates[2],
            'lomax': geo_coordinates[3],
        }

        response = get(url=self.opensky_url, params=params)
        self.aeroplanes = response.json()


if __name__ == "__main__":
    api = APIAdapter()
    api.get_aeroplanes('Canada')