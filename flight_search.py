import requests
import dotenv
import os
import json

dotenv_file = dotenv.find_dotenv()
dotenv.load_dotenv(dotenv_file)

TOKEN = os.getenv("TOKEN")
BASE_URL = os.getenv("AMADEUS_BASE_URL")

BASE_URL_V1 = f"{BASE_URL}/v1"
BASE_URL_V2 = f"{BASE_URL}/v2"

API_KEY = os.getenv("AMADEUS_API_KEY")
SECRET = os.getenv("AMADEUS_API_SECRET")

class FlightSearch:
    #This class is responsible for talking to the Flight Search API.
    @staticmethod
    def _request_token():
        oauth = "https://test.api.amadeus.com/v1/security/oauth2/token"

        header = {
            "Content-Type": "application/x-www-form-urlencoded"
        }

        params = {
            "grant_type": "client_credentials",
            "client_id": API_KEY,
            "client_secret": SECRET
        }

        response = requests.post(
            url=oauth,
            data=params,
            headers=header
        )

        data = response.json()
        print(data)

        TOKEN = data['token_type'] + ' ' + data['access_token']

        os.environ["TOKEN"] = TOKEN

        dotenv.set_key(dotenv_file, "TOKEN", TOKEN)

    def __add_header(self):
        return {
            "Authorization": TOKEN
        }

    def __check_token(self):
        if TOKEN is None:
            self._request_token()

    # DONE: Search for City
    def get_city_info(self, keyword: str):
        """Search and return city's info, based on keyword"""
        
        self.__check_token()

        airport_city_url = f"{BASE_URL_V1}/reference-data/locations"

        params = {
            "subType": "CITY",
            "keyword": keyword,
            "page[limit]": 1,
            "view": "LIGHT"
        }

        response = requests.get(
            url=airport_city_url,
            params=params,
            headers = self.__add_header()
        )

        response.raise_for_status()

        return response.json()

    # DONE: Flight Offers Search API
    def get_flights(self, origin: str, dest: str, dept_date: str, return_date=None):
        """Get a number of flights from origin to dest in a specific date

        Args:
            origin (str): The city's IATA code to depart from
            dest (str): The destination's IATA code
            dept (str): The departure date (in an YYYY-MM-DD format)
            return_date (str, optional): The return date (in an YYYY-MM-DD format)

        Returns:
            Decoded Amadeus API's JSON response
        """
        
        self.__check_token()

        cheapest_date_url = f"{BASE_URL_V2}/shopping/flight-offers"

        params = {
            "originLocationCode": origin,
            "destinationLocationCode": dest,
            "travelClass": "ECONOMY",
            "departureDate": dept_date,
            "currencyCode": "USD",
            "adults": 1,
            "max": 5
        }

        if return_date:
            params["returnDate"] = return_date

        try:
            response = requests.get(
                url=cheapest_date_url,
                params=params,
                headers=self.__add_header()
            )

            response.raise_for_status()
        except requests.exceptions.HTTPError as e:
            print("An error occurred.")
            print(f"STATUS CODE {e.response.status_code}\nMESSAGE: {e.response.text}")

        return response.json()
        

if __name__ == "__main__":
    FlightSearch._request_token()