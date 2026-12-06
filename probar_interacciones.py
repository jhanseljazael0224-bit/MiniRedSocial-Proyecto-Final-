# -*- coding: utf-8 -*-
"""
Pruebas de la parte 4. Crea datos falsos en una carpeta temporal
(no toca los parquet reales del proyecto) y comprueba cada caso.
Se corre con:  python probar_interacciones.py
"""

import tempfile

import pandas as pd

import interacciones as it

tmp = tempfile.mkdtemp()
it.CARPETA = tmp

# usuarios y publicaciones de mentira, con las mismas columnas que usa el grupo
pd.DataFrame({"user_id": [1, 2, 3], "name": ["Ana", "Luis", "Marta"]}
             ).to_parquet(tmp + "/users.parquet", index=False)
pd.DataFrame({"post_id": [10, 11], "user_id": [1, 2],
              "content": ["Hola mundo", "Mi primer post"]}
             ).to_parquet(tmp + "/posts.parquet", index=False)
# un follow que ya existía antes (como el de crear_interacciones_prueba.py)
pd.DataFrame({"user_id": [1], "target_id": [3], "type": ["follow"]}
             ).to_parquet(tmp + "/interactions.parquet", index=False)

n = 0


def chk(nombre, cond):
    global n
    n += 1
    print(("OK   " if cond else "FALLA"), nombre)
    assert cond, nombre


# --- likes
chk("dar like", it.dar_like(2, 10)[0])
chk("like repetido se rechaza", not it.dar_like(2, 10)[0])
chk("solo cuenta 1 like", it.contar_likes(10) == 1)
chk("like a post que no existe", not it.dar_like(2, 99)[0])
chk("otro usuario sí puede dar like", it.dar_like(3, 10)[0])
chk("2 likes en total", it.contar_likes(10) == 2)
chk("quitar like", it.quitar_like(2, 10)[0])
chk("quitar like que no existe", not it.quitar_like(2, 10)[0])
chk("1 like tras quitar", it.contar_likes(10) == 1)
chk("se puede volver a dar like", it.dar_like(2, 10)[0])

# --- comentarios
chk("comentar post ajeno", it.comentar(2, 10, "Qué bien!")[0])
chk("comentario vacío", not it.comentar(2, 10, "   ")[0])
chk("comentario demasiado largo", not it.comentar(2, 10, "x" * 281)[0])
chk("no comentar el propio post", not it.comentar(1, 10, "yo mismo")[0])
chk("comentar post inexistente", not it.comentar(2, 99, "hola")[0])
it.comentar(3, 10, "Concuerdo")
cs = it.comentarios_de(10)
chk("2 comentarios en el post 10", len(cs) == 2)
chk("orden: el más viejo primero", cs[0]["content"] == "Qué bien!" and cs[1]["content"] == "Concuerdo")
chk("post 11 sin comentarios", it.comentarios_de(11) == [])

# --- seguir
chk("seguir", it.seguir(2, 1)[0])
chk("seguir dos veces se rechaza", not it.seguir(2, 1)[0])
chk("no seguirse a sí mismo", not it.seguir(1, 1)[0])
chk("seguir usuario inexistente", not it.seguir(2, 99)[0])
it.seguir(3, 1)
chk("Ana tiene 2 seguidores", it.contar_seguidores(1) == 2)
chk("Luis sigue a 1", it.contar_siguiendo(2) == 1)
chk("lista de seguidores de Ana", sorted(it.seguidores_de(1)) == [2, 3])
chk("dejar de seguir", it.dejar_de_seguir(2, 1)[0])
chk("dejar de seguir sin seguir", not it.dejar_de_seguir(2, 1)[0])
chk("Ana queda con 1 seguidor", it.contar_seguidores(1) == 1)

# --- el id puede llegar como texto
chk("id como texto en seguir", it.seguir("3", "2")[0])
chk("id como texto en likes", it.dar_like("3", "11")[0])
chk("mismo like con int es duplicado", not it.dar_like(3, 11)[0])
it.dejar_de_seguir("3", "2")
it.quitar_like("3", "11")

# --- persistencia (releer del disco = otra ejecución)
chk("persisten likes y follows en el parquet",
    len(pd.read_parquet(tmp + "/interactions.parquet")) == 4)
chk("el follow que ya existía se conservó", it.siguiendo_a(1) == [3])
chk("persisten comentarios", len(pd.read_parquet(tmp + "/comments.parquet")) == 2)

# --- limpieza al borrar un post
it.limpiar_post(10)
chk("limpiar_post quita likes y comentarios",
    it.contar_likes(10) == 0 and it.comentarios_de(10) == [])
chk("limpiar_post no toca los follows", it.contar_seguidores(1) == 1)

print("\nTodo bien:", n, "pruebas pasaron.")
