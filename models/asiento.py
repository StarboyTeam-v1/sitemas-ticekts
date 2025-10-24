from models.database import Database

class Asiento:
    def __init__(self, id=None, evento_id=None, tipo_asiento_id=None, fila="", numero=0, estado="DISPONIBLE", precio_final=0.0):
        self.id = id
        self.evento_id = evento_id
        self.tipo_asiento_id = tipo_asiento_id
        self.fila = fila
        self.numero = numero
        self.estado = estado
        self.precio_final = precio_final
    
    def actualizar_estado(self, nuevo_estado):
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('UPDATE asientos SET estado = %s WHERE id = %s', (nuevo_estado, self.id))
        conn.commit()
        cursor.close()
        self.estado = nuevo_estado
    
    @staticmethod
    def obtener_por_id(asiento_id):
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute('SELECT * FROM asientos WHERE id = %s', (asiento_id,))
        asiento = cursor.fetchone()
        cursor.close()
        
        return asiento
    
    @staticmethod
    def obtener_por_evento_y_ubicacion(evento_id, fila, numero):
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute('SELECT * FROM asientos WHERE evento_id = %s AND fila = %s AND numero = %s', 
                      (evento_id, fila, numero))
        asiento = cursor.fetchone()
        cursor.close()
        
        return asiento
    
    @staticmethod
    def obtener_tipos_asiento():
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute('SELECT * FROM tipos_asiento')
        tipos = cursor.fetchall()
        cursor.close()
        
        return tipos