#This file will need to use the DataManager,FlightSearch, FlightData, NotificationManager classes to achieve the program requirements.
from flight_search import FlightSearch
from data_manager import DataManager
from flight_data import FlightData
import time

ORIGIN_CITY='MTY'

CITIES = [
    "Austin",
    "Mexico City",
    "Nagoya",
    "Milan"
]

def check_for_IATA_codes(flight_api: FlightSearch, flight_data: FlightData):
    iata_codes = {}
    """Get the cities IATA codes, if available"""
    for city in CITIES:
        city_data = flight_api.get_city_info(city)

        city_IATA = flight_data.get_IATA_code(city_data)

        if city_IATA:
            print(f"Found {city} IATA code : {city_IATA}")
            iata_codes[city] = city_IATA
        else:
            print(f"{city} IATA code was NOT FOUND")

        time.sleep(2)

    return iata_codes

def print_list_of_flights(city: str, city_flights):
    print(f"\n{city.upper()} FLIGHTS:\n")
    for flight in city_flights:
        print(flight)
    print("--------------------------------\n")


def display_list_of_flights(origin: str, dest: str, dept_date: str, city:str):
    city_flights_data = flight_api.get_flights(
        origin=origin,
        dest=dest,
        dept_date=dept_date
    )

    city_flights = flight_data.get_list_of_flights(city_flights_data)

    if city_flights:
        print_list_of_flights(city, city_flights)
    else:
        print(f"Flights from {origin} to {city} are **Unavailable** in {dept_date}")


def get_flights_from_iata_codes(iata_codes: dict, dept_date: str):
    for city, code in iata_codes.items():
        display_list_of_flights(
            origin=ORIGIN_CITY,
            dest=code,
            dept_date=dept_date,
            city=city
        )

        time.sleep(2)


if __name__ == '__main__':
    flight_api = FlightSearch()
    flight_data = FlightData()

    # Check if cities have IATA codes in the API test env:
    iata_codes = check_for_IATA_codes(flight_api, flight_data)
    
    # For every IATA code retrieved, print out flights based on the Departure Date:
    dept_date = "2026-02-17"
    get_flights_from_iata_codes(iata_codes, dept_date)
