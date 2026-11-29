import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

def get_conexion():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
    )

def listar_estudiantes():
    con = get_conexion()
    cur = con.cursor(dictionary=True)
    cur.execute("SELECT * FROM estudiantes")
    datos = cur.fetchall()
    cur.close(); con.close()
    return datos

def obtener_estudiante(id):
    con = get_conexion()
    cur = con.cursor(dictionary=True)
    cur.execute("SELECT * FROM estudiantes WHERE id = %s", (id,))
    dato = cur.fetchone()
    cur.close(); con.close()
    return dato

def correo_existe(correo, excluir_id=None):
    con = get_conexion()
    cur = con.cursor()
    if excluir_id:
        cur.execute("SELECT id FROM estudiantes WHERE correo=%s AND id<>%s", (correo, excluir_id))
    else:
        cur.execute("SELECT id FROM estudiantes WHERE correo=%s", (correo,))
    existe = cur.fetchone() is not None
    cur.close(); con.close()
    return existe

def carrera_existe(carrera_id):
    con = get_conexion()
    cur = con.cursor()
    cur.execute("SELECT id FROM carreras WHERE id = %s", (carrera_id,))
    existe = cur.fetchone() is not None
    cur.close(); con.close()
    return existe

def crear_estudiante(nombre, apellido, correo, carrera_id):
    con = get_conexion()
    cur = con.cursor()
    cur.execute(
        "INSERT INTO estudiantes (nombre, apellido, correo, carrera_id) VALUES (%s,%s,%s,%s)",
        (nombre, apellido, correo, carrera_id),
    )
    con.commit()
    nuevo_id = cur.lastrowid
    cur.close(); con.close()
    return nuevo_id

def editar_estudiante(id, nombre, apellido, correo, carrera_id):
    con = get_conexion()
    cur = con.cursor()
    cur.execute(
        "UPDATE estudiantes SET nombre=%s, apellido=%s, correo=%s, carrera_id=%s WHERE id=%s",
        (nombre, apellido, correo, carrera_id, id),
    )
    con.commit()
    cur.close(); con.close()

def eliminar_estudiante(id):
    con = get_conexion()
    cur = con.cursor()
    cur.execute("DELETE FROM estudiantes WHERE id = %s", (id,))
    con.commit()
    cur.close(); con.close()

def obtener_usuario(username):
    con = get_conexion()
    cur = con.cursor(dictionary=True)
    cur.execute("SELECT * FROM usuarios WHERE username = %s", (username,))
    usuario = cur.fetchone()
    cur.close(); con.close()
    return usuario

def crear_usuario(username, password_hash, rol):
    con = get_conexion()
    cur = con.cursor()
    cur.execute(
        "INSERT INTO usuarios (username, password_hash, rol) VALUES (%s, %s, %s)",
        (username, password_hash, rol),
    )
    con.commit()
    cur.close(); con.close()