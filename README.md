# Practica 3: Autenticacion y autorizacion con JWT en Flask

- **Apellidos:** Ticona Atahuichi
- **Nombres:** Luz Maria
- **Paralelo:** B
- **CI:** 12395016
- **Fecha:** 30/11/2026

## Descripcion
API REST en Flask con CRUD de estudiantes protegido con JWT y control de acceso por roles (admin y editor).

## Pasos de ejecucion
1. Clonar el repositorio y entrar a la carpeta del proyecto.
2. Crear y activar el entorno virtual:
   - `python -m venv venv`
   - `venv\Scripts\activate`
3. Instalar dependencias: `pip install -r requirements.txt`
4. Iniciar Apache y MySQL en XAMPP e importar `academico1.sql` en phpMyAdmin (base `academico1`).
5. Crear el archivo `.env` en la raíz con:

       JWT_SECRET=una_clave_secreta
       DB_HOST=localhost
       DB_USER=root
       DB_PASSWORD=
       DB_NAME=academico1

6. Registrar los usuarios de prueba (si no vienen en el .sql): `python crear_usuario.py`
7. Ejecutar la API: `python app.py` (http://127.0.0.1:5000)

## Usuarios de prueba
| Usuario | Contraseña | Rol |
|---|---|---|
| admin | admin123 | admin |
| editor | editor123 | editor |

## Endpoints
| Ruta | Método | Acceso |
|---|---|---|
| /api/login | POST | Público |
| /api/estudiantes | GET | Público |
| /api/estudiantes | POST | editor, admin |
| /api/estudiantes/<id> | PUT | editor, admin |
| /api/estudiantes/<id> | DELETE | admin |

## Capturas
Las pruebas realizadas en Thunder Client están en la carpeta `capturas/`.