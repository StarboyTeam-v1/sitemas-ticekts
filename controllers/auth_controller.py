from models.database import Database
import mysql.connector

class AuthController:
    @staticmethod
    def login(usuario, password):
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor(dictionary=True)
        
        try:
            cursor.execute('SELECT * FROM usuarios_sistema WHERE usuario=%s AND password=%s', 
                          (usuario, password))
            usuario = cursor.fetchone()
            cursor.close()
            return usuario is not None
        except mysql.connector.Error as e:
            print(f"Error en login: {e}")
            return False