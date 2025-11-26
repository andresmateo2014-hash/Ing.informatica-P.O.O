import argparse
import getpass
import sys
users = {}

def register_user():
    while True:
        username = input("Nombre de usuario: ").strip()
        if not username:
            print("El nombre no puede estar vacío. Intente de nuevo.")
            continue
        if username in users:
            print("Ese usuario ya existe. Elija otro nombre.")
            return False
        password = getpass.getpass("Contraseña: ")
        if not password:
            print("La contraseña no puede estar vacía. Intente de nuevo.")
            continue
        users[username] = password
        print(f"Usuario '{username}' registrado correctamente.")
        return True

def show_users():
    if not users:
        print("No hay usuarios registrados.")
        return
    print("Usuarios registrados:")
    for u in users:
        print(f"- {u}")

def login_user():
    username = input("Nombre de usuario: ").strip()
    if not username:
        print("El nombre no puede estar vacío.")
        return False
    if username not in users:
        print("Usuario no encontrado.")
        return False
    password = getpass.getpass("Contraseña: ")
    if users.get(username) == password:
        print("Ha iniciado con éxito.")
        return True
    else:
        print("Contraseña incorrecta.")
        return False

def menu_loop():
    while True:
        print("\n--- Menú ---")
        print("1) Registrar usuario")
        print("2) Mostrar usuarios")
        print("3) Ingresar usuario existente")
        print("0) Salir")
        choice = input("Elija una opción: ").strip()
        if choice == "1":
            register_user()
        elif choice == "2":
            show_users()
        elif choice == "3":
            login_user()
        elif choice == "0":
            print("Saliendo...")
            break
        else:
            print("Opción no válida. Intente nuevamente.")
if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Menú simple de registro de usuarios (diccionario en memoria).')
    parser.add_argument('--test', action='store_true', help='Ejecutar pruebas automáticas simples.')
    args = parser.parse_args()
    if args.test:
        run_tests()
        sys.exit(0)

    try:
        menu_loop()
    except KeyboardInterrupt:
        print('\nInterrumpido. Saliendo...')