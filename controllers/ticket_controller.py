from models.ticket import Ticket
from models.reserva import Reserva

class TicketController:
    @staticmethod
    def generar_ticket(reserva_id):
        ticket = Ticket(reserva_id=reserva_id)
        return ticket.guardar()
    
    @staticmethod
    def validar_ticket(codigo_qr):
        return Ticket.validar_ticket(codigo_qr)
    
    @staticmethod
    def marcar_ticket_usado(ticket_id):
        Ticket.marcar_como_usado(ticket_id)
        return True, "Ticket marcado como usado"
    
    @staticmethod
    def obtener_ticket_por_reserva(reserva_id):
        return Ticket.obtener_por_reserva(reserva_id)