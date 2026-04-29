import json
from datetime import datetime

def get_airport_file():
    with open('airports.json') as json_file:
        file_data = json.load(json_file)
    
    return file_data

def get_flights_file():
    with open('flights.json') as json_file:
        file_data = json.load(json_file)

    return file_data

class FlightData:
    #This class is responsible for structuring the flight data.
    def get_IATA_code(self, city_data):
        """Retrieve the city's IATA code based on the JSON response"""
        meta = city_data["meta"]

        if meta["count"] > 0:
            data = city_data['data']
            iata_code = data[0]['iataCode']
            return iata_code
        else:
            return None

    def get_flight_data(self, flights_json_data):
        #flights_data = get_flights_file()

        meta = flights_json_data["meta"]

        if meta["count"] > 0:
            city_flights = flights_json_data["data"]

            flights_dict = flights_json_data["dictionaries"]

            return city_flights, flights_dict

        else:
            return None, None


    def get_list_of_flights(self, flights_json_data):
        city_flights, flights_dict = self.get_flight_data(flights_json_data)

        if city_flights and flights_dict:
            flights_list = []

            for num, flight in enumerate(city_flights, start=1):
                itinerary = flight["itineraries"][0]

                duration, times, airport_codes = self.get_itinerary_details(itinerary)
                city_country_codes = self.get_city_country_codes_from_IATA_codes(flights_dict, airport_codes)
                price = self.get_price(flight["price"])
                formatted_codes = ' -> '.join(city_country_codes)

                flights_list.append(f"{num} : **{price}** -- {duration} [{formatted_codes}]" \
                    f" - TIME: ({times[0]} to {times[-1]}) ")

            return flights_list

        else:
            return None

    def get_itinerary_details(self, itinerary):
        """Retrieve duration, start-end times and airport codes from itinerary"""
        duration = self.get_duration(itinerary["duration"])

        segments = itinerary["segments"]

        origin_airport = segments[0]["departure"]
        og_airport_iata_code = origin_airport["iataCode"]
        og_airport_dept_time = origin_airport["at"]

        airport_codes = [og_airport_iata_code]

        for segment in segments:
            next_airport = segment["arrival"]["iataCode"]
            airport_codes.append(next_airport)

        dest_airport = segments[-1]["arrival"]
        dest_airport_arrival_time = dest_airport["at"]

        dept_time, arrival_time = self.convert_dept_times(
            [og_airport_dept_time, dest_airport_arrival_time]
        )

        return duration, (dept_time, arrival_time), airport_codes

    def get_duration(self, duration: str):
        return duration[2:4] + " " + duration[4:]

    def convert_dept_times(self, dept_times: list):
        formatted_times = []
        for dept_time in dept_times:
            dept_time_dt = datetime.strptime(dept_time, "%Y-%m-%dT%H:%M:%S")

            formatted_times.append(dept_time_dt.strftime("%d/%b/%Y - %H:%M"))
        
        return formatted_times[0], formatted_times[-1]

    def get_price(self, price_data):
        return f"${price_data["grandTotal"]} {price_data["currency"]}"

    def get_city_country_codes_from_IATA_codes(self, flight_dict: dict, iata_codes: list):
        extracted_codes = []
        locations_dict = flight_dict["locations"]
        
        for code in iata_codes:
            city_details = locations_dict[code]
            extracted_codes.append(f"{city_details["cityCode"]}/{city_details["countryCode"]}")

        return extracted_codes