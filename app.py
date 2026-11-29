import os, re
from datetime import timedelta
from flask import Flask, jsonify, request
from dotenv import load_dotenv
from flask_jwt_extended import JWTManager, create_access_token
from werkzeug.security import check_password_hash
import db
from auth import rol_requerido

load_dotenv()
app = Flask(__name__)
app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET")
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(minutes=30)
jwt = JWTManager(app)


# ---------- Mensajes de error del token (siempre en JSON) ----------
@jwt.unauthorized_loader
def sin_token(motivo):
    return jsonify({"error": "Token requerido"}), 401

@jwt.invalid_token_loader
def token_invalido(motivo):
    return jsonify({"error": "Token inválido"}), 401

@jwt.expired_token_loader
def token_expirado(header, payload):
    return jsonify({"error": "El token ha expirado"}), 401


# ---------- Validaciones ----------
CORREO_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

def validar(datos):
    campos = ["nombre", "apellido", "correo", "carrera_id"]
    if not datos or any(not datos.get(c) for c in campos):
        return "Todos los campos son obligatorios"
    if not CORREO_RE.match(datos["correo"]):
        return "Correo no válido"
    return None


# ---------- Rutas de estudiantes ----------
@app.route("/api/estudiantes", methods=["GET"])
def listar_estudiantes():
    return jsonify(db.listar_estudiantes()), 200


@app.route("/api/estudiantes", methods=["POST"])
@rol_requerido("editor", "admin")
def crear_estudiante():
    datos = request.get_json(silent=True)
    error = validar(datos)
    if error:
        return jsonify({"error": error}), 400
    if db.correo_existe(datos["correo"]):
        return jsonify({"error": "El correo ya está registrado"}), 409
    if not db.carrera_existe(datos["carrera_id"]):
        return jsonify({"error": "La carrera no existe"}), 400
    nuevo_id = db.crear_estudiante(datos["nombre"], datos["apellido"],
                                   datos["correo"], datos["carrera_id"])
    return jsonify({"mensaje": "Estudiante creado", "id": nuevo_id}), 201


@app.route("/api/estudiantes/<int:id>", methods=["PUT"])
@rol_requerido("editor", "admin")
def editar_estudiante(id):
    if not db.obtener_estudiante(id):
        return jsonify({"error": "Estudiante no encontrado"}), 404
    datos = request.get_json(silent=True)
    error = validar(datos)
    if error:
        return jsonify({"error": error}), 400
    if db.correo_existe(datos["correo"], excluir_id=id):
        return jsonify({"error": "El correo ya está registrado"}), 409
    if not db.carrera_existe(datos["carrera_id"]):
        return jsonify({"error": "La carrera no existe"}), 400
    db.editar_estudiante(id, datos["nombre"], datos["apellido"],
                         datos["correo"], datos["carrera_id"])
    return jsonify({"mensaje": "Estudiante actualizado"}), 200


@app.route("/api/estudiantes/<int:id>", methods=["DELETE"])
@rol_requerido("admin")
def eliminar_estudiante(id):
    if not db.obtener_estudiante(id):
        return jsonify({"error": "Estudiante no encontrado"}), 404
    db.eliminar_estudiante(id)
    return jsonify({"mensaje": "Estudiante eliminado"}), 200


# ---------- Login ----------
@app.route("/api/login", methods=["POST"])
def login():
    datos = request.get_json(silent=True)
    if not datos or not datos.get("username") or not datos.get("password"):
        return jsonify({"error": "username y password son obligatorios"}), 400

    usuario = db.obtener_usuario(datos["username"])
    if not usuario or not check_password_hash(usuario["password_hash"], datos["password"]):
        return jsonify({"error": "Credenciales incorrectas"}), 401

    token = create_access_token(
        identity=usuario["username"],
        additional_claims={"rol": usuario["rol"]},
    )
    return jsonify({"access_token": token}), 200


if __name__ == "__main__":
    app.run(debug=True)