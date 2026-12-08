# ============================================================
# MINISOCIAL - SISTEMA DE FEED Y BUSQUEDA
# Desarrollado por: Richard Cabrera Pennard
#
# Mi parte del proyecto tambien consiste en permitir que los
# usuarios puedan ver y buscar las publicaciones de los demas.
#
# Este modulo permite realizar las siguientes operaciones:
# Ver todas las publicaciones.
# Ordenar las publicaciones por fecha.
# Filtrar publicaciones por usuario.
# Buscar publicaciones por palabras clave.
#
# Para desarrollar este modulo utilizamos funciones, listas,
# diccionarios, ciclos, condicionales, funciones lambda,
# algoritmos de busqueda y ordenamiento de publicaciones.
# ============================================================

"""Sistema de feed y busqueda de MiniSocial."""

from publicaciones import leer_publicaciones
from registro_usuarios import leer_usuarios


# Obtener el nombre del autor
def obtener_nombre(usuario_id):
    """Busca el nombre del usuario mediante su ID."""

    usuarios = leer_usuarios()

    for usuario in usuarios:

        if usuario["user_id"] == usuario_id:

            return usuario["name"]

    return "Usuario desconocido"


# Ordenar las publicaciones por fecha
def ordenar_publicaciones(publicaciones):
    """Ordena las publicaciones de reciente a antigua."""

    return sorted(
        publicaciones,
        key=lambda publicacion: publicacion["created_at"],
        reverse=True
    )


# Mostrar las publicaciones
def mostrar_publicaciones(publicaciones):
    """Muestra el contenido de las publicaciones."""

    if not publicaciones:

        print("No se encontraron publicaciones.")
        return

    publicaciones = ordenar_publicaciones(publicaciones)

    for publicacion in publicaciones:

        print("\n--------------------------------")
        print("ID:", publicacion["post_id"])
        print("Autor:", obtener_nombre(publicacion["user_id"]))
        print("Contenido:", publicacion["content"])
        print("Fecha:", publicacion["created_at"])
        print("--------------------------------")


# Mostrar todas las publicaciones
def mostrar_feed():
    """Visualiza las publicaciones de todos los usuarios."""

    publicaciones = leer_publicaciones()

    print("\n===== FEED PRINCIPAL =====")

    mostrar_publicaciones(publicaciones)


# Filtrar publicaciones por usuario
def filtrar_por_usuario():
    """Busca publicaciones por el nombre de su autor."""

    nombre = input("Nombre del usuario: ").strip().lower()

    if not nombre:

        print("Debes introducir un nombre.")
        return

    publicaciones = leer_publicaciones()

    resultados = []

    for publicacion in publicaciones:

        autor = obtener_nombre(publicacion["user_id"])

        if nombre in autor.lower():

            resultados.append(publicacion)

    mostrar_publicaciones(resultados)


# Buscar publicaciones por palabras clave
def buscar_publicaciones():
    """Busca coincidencias dentro de las publicaciones."""

    palabra = input("Palabra clave: ").strip().lower()

    if not palabra:

        print("Debes introducir una palabra.")
        return

    publicaciones = leer_publicaciones()

    resultados = []

    for publicacion in publicaciones:

        if palabra in publicacion["content"].lower():

            resultados.append(publicacion)

    mostrar_publicaciones(resultados)


# Menu de feed y busqueda
def menu_feed():
    """Permite seleccionar las funciones del feed."""

    while True:

        print("""
        ===== FEED Y BUSQUEDA =====

        1. Ver todas las publicaciones
        2. Filtrar por usuario
        3. Buscar por palabra clave
        4. Volver
        """)

        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":

            mostrar_feed()

        elif opcion == "2":

            filtrar_por_usuario()

        elif opcion == "3":

            buscar_publicaciones()

        elif opcion == "4":

            break

        else:

            print("Opcion incorrecta.")