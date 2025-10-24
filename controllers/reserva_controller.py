from models.reserva import Reserva
from models.asiento import Asiento
from models.ticket import Ticket
from models.database import Database  # Añadir esta importación
from datetime import datetime

class ReservaController:
    @staticmethod
    def crear_reserva(usuario_id, evento_id, asiento_id):
        # Verificar que el asiento esté disponible
        # CORRECCIÓN: Obtener el asiento por ID en lugar de por ubicación
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute('SELECT * FROM asientos WHERE id = %s', (asiento_id,))
        asiento_data = cursor.fetchone()
        cursor.close()
        
        if not asiento_data or asiento_data['estado'] != 'DISPONIBLE':
            return False, "El asiento no está disponible"
        
        # Crear reserva
        reserva = Reserva(
            usuario_id=usuario_id,
            evento_id=evento_id,
            asiento_id=asiento_id
        )
        reserva_id = reserva.guardar()
        
        # Marcar asiento como reservado
        asiento_obj = Asiento(id=asiento_id)
        asiento_obj.actualizar_estado('RESERVADO')
        
        return True, f"Reserva creada exitosamente. Código: {reserva.codigo_reserva}"
    
    @staticmethod
    def confirmar_reserva(codigo_reserva):
        reserva = Reserva.obtener_por_codigo(codigo_reserva)
        
        if not reserva:
            return False, "Reserva no encontrada"
        
        if reserva['estado'] != 'PENDIENTE':
            return False, f"La reserva ya está {reserva['estado'].lower()}"
        
        # Actualizar estado de la reserva
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('UPDATE reservas SET estado = "CONFIRMADA" WHERE codigo_reserva = %s', (codigo_reserva,))
        
        # Marcar asiento como vendido
        cursor.execute('UPDATE asientos SET estado = "VENDIDO" WHERE id = %s', (reserva['asiento_id'],))
        
        # Crear ticket
        ticket = Ticket(reserva_id=reserva['id'])
        ticket.guardar()
        
        conn.commit()
        cursor.close()
        
        return True, "Reserva confirmada y ticket generado exitosamente"
    
    @staticmethod
    def obtener_reserva_por_codigo(codigo_reserva):
        return Reserva.obtener_por_codigo(codigo_reserva)
    
    @staticmethod
    def obtener_reservas_por_usuario(usuario_id):
        return Reserva.obtener_por_usuario(usuario_id)