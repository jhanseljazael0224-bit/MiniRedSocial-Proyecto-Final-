# -*- coding: utf-8 -*-
"""
MiniSocial - Parte 4: Interacciones sociales
Fundamentos de Programación - Prof. Carlos Ogando

Aquí están los likes, los comentarios y seguir / dejar de seguir.
Todo se guarda en archivos Parquet:

  interactions.parquet -> likes y seguimientos (la columna "type" los separa)
  comments.parquet     -> comentarios

  interactions: user_id | target_id | type ("like" o "follow")
      like   -> target_id es el id de la publicación
      follow -> target_id es el id del usuario seguido
  comments: comment_id | post_id | user_id | content | created_at

users.parquet y posts.parquet los manejan mis compañeros; aquí solo se leen
para comprobar que el usuario o la publicación existen.

Pandas se usa únicamente para leer y escribir el Parquet. La lógica
(búsqueda, conteo, validaciones) está hecha a mano con listas y diccionarios.
"""

import os
from datetime import datetime

import pandas as pd

CARPETA = "."              # los .parquet están en la misma carpeta que el código

# Nombres de columnas de users y posts. Si el equipo usa otros, se cambian aquí.
U_ID, U_NOM = "user_id", "name"
P_ID, P_AUT, P_TXT = "post_id", "user_id", "content"

COLS_I = ["user_id", "target_id", "type"]
COLS_C = ["comment_id", "post_id", "user_id", "content", "created_at"]
MAX_COM = 280              # largo máximo de un comentario


# ---------------------------------------------------------------- utilidades

def ruta(nombre):
    return os.path.join(CARPETA, nombre)


def leer(nombre):
    """Lee un parquet y lo devuelve como lista de diccionarios (una fila = un dict)."""
    r = ruta(nombre)
    if not os.path.exists(r):
        return []
    return pd.read_parquet(r).to_dict("records")


def guardar(nombre, filas, cols):
    os.makedirs(CARPETA, exist_ok=True)
    pd.DataFrame(filas, columns=cols).to_parquet(ruta(nombre), index=False)


def num(x):
    """Los ids se guardan como enteros; el menú principal puede pasarlos como texto."""
    return int(x)


def ahora():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def sig_id(filas, campo):
    """Siguiente id: el mayor que exista + 1 (así nunca se repite aunque se borren filas)."""
    m = 0
    for f in filas:
        if f[campo] > m:
            m = f[campo]
    return m + 1


def buscar(filas, **cond):
    """
    Búsqueda lineal. Recorre la lista y devuelve la posición de la primera
    fila que cumpla TODAS las condiciones, o -1 si no hay ninguna.
    """
    for i in range(len(filas)):
        ok = True
        for k in cond:
            if filas[i][k] != cond[k]:
                ok = False
                break
        if ok:
            return i
    return -1


def existe_usuario(id_u):
    return buscar(leer("users.parquet"), **{U_ID: id_u}) != -1


def existe_post(id_post):
    return buscar(leer("posts.parquet"), **{P_ID: id_post}) != -1


def nombre_de(id_u):
    us = leer("users.parquet")
    i = buscar(us, **{U_ID: id_u})
    if i == -1:
        return "(usuario desconocido)"
    return us[i][U_NOM]


# --------------------------------------------------------------------- likes

def dar_like(id_u, id_post):
    """Devuelve (ok, mensaje). No deja dar dos likes a la misma publicación."""
    id_u, id_post = num(id_u), num(id_post)
    if not existe_post(id_post):
        return False, "Esa publicación no existe."
    its = leer("interactions.parquet")
    if buscar(its, type="like", user_id=id_u, target_id=id_post) != -1:
        return False, "Ya le diste like a esa publicación."
    its.append({"user_id": id_u, "target_id": id_post, "type": "like"})
    guardar("interactions.parquet", its, COLS_I)
    return True, "Like agregado."


def quitar_like(id_u, id_post):
    id_u, id_post = num(id_u), num(id_post)
    its = leer("interactions.parquet")
    i = buscar(its, type="like", user_id=id_u, target_id=id_post)
    if i == -1:
        return False, "No le habías dado like a esa publicación."
    its.pop(i)
    guardar("interactions.parquet", its, COLS_I)
    return True, "Like quitado."


def contar(tipo, campo, valor):
    """Cuenta filas de interactions con ese type y ese valor en 'campo'."""
    n = 0
    for f in leer("interactions.parquet"):
        if f["type"] == tipo and f[campo] == valor:
            n += 1
    return n


def contar_likes(id_post):
    id_post = num(id_post)
    return contar("like", "target_id", id_post)


# ---------------------------------------------------------------- comentarios

def comentar(id_u, id_post, texto):
    """Solo se puede comentar publicaciones de OTROS usuarios (como pide el enunciado)."""
    id_u, id_post = num(id_u), num(id_post)
    texto = texto.strip()
    if texto == "":
        return False, "El comentario no puede estar vacío."
    if len(texto) > MAX_COM:
        return False, "El comentario es muy largo (máximo " + str(MAX_COM) + " caracteres)."

    ps = leer("posts.parquet")
    i = buscar(ps, **{P_ID: id_post})
    if i == -1:
        return False, "Esa publicación no existe."
    if ps[i][P_AUT] == id_u:
        return False, "Solo puedes comentar publicaciones de otros usuarios."

    cs = leer("comments.parquet")
    cs.append({"comment_id": sig_id(cs, "comment_id"), "post_id": id_post,
               "user_id": id_u, "content": texto, "created_at": ahora()})
    guardar("comments.parquet", cs, COLS_C)
    return True, "Comentario publicado."


