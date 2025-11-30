import json
import os

class DataHelper:
    def __init__(self, filepath="data/users.json"):
        self.filepath = filepath
        if not os.path.exists(self.filepath):
            self.serialize([])

    def serialize(self, users_list):
        data = {"users": users_list}
        with open(self.filepath, "w") as f:
            json.dump(data, f, indent= 4)

    def deserialize(self):
        with open(self.filepath, "r") as f:
            data = json.load(f)
        return data.get("users", [])