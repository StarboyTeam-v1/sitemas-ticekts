from models.database import Database
from datetime import datetime, timedelta
import random
import string

class Reserva:
    def __init__(self, id=None, usuario_id=None, evento_id=None, asiento_id=None, 
                 estado="PENDIENTE", codigo_reserva="", fecha_expiracion=None):
        self.id = id
        self.usuario_id = usuario_id
        self.evento_id = evento_id
        self.asiento_id = asiento_id
        self.estado = estado
        self.codigo_reserva = codigo_reserva
        self.fecha_expiracion = fecha_expiracion
    
    @staticmethod
    def generar_codigo_reserva():
        return ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
    
    def guardar(self):
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor()
        
        if self.id is None:
            if not self.codigo_reserva:
                self.codigo_reserva = self.generar_codigo_reserva()
            
            if not self.fecha_expiracion:
                self.fecha_expiracion = datetime.now() + timedelta(minutes=30)  # 30 minutos para pagar
            
            cursor.execute('''
                INSERT INTO reservas (usuario_id, evento_id, asiento_id, estado, codigo_reserva, fecha_expiracion)
                VALUES (%s, %s, %s, %s, %s, %s)
            ''', (self.usuario_id, self.evento_id, self.asiento_id, self.estado, self.codigo_reserva, self.fecha_expiracion))
            self.id = cursor.lastrowid
        else:
            cursor.execute('''
                UPDATE reservas 
                SET usuario_id=%s, evento_id=%s, asiento_id=%s, estado=%s, codigo_reserva=%s, fecha_expiracion=%s
                WHERE id=%s
            ''', (self.usuario_id, self.evento_id, self.asiento_id, self.estado, self.codigo_reserva, self.fecha_expiracion, self.id))
        
        conn.commit()
        cursor.close()
        return self.id
    
    @staticmethod
    def obtener_por_codigo(codigo_reserva):
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute('''
            SELECT r.*, u.nombre as usuario_nombre, u.email, 
                   e.nombre as evento_nombre, e.fecha_evento, e.lugar,
                   a.fila, a.numero, a.precio_final, ta.tipo as tipo_asiento
            FROM reservas r
            JOIN usuarios u ON r.usuario_id = u.id
            JOIN eventos e ON r.evento_id = e.id
            JOIN asientos a ON r.asiento_id = a.id
            JOIN tipos_asiento ta ON a.tipo_asiento_id = ta.id
            WHERE r.codigo_reserva = %s
        ''', (codigo_reserva,))
        reserva = cursor.fetchone()
        cursor.close()
        
        return reserva
    
    @staticmethod
    def obtener_por_usuario(usuario_id):
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute('''
            SELECT r.*, e.nombre as evento_nombre, e.fecha_evento, e.lugar,
                   a.fila, a.numero, a.precio_final, ta.tipo as tipo_asiento
            FROM reservas r
            JOIN eventos e ON r.evento_id = e.id
            JOIN asientos a ON r.asiento_id = a.id
            JOIN tipos_asiento ta ON a.tipo_asiento_id = ta.id
            WHERE r.usuario_id = %s
            ORDER BY r.fecha_reserva DESC
        ''', (usuario_id,))
        reservas = cursor.fetchall()
        cursor.close()
        
        return reservas