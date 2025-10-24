from models.database import Database
import qrcode
import os
from datetime import datetime

class Ticket:
    def __init__(self, id=None, reserva_id=None, codigo_qr="", usado="NO", fecha_uso=None):
        self.id = id
        self.reserva_id = reserva_id
        self.codigo_qr = codigo_qr
        self.usado = usado
        self.fecha_uso = fecha_uso
    
    def generar_qr(self, data):
        """Genera un código QR y retorna la ruta del archivo"""
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(data)
        qr.make(fit=True)
        
        img = qr.make_image(fill_color="black", back_color="white")
        
        # Crear directorio si no existe
        if not os.path.exists('qrcodes'):
            os.makedirs('qrcodes')
        
        qr_filename = f"qrcodes/ticket_{self.reserva_id}.png"
        img.save(qr_filename)
        
        return qr_filename
    
    def guardar(self):
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor()
        
        if self.id is None:
            # Generar código QR
            cursor.execute('''
                SELECT r.codigo_reserva, e.nombre, e.fecha_evento, e.lugar,
                       u.nombre as usuario_nombre, a.fila, a.numero, a.precio_final
                FROM reservas r
                JOIN eventos e ON r.evento_id = e.id
                JOIN usuarios u ON r.usuario_id = u.id
                JOIN asientos a ON r.asiento_id = a.id
                WHERE r.id = %s
            ''', (self.reserva_id,))
            reserva_data = cursor.fetchone()
            
            if reserva_data:
                qr_data = f"RESERVA: {reserva_data[0]}\nEVENTO: {reserva_data[1]}\nFECHA: {reserva_data[2]}\nLUGAR: {reserva_data[3]}\nUSUARIO: {reserva_data[4]}\nASIENTO: {reserva_data[5]}{reserva_data[6]}\nPRECIO: ${reserva_data[7]}"
                qr_path = self.generar_qr(qr_data)
                self.codigo_qr = qr_path
            
            cursor.execute('''
                INSERT INTO tickets (reserva_id, codigo_qr, usado, fecha_uso)
                VALUES (%s, %s, %s, %s)
            ''', (self.reserva_id, self.codigo_qr, self.usado, self.fecha_uso))
            self.id = cursor.lastrowid
        else:
            cursor.execute('''
                UPDATE tickets 
                SET reserva_id=%s, codigo_qr=%s, usado=%s, fecha_uso=%s
                WHERE id=%s
            ''', (self.reserva_id, self.codigo_qr, self.usado, self.fecha_uso, self.id))
        
        conn.commit()
        cursor.close()
        return self.id
    
    @staticmethod
    def marcar_como_usado(ticket_id):
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('UPDATE tickets SET usado = "SI", fecha_uso = %s WHERE id = %s', 
                      (datetime.now(), ticket_id))
        conn.commit()
        cursor.close()
    
    @staticmethod
    def obtener_por_reserva(reserva_id):
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute('''
            SELECT t.*, r.codigo_reserva, e.nombre as evento_nombre
            FROM tickets t
            JOIN reservas r ON t.reserva_id = r.id
            JOIN eventos e ON r.evento_id = e.id
            WHERE t.reserva_id = %s
        ''', (reserva_id,))
        ticket = cursor.fetchone()
        cursor.close()
        
        return ticket
    
    @staticmethod
    def validar_ticket(codigo_qr):
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute('''
            SELECT t.*, r.codigo_reserva, e.nombre as evento_nombre, e.fecha_evento,
                   u.nombre as usuario_nombre, a.fila, a.numero
            FROM tickets t
            JOIN reservas r ON t.reserva_id = r.id
            JOIN eventos e ON r.evento_id = e.id
            JOIN usuarios u ON r.usuario_id = u.id
            JOIN asientos a ON r.asiento_id = a.id
            WHERE t.codigo_qr = %s
        ''', (codigo_qr,))
        ticket = cursor.fetchone()
        cursor.close()
        
        return ticket