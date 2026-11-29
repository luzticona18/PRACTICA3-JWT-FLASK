from werkzeug.security import generate_password_hash
import db

usuarios = [
    ("admin", "admin123", "admin"),
    ("editor", "editor123", "editor"),
]

for username, password, rol in usuarios:
    if db.obtener_usuario(username):
        print(f"El usuario '{username}' ya existe")
        continue
    db.crear_usuario(username, generate_password_hash(password), rol)
    print(f"Usuario '{username}' creado con rol {rol}")