# ============================================================
# MINISOCIAL - SISTEMA DE PUBLICACIONES
# Desarrollado por: Richard Cabrera Pennard
#
# Mi parte del proyecto consiste en permitir que los usuarios
# puedan crear, visualizar, editar y eliminar publicaciones.
#
# Estas cuatro operaciones se conocen como CRUD:
# Create: Crear.
# Read: Leer.
# Update: Actualizar.
# Delete: Eliminar.

# Para desarrollar este modulo utilizamos clases, objetos,
# funciones, listas, diccionarios, ciclos, condicionales,
# algoritmos de busqueda y almacenamiento en archivos Parquet.
# ============================================================

import os
from datetime import datetime

import pandas as pd
from interacciones import limpiar_post

ARCHIVO_POSTS = "posts.parquet"

COLUMNAS = ["post_id", "user_id", "content", "created_at"]


# Clase que representa una publicacion
class Publicacion:

    def __init__(self, post_id, usuario_id, contenido):

        self.post_id = post_id
        self.usuario_id = usuario_id
        self.contenido = contenido
        self.fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Convertir la publicacion en un diccionario
    def convertir_diccionario(self):

        return {
            "post_id": self.post_id,
            "user_id": self.usuario_id,
            "content": self.contenido,
            "created_at": self.fecha
        }


# Leer las publicaciones almacenadas
def leer_publicaciones():

    if os.path.exists(ARCHIVO_POSTS):

        return pd.read_parquet(ARCHIVO_POSTS).to_dict("records")

    return []


# Guardar las publicaciones
def guardar_publicaciones(publicaciones):

    tabla = pd.DataFrame(publicaciones, columns=COLUMNAS)

    tabla.to_parquet(ARCHIVO_POSTS, index=False)

    # Generar un identificador numerico unico
def generar_id_publicacion(publicaciones):

    id_mayor = 0

    for publicacion in publicaciones:

        if publicacion["post_id"] > id_mayor:
            id_mayor = publicacion["post_id"]

    return id_mayor + 1


# Crear una nueva publicacion
def crear_publicacion(usuario_id):

    contenido = input("Escribe tu publicacion: ").strip()

    if not contenido:

        print("La publicacion no puede estar vacia.")
        return

    publicaciones = leer_publicaciones()

    nuevo_id = generar_id_publicacion(publicaciones)

    nueva_publicacion = Publicacion(
        nuevo_id,
        int(usuario_id),
        contenido
    )

    publicaciones.append(
        nueva_publicacion.convertir_diccionario()
    )

    guardar_publicaciones(publicaciones)

    print("Publicacion creada correctamente.")
    print("ID de la publicacion:", nuevo_id)


# Visualizar las publicaciones propias
def visualizar_publicaciones(usuario_id):

    publicaciones = leer_publicaciones()

    encontradas = False

    print("\n===== MIS PUBLICACIONES =====")

    for publicacion in publicaciones:

        if publicacion["user_id"] == int(usuario_id):

            print("\nID:", publicacion["post_id"])
            print("Contenido:", publicacion["content"])
            print("Fecha:", publicacion["created_at"])
            print("------------------------------")

            encontradas = True

    if not encontradas:

        print("Todavia no tienes publicaciones.")


# Editar una publicacion existente
def editar_publicacion(usuario_id):

    visualizar_publicaciones(usuario_id)

    post_id = input("ID de la publicacion a editar: ")

    if not post_id.isdecimal():

        print("Debes ingresar un ID numerico.")
        return

    publicaciones = leer_publicaciones()

    for publicacion in publicaciones:

        if publicacion["post_id"] == int(post_id):

            if publicacion["user_id"] != int(usuario_id):

                print("No puedes editar publicaciones ajenas.")
                return

            nuevo_contenido = input(
                "Nuevo contenido: "
            ).strip()

            if not nuevo_contenido:

                print("El contenido no puede estar vacio.")
                return

            publicacion["content"] = nuevo_contenido

            guardar_publicaciones(publicaciones)

            print("Publicacion editada correctamente.")
            return

    print("Publicacion no encontrada.")


# Eliminar una publicacion existente
def eliminar_publicacion(usuario_id):

    visualizar_publicaciones(usuario_id)

    post_id = input("ID de la publicacion a eliminar: ")

    if not post_id.isdecimal():

        print("Debes ingresar un ID numerico.")
        return

    publicaciones = leer_publicaciones()

    for publicacion in publicaciones:

        if publicacion["post_id"] == int(post_id):

            if publicacion["user_id"] != int(usuario_id):

                print("No puedes eliminar publicaciones ajenas.")
                return

            confirmar = input(
                "Confirmar eliminacion (s/n): "
            ).strip().lower()

            if confirmar != "s":

                print("Eliminacion cancelada.")
                return

            limpiar_post(int(post_id))

            publicaciones.remove(publicacion)

            guardar_publicaciones(publicaciones)

            print("Publicacion eliminada correctamente.")
            return

    print("Publicacion no encontrada.")

    # Menu del sistema de publicaciones
def menu_publicaciones(usuario_id):

    while True:

        print("""
        ===== SISTEMA DE PUBLICACIONES =====

        1. Crear publicacion
        2. Ver mis publicaciones
        3. Editar publicacion
        4. Eliminar publicacion
        5. Volver
        """)

        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":

            crear_publicacion(usuario_id)

        elif opcion == "2":

            visualizar_publicaciones(usuario_id)

        elif opcion == "3":

            editar_publicacion(usuario_id)

        elif opcion == "4":

            eliminar_publicacion(usuario_id)

        elif opcion == "5":

            break

        else:

            print("Opcion incorrecta.")