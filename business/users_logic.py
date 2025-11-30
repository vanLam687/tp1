import bcrypt
from data.data_users import DataUsers

class UserLogic:
    def __init__(self, username, password):
        self.username = username.lower()
        self.password = password
        self.dh = DataUsers()

    def validate_passwords(self, password2):
        if self.password != password2:
            raise ValueError("\nLas contraseñas ingresadas no coinciden.")

    def validate_new_user(self):
        if self.dh.user_exists(self.username):
            raise ValueError("\nEl usuario que intenta registrar ya existe.")

    def hash_password(self):
        return bcrypt.hashpw(self.password.encode(), bcrypt.gensalt()).decode()
# dcvxcvxcvxcvxcvxvxcvxcvxv
    def check_password(self, hashed):
        return bcrypt.checkpw(self.password.encode(), hashed.encode())

    def create_user(self):
        self.validate_new_user()
        hashed = self.hash_password()
        self.dh.add_user(self.username, hashed)

    def login_user(self):
        hashed = self.dh.get_hashed_password(self.username)
        if not hashed:
            raise ValueError("\nNo se ha encontrado al usuario.")
        if not self.check_password(hashed):
            raise ValueError("\nLa contraseña ingresada es incorrecta.")
        return self.username