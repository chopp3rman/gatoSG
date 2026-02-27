from entities.user import User
from getpass import getpass

def register_user():
    name = input("Nombre: ")
    account = input("Cuenta: ")
    curp = input("CURP: ")
    password = getpass("Contraseña: ")

    # Validar si ya existe la cuenta
    if User.check_account_exists(account):
        print("La cuenta ya existe!!!")
        return

    User.insert(name, account, curp, password)
    print("Usuario registrado correctamente!!")


def view_users():
    users = User.get_users()
    if not users:
        print("\nNo hay usuarios registrados.")
        return

    print("\n--- Lista de Usuarios ---")
    for user in users:
        print(f"Nombre: {user.name} | Cuenta: {user.account} | CURP: {user.curp}")
    print("-------------------------\n")
    
def login():
    account = input("Cuenta: ")
    password = getpass("Contraseña: ")
    number = input("numbero de tarjeta: ")

    user = User.get_user_by_account(account)
    tarjeta = tarjeta.get_tarjeta_by_number(number)
    if user and tarjeta and user.password == password and tarjeta.number == number:
        return True
    else:
        return False
    
    #user and user.password == password 

if __name__ == "__main__":
    print("Inicio de sesión")
    if login():
        print("Seleccione una opcion del menú")
        print("1.- Registrar un usuario")
        print("2.- Consultar usuarios")
        option = int(input())

        if option == 1:
            register_user()
        elif option == 2:
            view_users()
    else:
        print("Credenciales invalidas")


