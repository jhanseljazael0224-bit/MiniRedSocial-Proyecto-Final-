import pandas as pd

# Publicaciones de nuestros usuarios
publicaciones = [
    {
        "post_id": 101,
        "user_id": 1,
        "content": "Hoy estoy aprendiendo Python.",
        "created_at": "2026-12-01 09:30:00"
    },
    {
        "post_id": 102,
        "user_id": 2,
        "content": "Me encanta la programación.",
        "created_at": "2026-12-02 10:00:00"
    },
    {
        "post_id": 103,
        "user_id": 1,
        "content": "Estoy desarrollando una red social.",
        "created_at": "2026-12-03 11:00:00"
    },
    {
        "post_id": 104,
        "user_id": 1,
        "content": "Mi primera publicación en la plataforma.",
        "created_at": "2026-12-02 08:00:00"
    },
    {
        "post_id": 105,
        "user_id": 2,
        "content": "Aprendiendo nuevas tecnologías.",
        "created_at": "2026-12-03 12:00:00"
    }
]

# Convertir los datos en una tabla
df = pd.DataFrame(publicaciones)

# Guardar en formato Parquet
df.to_parquet("posts.parquet", index=False)

print("Publicaciones de prueba creadas correctamente.")