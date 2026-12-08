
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

def formato_correo(correo):

    if correo.count("@") != 1:
        return False

    if " " in correo:
        return False

    partes = correo.split("@")

    nombre = partes[0]
    dominio = partes[1]

    if nombre == "" or dominio == "":
        return False

    if "." not in dominio:
        return False

    if dominio.startswith(".") or dominio.endswith("."):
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

    # Validar nombre
    while True:

        nombre = input("Nombre: ").strip()

        if nombre.replace(" ", "").isalpha():
            break

        else:
            print("Nombre invalido.")

    # Validar apellido
    while True:

        apellido = input("Apellido: ").strip()

        if apellido.replace(" ", "").isalpha():
            break

        else:
            print("Apellido invalido.")

    # Validar correo
    while True:

        correo = input("Correo: ").strip().lower()

        if correo == "":
            print("El correo es obligatorio.")

        elif not formato_correo(correo):
            print("Correo invalido.")

        elif not validar_correo(correo):
            print("Este correo pertenece a otro usuario.")

        else:
            break

    # Validar contraseña
    while True:

        contrasena = input("Contrasena: ")

        if contrasena.strip() == "":
            print("La contrasena es obligatoria.")

        elif len(contrasena) < 8:
            print("Debe tener minimo 8 caracteres.")

        else:

            confirmar = input("Confirmar contrasena: ")

            if contrasena == confirmar:
                break

            else:
                print("Las contrasenas no coinciden.")

    # Crear el objeto
    usuario = Usuario(nombre, apellido, correo, contrasena)

    # Guardar el usuario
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
