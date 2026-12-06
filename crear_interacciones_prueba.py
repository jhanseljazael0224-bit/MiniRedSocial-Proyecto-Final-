
import pandas as pd

# Relaciones de seguimiento entre usuarios
interacciones = [
    {
        "user_id": 2,
        "target_id": 1,
        "type": "follow"
    },
    {
        "user_id": 3,
        "target_id": 1,
        "type": "follow"
    },
    {
        "user_id": 1,
        "target_id": 2,
        "type": "follow"
    },
    {
        "user_id": 1,
        "target_id": 3,
        "type": "follow"
    },
    {
        "user_id": 3,
        "target_id": 2,
        "type": "follow"
    }
]

# Convertir los datos en una tabla
df = pd.DataFrame(interacciones)

# Guardar en formato Parquet
df.to_parquet("interactions.parquet", index=False)

print("Interacciones de prueba creadas correctamente.")
