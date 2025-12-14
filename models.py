from db_connection import get_connection
from encrypt_utils import encrypt_password, decrypt_password, hash_password, verify_password

def registrar_usuario(username, password):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM usuarios WHERE username=%s", (username,))
    if cursor.fetchone():
        conn.close()
        return False, "Usuario existente"
    hash_pwd = hash_password(password)
    cursor.execute("INSERT INTO usuarios (username, password_hash) VALUES (%s, %s)", (username, hash_pwd))
    conn.commit()
    conn.close()
    return True, "Usuario registrado"

def verificar_usuario(username, password):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, password_hash FROM usuarios WHERE username=%s", (username,))
    user = cursor.fetchone()
    conn.close()
    if user and verify_password(password, user[1]):
        return True, user[0]  # Devuelve True y el id de usuario
    return False, None

def agregar_contraseña(usuario_id, servicio, usuario_servicio, contraseña):
    conn = get_connection()
    cursor = conn.cursor()
    pass_cifrada = encrypt_password(contraseña)
    cursor.execute("""INSERT INTO contraseñas (usuario_id, nombre_servicio, usuario_servicio, contraseña_cifrada)
                      VALUES (%s, %s, %s, %s)""", (usuario_id, servicio, usuario_servicio, pass_cifrada))
    conn.commit()
    conn.close()

def obtener_contraseñas(usuario_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""SELECT id, nombre_servicio, usuario_servicio, contraseña_cifrada 
                      FROM contraseñas WHERE usuario_id=%s""", (usuario_id,))
    datos = cursor.fetchall()
    conn.close()
    return [(i, serv, user, decrypt_password(pwd)) for i, serv, user, pwd in datos]

def eliminar_contraseña(id_contraseña):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM contraseñas WHERE id=%s", (id_contraseña,))
    conn.commit()
    conn.close()
