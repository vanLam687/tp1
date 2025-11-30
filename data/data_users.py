from data.data_helper import DataHelper

class DataUsers:
    def __init__(self):
        self.helper = DataHelper()

    def read(self):
        return self.helper.deserialize()

    def write(self, users):
        self.helper.serialize(users)

    def add_user(self, username, hashed_password):
        users = self.read()
        if any(u["username"] == username for u in users):
            raise ValueError("El usuario ya existe.")
        users.append({"username": username, "pwd": hashed_password})
        self.write(users)

    def user_exists(self, username):
        users = self.read()
        return any(u["username"] == username for u in users)

    def get_hashed_password(self, username):
        for user in self.read():
            if user["username"] == username:
                return user["pwd"]
        return None