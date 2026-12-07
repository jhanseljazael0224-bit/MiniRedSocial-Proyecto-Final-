
import pandas as pd
import hashlib
import secrets
import os

from datetime import datetime


class Usuario:

    def __init__(self, nombre, apellido, correo, contrasena):

        self.nombre = nombre + " " + apellido
        self.correo = correo
        self.salt = secrets.token_hex(16)
        self.password_hash = generar_hash(contrasena, self.salt)


# Proteger la contraseña
def generar_hash(contrasena, salt):

    resultado = hashlib.pbkdf2_hmac(
        "sha256",
        contrasena.encode(),
        salt.encode(),
        600000
    )

    return resultado.hex()


# Leer los usuarios registrados
def leer_usuarios():

    if os.path.exists("users.parquet"):
        return pd.read_parquet("users.parquet").to_dict("records")

    return []


# Verificar si el correo ya existe
def validar_correo(correo):

    usuarios = leer_usuarios()

    for usuario in usuarios:

        if usuario["email"].lower() == correo:
            return False

    return True


# Generar el ID del nuevo usuario
def generar_id():

    usuarios = leer_usuarios()

    id_mayor = 0

    for usuario in usuarios:

        if usuario["user_id"] > id_mayor:
            id_mayor = usuario["user_id"]

    return id_mayor + 1


# Guardar el usuario
def guardar_usuario(usuario):

    usuarios = leer_usuarios()

    nuevo_usuario = {
        "user_id": generar_id(),
        "name": usuario.nombre,
        "email": usuario.correo,
        "password_hash": usuario.password_hash,
        "salt": usuario.salt,
        "bio": "",
        "created_at": datetime.now().strftime("%Y-%m-%d")
    }

    usuarios.append(nuevo_usuario)

    tabla = pd.DataFrame(usuarios)

    tabla.to_parquet("users.parquet", index=False)

    print("Usuario registrado correctamente.")


# Registrar un nuevo usuario
def ingreso_datos():

    print("Ingrese datos del nuevo usuario")

    nombre = input("Nombre: ").strip()
    apellido = input("Apellido: ").strip()

    # Validar el correo
    while True:

        correo = input("Correo: ").strip().lower()

        if "@" not in correo or "." not in correo:
            print("Correo invalido.")

        elif validar_correo(correo):
            break

        else:
            print("Este correo ya esta registrado.")

    # Validar la contraseña
    while True:

        contrasena = input("Contraseña: ")

        if len(contrasena) < 8:
            print("Debe tener minimo 8 caracteres.")

        else:

            confirmar = input("Confirmar contraseña: ")

            if contrasena == confirmar:
                break

            else:
                print("Las contraseñas no coinciden.")

    usuario = Usuario(nombre, apellido, correo, contrasena)

    guardar_usuario(usuario)


# Iniciar sesion
def login():

    print("Inicio de sesion")

    correo = input("Correo: ").strip().lower()
    contrasena = input("Contraseña: ")

    usuarios = leer_usuarios()

    for usuario in usuarios:

        if usuario["email"].lower() == correo:

            salt = usuario["salt"]

            hash_ingresado = generar_hash(contrasena, salt)

            if hash_ingresado == usuario["password_hash"]:

                print("Bienvenido", usuario["name"])

                return usuario["user_id"]

    print("Correo o contraseña incorrectos.")

    return None


# Cerrar sesion
def cerrar_sesion():

    print("Sesion cerrada correctamente.")

    return None
