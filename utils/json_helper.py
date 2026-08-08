import json
import os

class JsonHelper:

    @staticmethod
    def load_json(filename):
        path = os.path.join("data", filename)

        if not os.path.exists(path):
            return []

        with open(path, "r") as file:
            return json.load(file)

    @staticmethod
    def save_json(filename, data):
        path = os.path.join("data", filename)

        with open(path, "w") as file:
            json.dump(data, file, indent=4)