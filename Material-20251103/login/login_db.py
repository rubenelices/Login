# login_db.py
import sqlite3

class LoginDB:
    def __init__(self, db_name="users.db"):
        self.db_name = db_name
        self.create_table()

    # --- Conexión auxiliar ---
    def connect(self):
        return sqlite3.connect(self.db_name)

    # --- Crear tabla si no existe ---
    def create_table(self):
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nickname TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                birthday TEXT DEFAULT 'N/A',
                blocked INTEGER DEFAULT 0
            )
        """)
        conn.commit()
        conn.close()

    # --- Registrar nuevo usuario ---
    def add_user(self, nickname, password, birthday="N/A"):
        conn = self.connect()
        cursor = conn.cursor()

        try:
            cursor.execute(
                "INSERT INTO users (nickname, password, birthday, blocked) VALUES (?, ?, ?, ?)",
                (nickname, password, birthday, 0)
            )
            conn.commit()
            result = True
        except sqlite3.IntegrityError:
            # El usuario ya existe (nickname duplicado)
            result = False

        conn.close()
        return result

    # --- Buscar usuario por nombre ---
    def find_user(self, nickname):
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE nickname = ?", (nickname,))
        user = cursor.fetchone()
        conn.close()
        return user

    # --- Validar usuario y contraseña ---
    def validate_user(self, nickname, password):
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM users WHERE nickname = ? AND password = ? AND blocked = 0",
            (nickname, password)
        )
        user = cursor.fetchone()
        conn.close()
        return user is not None

    # --- Verificar si un usuario está bloqueado ---
    def is_blocked(self, nickname):
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT blocked FROM users WHERE nickname = ?",
            (nickname,)
        )
        row = cursor.fetchone()
        conn.close()
        if row:
            return bool(row[0])
        return False

    # --- Listar todos los usuarios (opcional) ---
    def get_all_users(self):
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute("SELECT id, nickname, birthday, blocked FROM users")
        users = cursor.fetchall()
        conn.close()
        return users
