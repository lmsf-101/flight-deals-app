import json
from datetime import date

CITIES_JSON_FILE = "cities.json"

class DataManager:
    #This class is responsible for saving and loading city's info

    def __init__(self):
        self.data = self.load_city_data()

    def save_city_data(self, city_data: dict):
        with open(CITIES_JSON_FILE, 'w') as json_file:
            json.dump(city_data, json_file, indent=4)

    def load_city_data(self):
        with open(CITIES_JSON_FILE) as json_file:
            json_data = json.load(json_file)

        return json_data

    def get_list_of_cities(self):

        if isinstance(self.data["cities"], dict):
            return list(self.data["cities"].keys())
        else:
            return self.data["cities"]

    def add_to_city_dict(self, city: str, key: str, value):
            city_dict = self.data["cities"][city]

            city_dict[key] = value

            self.save_city_data(self.data)

    def get_city_info(self, city: str):
        return self.data["cities"][city]

    pass