
import pandas as pd
import hashlib
import secrets
import os


from datetime import datetime


# Clase para representar un usuario
class Usuario:

    def __init__(self, nombre, apellido, correo, contrasena):

        self.nombre = nombre
        self.apellido = apellido
        self.correo = correo

        # Generamos un salt para cada usuario
        self.salt = secrets.token_hex(16)

        # Convertimos la contraseña en un hash
        self.password_hash = generar_hash(contrasena, self.salt)


# Funcion para proteger la contraseña
def generar_hash(contrasena, salt):

    contrasena_bytes = contrasena.encode()
    salt_bytes = salt.encode()

    resultado = hashlib.pbkdf2_hmac(
        "sha256",
        contrasena_bytes,
        salt_bytes,
        600000
    )

    hash_contrasena = resultado.hex()

    return hash_contrasena


# Funcion para leer los usuarios registrados
def leer_usuarios():

    if os.path.exists("users.parquet"):

        usuarios = pd.read_parquet("users.parquet")

    else:

        usuarios = pd.DataFrame(columns=[
            "user_id",
            "name",
            "email",
            "password_hash",
            "salt",
            "bio",
            "created_at"
        ])

    return usuarios


# Funcion para verificar si existe un correo
def validar_correo(correo):

    usuarios = leer_usuarios()

    for email in usuarios["email"]:

        if correo == email.lower():

            return False

    return True


# Funcion para guardar un usuario
def guardar_usuario(usuario):

    usuarios = leer_usuarios()

    # Asignamos un ID al nuevo usuario
    if usuarios.empty:

        usuario_id = 1

    else:

        usuario_id = int(usuarios["user_id"].max()) + 1

    # Creamos un diccionario con los datos
    nuevo_usuario = {

        "user_id": usuario_id,
        "name": usuario.nombre + " " + usuario.apellido,
        "email": usuario.correo,
        "password_hash": usuario.password_hash,
        "salt": usuario.salt,
        "bio": "",
        "created_at": datetime.now().strftime("%Y-%m-%d")
    }

    # Convertimos el diccionario en una tabla
    nuevo_registro = pd.DataFrame([nuevo_usuario])

    # Unimos los usuarios anteriores con el nuevo
    usuarios = pd.concat(
        [usuarios, nuevo_registro],
        ignore_index=True
    )

    # Guardamos todos los usuarios
    usuarios.to_parquet("users.parquet", index=False)

    print("Usuario registrado correctamente.")


# Funcion para solicitar los datos del usuario
def ingreso_datos():

    print("Ingrese datos del nuevo usuario")

    nombre = input("Nombre: ").strip()
    apellido = input("Apellido: ").strip()
    correo = input("Correo: ").strip().lower()

    # Verificamos que los datos no esten vacios
    if nombre == "" or apellido == "" or correo == "":

        print("Debe completar todos los campos.")
        return

    # Verificamos si el correo ya existe
    if validar_correo(correo) == False:

        print("Este correo ya esta registrado.")
        return

    contrasena = input("Contraseña: ")

    # Validamos la longitud de la contraseña
    if len(contrasena) < 8:

        print("La contraseña debe tener minimo 8 caracteres.")
        return

    confirmar = input("Confirmar contraseña: ")

    # Verificamos que las contraseñas coincidan
    if contrasena != confirmar:

        print("Las contraseñas no coinciden.")
        return

    # Creamos el objeto usuario
    usuario = Usuario(nombre, apellido, correo, contrasena)

    # Guardamos el objeto
    guardar_usuario(usuario)


# Funcion para iniciar sesion
def login():

    print("Inicio de sesion")

    correo = input("Correo: ").strip().lower()
    contrasena = input("Contraseña: ")

    usuarios = leer_usuarios()

    # Recorremos los usuarios registrados
    for indice in range(len(usuarios)):

        usuario = usuarios.iloc[indice]

        # Buscamos el correo ingresado
        if correo == usuario["email"].lower():

            salt_guardado = usuario["salt"]

            hash_guardado = usuario["password_hash"]

            # Generamos el hash de la contraseña ingresada
            hash_ingresado = generar_hash(
                contrasena,
                salt_guardado
            )

            # Comparamos ambas contraseñas mediante sus hashes
            if hash_ingresado == hash_guardado:

                print("Bienvenido,", usuario["name"])

                return int(usuario["user_id"])

    print("Correo o contraseña incorrectos.")

    return None


# Funcion para cerrar sesion
def cerrar_sesion():

    print("Sesion cerrada correctamente.")

    return None


# Menu despues de iniciar sesion
def menu_usuario(usuario_id):

    while usuario_id != None:

        print("""
        1. Ver ID del usuario
        2. Cerrar sesion
        """)

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":

            print("ID del usuario:", usuario_id)

        elif opcion == "2":

            usuario_id = cerrar_sesion()

        else:

            print("Opcion incorrecta.")


# Menu principal
def opciones():

    while True:

        print("""
        ===== MiniSocial =====

        1. Nuevo usuario
        2. Login
        3. Cerrar terminal
        """)

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":

            ingreso_datos()

        elif opcion == "2":

            usuario_id = login()

            if usuario_id != None:

                menu_usuario(usuario_id)

        elif opcion == "3":

            print("Cerrando terminal...")
            break

        else:

            print("Opcion incorrecta.")


# Iniciar el programa
if __name__ == "__main__":

    opciones()
