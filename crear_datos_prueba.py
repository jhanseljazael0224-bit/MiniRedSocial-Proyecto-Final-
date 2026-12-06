
import pandas as pd

# Información de nuestros usuarios de prueba
usuarios = [
    {
        "user_id": 1,
        "name": "Carlos",
        "email": "carlos@email.com",
        "password_hash": "hash_ficticio_1",
        "salt": "salt_ficticio_1",
        "bio": "Estudiante de programación.",
        "created_at": "2026-12-01"
    },
    {
        "user_id": 2,
        "name": "Maria",
        "email": "maria@email.com",
        "password_hash": "hash_ficticio_2",
        "salt": "salt_ficticio_2",
        "bio": "Me gusta la tecnología.",
        "created_at": "2026-12-02"
    },
    {
        "user_id": 3,
        "name": "Pedro",
        "email": "pedro@email.com",
        "password_hash": "hash_ficticio_3",
        "salt": "salt_ficticio_3",
        "bio": "Aprendiendo Python.",
        "created_at": "2026-12-03"
    }
]

# Datos en DataFrame
df = pd.DataFrame(usuarios)

# Información en formato Parquet
df.to_parquet("users.parquet", index=False)

print("Usuarios de prueba creados correctamente.")