def comentarios_de(id_post):
    """
    Comentarios de una publicación, del más viejo al más nuevo.
    No hace falta ordenar: los ids crecen con el tiempo y el archivo
    se va llenando en ese orden.
    """
    id_post = num(id_post)
    res = []
    for c in leer("comments.parquet"):
        if c["post_id"] == id_post:
            res.append(c)
    return res


# ------------------------------------------------------------------- seguir

def seguir(id_u, id_otro):
    id_u, id_otro = num(id_u), num(id_otro)
    if id_u == id_otro:
        return False, "No puedes seguirte a ti mismo."
    if not existe_usuario(id_otro):
        return False, "Ese usuario no existe."
    its = leer("interactions.parquet")
    if buscar(its, type="follow", user_id=id_u, target_id=id_otro) != -1:
        return False, "Ya sigues a ese usuario."
    its.append({"user_id": id_u, "target_id": id_otro, "type": "follow"})
    guardar("interactions.parquet", its, COLS_I)
    return True, "Ahora sigues a " + nombre_de(id_otro) + "."


def dejar_de_seguir(id_u, id_otro):
    id_u, id_otro = num(id_u), num(id_otro)
    its = leer("interactions.parquet")
    i = buscar(its, type="follow", user_id=id_u, target_id=id_otro)
    if i == -1:
        return False, "No sigues a ese usuario."
    its.pop(i)
    guardar("interactions.parquet", its, COLS_I)
    return True, "Dejaste de seguir a " + nombre_de(id_otro) + "."


def seguidores_de(id_u):
    """Ids de quienes siguen a id_u."""
    id_u = num(id_u)
    res = []
    for f in leer("interactions.parquet"):
        if f["type"] == "follow" and f["target_id"] == id_u:
            res.append(f["user_id"])
    return res


def siguiendo_a(id_u):
    """Ids de a quienes sigue id_u."""
    id_u = num(id_u)
    res = []
    for f in leer("interactions.parquet"):
        if f["type"] == "follow" and f["user_id"] == id_u:
            res.append(f["target_id"])
    return res


def contar_seguidores(id_u):
    id_u = num(id_u)
    return contar("follow", "target_id", id_u)


def contar_siguiendo(id_u):
    id_u = num(id_u)
    return contar("follow", "user_id", id_u)


# ------------------------------------------- para que lo usen los otros módulos

def limpiar_post(id_post):
    """
    Borra los likes y comentarios de una publicación.
    La parte 3 (publicaciones) debe llamarla cuando se elimine un post,
    si no quedarían likes y comentarios huérfanos.
    """
    id_post = num(id_post)
    its = [f for f in leer("interactions.parquet")
           if not (f["type"] == "like" and f["target_id"] == id_post)]
    cs = [c for c in leer("comments.parquet") if c["post_id"] != id_post]
    guardar("interactions.parquet", its, COLS_I)
    guardar("comments.parquet", cs, COLS_C)


# ------------------------------------------------------------ menú de consola

def pedir_num(msg):
    t = input(msg).strip()
    if t.isdigit():
        return int(t)
    print("Escribe un número válido.")
    return None


def ver_comentarios(id_post):
    id_post = num(id_post)
    ps = leer("posts.parquet")
    i = buscar(ps, **{P_ID: id_post})
    if i == -1:
        print("Esa publicación no existe.")
        return
    p = ps[i]
    print("\nPublicación #" + str(id_post) + " de " + nombre_de(p[P_AUT]) + ":")
    print("  " + str(p[P_TXT]))
    print("  Likes: " + str(contar_likes(id_post)))
    cs = comentarios_de(id_post)
    if len(cs) == 0:
        print("  Todavía no tiene comentarios.")
        return
    print("  Comentarios (" + str(len(cs)) + "):")
    for c in cs:
        print("   - " + nombre_de(c["user_id"]) + " (" + c["created_at"] + "): " + c["content"])


def ver_red(id_u):
    print("\nSeguidores: " + str(contar_seguidores(id_u)))
    for x in seguidores_de(id_u):
        print("   - " + nombre_de(x) + " (id " + str(x) + ")")
    print("Siguiendo: " + str(contar_siguiendo(id_u)))
    for x in siguiendo_a(id_u):
        print("   - " + nombre_de(x) + " (id " + str(x) + ")")


def menu_interacciones(id_u):
    """Menú de la parte 4. El menú principal solo tiene que llamar a esta función."""
    id_u = num(id_u)
    while True:
        print("\n--- Interacciones sociales ---")
        print("1. Dar like")
        print("2. Quitar like")
        print("3. Comentar una publicación")
        print("4. Ver comentarios de una publicación")
        print("5. Seguir a un usuario")
        print("6. Dejar de seguir a un usuario")
        print("7. Ver mis seguidores y a quién sigo")
        print("0. Volver")
        op = input("Opción: ").strip()

        if op == "0":
            return
        elif op == "1":
            n = pedir_num("Id de la publicación: ")
            if n is not None:
                print(dar_like(id_u, n)[1])
        elif op == "2":
            n = pedir_num("Id de la publicación: ")
            if n is not None:
                print(quitar_like(id_u, n)[1])
        elif op == "3":
            n = pedir_num("Id de la publicación: ")
            if n is not None:
                print(comentar(id_u, n, input("Tu comentario: "))[1])
        elif op == "4":
            n = pedir_num("Id de la publicación: ")
            if n is not None:
                ver_comentarios(n)
        elif op == "5":
            n = pedir_num("Id del usuario: ")
            if n is not None:
                print(seguir(id_u, n)[1])
        elif op == "6":
            n = pedir_num("Id del usuario: ")
            if n is not None:
                print(dejar_de_seguir(id_u, n)[1])
        elif op == "7":
            ver_red(id_u)
        else:
            print("Opción no válida.")
