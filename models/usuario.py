from models.database import Database

class Usuario:
    def __init__(self, id=None, nombre="", email="", telefono=""):
        self.id = id
        self.nombre = nombre
        self.email = email
        self.telefono = telefono
    
    def guardar(self):
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor()
        
        if self.id is None:
            cursor.execute('''
                INSERT INTO usuarios (nombre, email, telefono)
                VALUES (%s, %s, %s)
            ''', (self.nombre, self.email, self.telefono))
            self.id = cursor.lastrowid
        else:
            cursor.execute('''
                UPDATE usuarios 
                SET nombre=%s, email=%s, telefono=%s
                WHERE id=%s
            ''', (self.nombre, self.email, self.telefono, self.id))
        
        conn.commit()
        cursor.close()
        return self.id
    
    @staticmethod
    def obtener_por_email(email):
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute('SELECT * FROM usuarios WHERE email = %s', (email,))
        usuario = cursor.fetchone()
        cursor.close()
        
        return usuario
    
    @staticmethod
    def obtener_todos():
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute('SELECT * FROM usuarios ORDER BY nombre')
        usuarios = cursor.fetchall()
        cursor.close()
        
        return usuarios