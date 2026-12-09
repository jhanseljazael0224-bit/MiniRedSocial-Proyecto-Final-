# MiniSocial

## Descripción del proyecto

MiniSocial es una pequeña red social desarrollada en Python como proyecto final de la asignatura Fundamentos de Programación.

El programa funciona mediante una interfaz por consola que permite a los usuarios registrarse, iniciar sesión, administrar sus perfiles, crear publicaciones, interactuar con otros usuarios y buscar contenido dentro de la plataforma.

El proyecto tiene como finalidad aplicar los conocimientos adquiridos durante la asignatura mediante el desarrollo de una aplicación funcional.

## Funcionalidades

### Registro y autenticación

- Registro de nuevos usuarios.
- Validación de correos electrónicos duplicados.
- Protección de contraseñas mediante hashing y salt.
- Inicio y cierre de sesión.

### Gestión de perfiles

- Visualización de información personal.
- Edición del nombre y descripción.
- Consulta de publicaciones propias.
- Visualización de estadísticas personales.

### Sistema de publicaciones

- Creación de publicaciones de texto.
- Visualización de publicaciones propias.
- Edición y eliminación de publicaciones.
- Generación de identificadores numéricos.
- Registro automático de fecha y hora.
- Validación de permisos de edición y eliminación.

### Interacciones sociales

- Dar y quitar likes.
- Comentar publicaciones.
- Visualizar comentarios.
- Seguir y dejar de seguir usuarios.

### Feed y búsqueda

- Visualización de publicaciones de todos los usuarios.
- Ordenamiento cronológico.
- Filtrado de publicaciones por usuario.
- Búsqueda mediante palabras clave.
- Visualización de publicaciones recientes.

## Tecnologías utilizadas

- Python.
- Pandas.
- PyArrow.
- Hashlib.
- Secrets.
- Datetime.
- Git y GitHub.

## Estructura del proyecto

| Archivo | Función |
|---|---|
| main.py | Menú principal de la aplicación. |
| registro_usuarios.py | Registro y autenticación de usuarios. |
| perfiles.py | Administración de perfiles. |
| publicaciones.py | Administración de publicaciones. |
| interacciones.py | Likes, comentarios y seguidores. |
| feed.py | Visualización, filtrado y búsqueda de contenido. |
| requirements.txt | Dependencias del proyecto. |

## Almacenamiento de información

El sistema utiliza archivos Parquet para conservar la información entre ejecuciones.

- users.parquet: información de los usuarios.
- posts.parquet: publicaciones.
- comments.parquet: comentarios.
- interactions.parquet: likes y seguidores.

## Instalación y ejecución

1. Descargar o clonar el repositorio.
2. Abrir la carpeta del proyecto en Visual Studio Code.
3. Instalar las dependencias mediante `python -m pip install -r requirements.txt`.
4. Ejecutar el programa mediante `python main.py`.

## Conceptos aplicados

Durante el desarrollo se utilizaron clases, objetos, funciones, listas, diccionarios, estructuras condicionales, ciclos, algoritmos de búsqueda, ordenamiento, validación de datos y almacenamiento permanente.

## Estado del proyecto

Proyecto académico en etapa final de integración y pruebas. El módulo de interacciones sociales está desarrollado y pendiente de integración con el menú principal.

## Información académica

**Asignatura:** Fundamentos de Programación.

**Profesor:** Carlos B. Ogando M.

**Proyecto final:** MiniSocial.

**Creadores**

• Jhansel Ureña: 2026-1397

• Prandy Pérez: 2026-1421

• Miguel Soto: 2026-1424

• Richard Cabrera Pennard: 2024-1769 
(Publicaciones y Feed) (Usuario de github Rich4rdCP)
