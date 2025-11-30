from business.users_logic import UserLogic
import pwinput

class Menu:
    def menu(self):
        while True:
            print("\n⁞ Menú ")
            print("1) ‟Crear un nuevo usuario”")
            print("2) ‟Ingresar usuario”")
            print("3) ‟Cancelar”")
            option = input("\nSeleccione una de las opciones: ")

            if option == "1":
                if not self.create_user():
                    break
            elif option == "2":
                if not self.login():
                    break
            elif option == "3":
                print("Hasta luegoooo")
                break
            else:
                print("La opción ingresada no es válida, intentalo de nuevo")

    def again(self):
        while True:
            opcion = input("\nQuieres intentarlo nuevamente? s/n: ").strip().lower()
            if opcion == 's':
                return True
            elif opcion == 'n':
                return False
            else:
                print("Ingresa s para sí o n para no.")

    def continuee(self):
        while True:
            opcion = input("\nQuieres volver al menú? s/n: ").strip().lower()
            if opcion == 's':
                return True
            elif opcion == 'n':
                print("\nHasta luegooooooooooooo")
                return False
            else:
                print("Ingresa s para sí o n para no.")

    def create_user(self):
        print("\n- Crear nuevo usuario: ")
        while True:
            username = input("\nIngrese su nombre de usuario: ")
            password = pwinput.pwinput("\nIngrese la contraseña: ", mask="•")
            passwordVer = pwinput.pwinput("\nRepita la contraseña: ", mask="•")

            while password != passwordVer:
                print("\nLas contraseñas no coinciden :(((")
                if not self.again():
                    return True
                password = pwinput.pwinput("\nIngrese la contraseña: ", mask="•")
                passwordVer = pwinput.pwinput("\nRepita la contraseña: ", mask="•")
            try:
                user_logic = UserLogic(username, password)
                user_logic.validate_passwords(passwordVer)
                user_logic.create_user()
                print("\nSu usuario ha sido creado con éxito.")
                return self.continuee()
            except ValueError as e:
                print("ERROR:", e)
                if not self.again():
                    return True

    def login(self):
        print("\n- Inicio de sesión del usuario ")
        while True:
            username = input("\nIngrese su nombre de usuario: ")
            password = pwinput.pwinput("\nIngrese su contraseña: ", mask="•")
            try:
                user_logic = UserLogic(username, password)
                user_logic.login_user()
                print("\nPudo ingresar con éxito :)")
                return self.continuee()
            except ValueError as e:
                print("ERROR:", e)
                if not self.again():
                    return True
