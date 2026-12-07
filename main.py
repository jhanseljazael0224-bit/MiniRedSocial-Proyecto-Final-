
from perfiles import GestionPerfiles
from registro_usuarios import ingreso_datos, login

def menu_perfil(usuario_id):

    # Crear el objeto del usuario actual
    perfil = GestionPerfiles(usuario_id)

    while True:

        print("\n========== GESTIÓN DE PERFILES ==========")
        print("1. Visualizar mi perfil")
        print("2. Editar mi perfil")
        print("3. Ver mis publicaciones")
        print("4. Consultar estadísticas")
        print("5. Salir")
        print("=========================================")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":

            perfil.visualizar_perfil()

        elif opcion == "2":

            print("\n===== EDITAR PERFIL =====")

            nuevo_nombre = input("Nuevo nombre: ")

            nueva_descripcion = input(
                "Nueva descripción: "
            )

            perfil.editar_perfil(
                nuevo_nombre,
                nueva_descripcion
            )

        elif opcion == "3":

            perfil.visualizar_publicaciones()

        elif opcion == "4":

            perfil.consultar_estadisticas()

        elif opcion == "5":

            print("Saliendo de Gestión de Perfiles...")
            break

        else:

            print("Opción incorrecta. Intente nuevamente.")


# Prueba independiente del módulo
if __name__ == "__main__":

    usuario_actual = input(
        "Introduzca el ID del usuario: "
    )

    menu_perfil(usuario_actual)

