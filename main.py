
from perfiles import GestionPerfiles
from registro_usuarios import ingreso_datos, login, cerrar_sesion
from publicaciones import menu_publicaciones


# Menu principal
def terminal():

    while True:

        print("""
        ===== MiniSocial =====

        1. Registrar nuevo usuario
        2. Iniciar sesion
        3. Cerrar terminal
        """)

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":

            ingreso_datos()

        elif opcion == "2":

            usuario_id = login()

            if usuario_id is not None:

                menu_usuario(usuario_id)

        elif opcion == "3":

            print("Cerrando terminal...")
            break

        else:

            print("Opcion incorrecta.")


# Menu despues de iniciar sesion
def menu_usuario(usuario_id):

    while usuario_id is not None:

        print("""
        ===== Menu de usuario =====

        1. Gestion de perfiles
        2. Publicaciones
        3. Interacciones sociales
        4. Cerrar sesion
        """)

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":

            menu_perfil(usuario_id)

        elif opcion == "2":

            menu_publicaciones(usuario_id)

        elif opcion == "3":

            print("Interacciones pendientes.")

        elif opcion == "4":

            usuario_id = cerrar_sesion()

        else:

            print("Opcion incorrecta.")


# Gestion de perfiles
def menu_perfil(usuario_id):

    perfil = GestionPerfiles(usuario_id)

    while True:

        print("""
        ===== Gestion de perfiles =====

        1. Visualizar mi perfil
        2. Editar mi perfil
        3. Ver mis publicaciones
        4. Consultar estadisticas
        5. Volver
        """)

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":

            perfil.visualizar_perfil()

        elif opcion == "2":

            nuevo_nombre = input("Nuevo nombre: ")
            nueva_descripcion = input("Nueva descripcion: ")

            perfil.editar_perfil(
                nuevo_nombre,
                nueva_descripcion
            )

        elif opcion == "3":

            perfil.visualizar_publicaciones()

        elif opcion == "4":

            perfil.consultar_estadisticas()

        elif opcion == "5":

            break

        else:

            print("Opcion incorrecta.")


# Ejecutar el programa
if __name__ == "__main__":

    terminal()
