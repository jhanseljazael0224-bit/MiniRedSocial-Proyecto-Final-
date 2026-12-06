
import pandas as pd


class GestionPerfiles:

    # Constructor
    def __init__(self, usuario_id):
        self.usuario_id = str(usuario_id)

    # 1. Visualizar perfil
    def visualizar_perfil(self):

        usuarios = pd.read_parquet("users.parquet")

        perfil = usuarios[
            usuarios["user_id"].astype(str) == self.usuario_id
        ]

        if perfil.empty:
            print("Usuario no encontrado.")
            return

        usuario = perfil.iloc[0]

        descripcion = usuario["bio"]

        if pd.isna(descripcion) or not str(descripcion).strip():
            descripcion = "Sin descripción."

        print("\n========== MI PERFIL ==========")
        print("ID:", usuario["user_id"])
        print("Nombre:", usuario["name"])
        print("Correo:", usuario["email"])
        print("Descripción:", descripcion)
        print("Fecha de registro:", usuario["created_at"])
        print("===============================")

    # 2. Editar perfil
    def editar_perfil(self, nuevo_nombre, nueva_descripcion):

        usuarios = pd.read_parquet("users.parquet")

        perfil = (
            usuarios["user_id"].astype(str) == self.usuario_id
        )

        if not perfil.any():
            print("Usuario no encontrado.")
            return

        nuevo_nombre = nuevo_nombre.strip()

        if not nuevo_nombre:
            print("El nombre no puede estar vacío.")
            return

        usuarios.loc[perfil, "name"] = nuevo_nombre
        usuarios.loc[perfil, "bio"] = nueva_descripcion.strip()

        usuarios.to_parquet("users.parquet", index=False)

        print("Perfil actualizado correctamente.")

    # 3. Visualizar publicaciones
    def visualizar_publicaciones(self):

        publicaciones = pd.read_parquet("posts.parquet")

        publicaciones_usuario = publicaciones[
            publicaciones["user_id"].astype(str) == self.usuario_id
        ].copy()

        if publicaciones_usuario.empty:
            print("Todavía no tienes publicaciones.")
            return

        publicaciones_usuario["created_at"] = pd.to_datetime(
            publicaciones_usuario["created_at"],
            errors="coerce"
        )

        publicaciones_usuario = publicaciones_usuario.sort_values(
            by="created_at",
            ascending=False
        )

        print("\n===== MIS PUBLICACIONES =====")

        for _, publicacion in publicaciones_usuario.iterrows():

            print("\nID:", publicacion["post_id"])
            print("Contenido:", publicacion["content"])
            print("Fecha:", publicacion["created_at"])

        print("\n=============================")

    # 4. Consultar estadísticas
    def consultar_estadisticas(self):

        publicaciones = pd.read_parquet("posts.parquet")

        publicaciones_usuario = publicaciones[
            publicaciones["user_id"].astype(str) == self.usuario_id
        ]

        cantidad_publicaciones = len(publicaciones_usuario)

        interacciones = pd.read_parquet("interactions.parquet")

        seguimientos = interacciones[
            interacciones["type"].astype(str).str.strip().str.lower()
            == "follow"
        ]

        seguidores = seguimientos[
            seguimientos["target_id"].astype(str) == self.usuario_id
        ]["user_id"].nunique()

        siguiendo = seguimientos[
            seguimientos["user_id"].astype(str) == self.usuario_id
        ]["target_id"].nunique()

        print("\n===== ESTADÍSTICAS DEL PERFIL =====")
        print("Publicaciones:", cantidad_publicaciones)
        print("Seguidores:", seguidores)
        print("Siguiendo:", siguiendo)
        print("===================================")



