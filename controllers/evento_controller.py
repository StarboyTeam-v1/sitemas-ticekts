from models.evento import Evento

class EventoController:
    @staticmethod
    def crear_evento(nombre, descripcion, fecha_evento, lugar, capacidad_total, precio_base):
        evento = Evento(
            nombre=nombre,
            descripcion=descripcion,
            fecha_evento=fecha_evento,
            lugar=lugar,
            capacidad_total=capacidad_total,
            precio_base=precio_base
        )
        return evento.guardar()
    
    @staticmethod
    def obtener_eventos():
        return Evento.obtener_todos()
    
    @staticmethod
    def obtener_evento_por_id(id):
        return Evento.buscar_por_id(id)
    
    @staticmethod
    def actualizar_evento(id, nombre, descripcion, fecha_evento, lugar, capacidad_total, precio_base, estado):
        evento = Evento(
            id=id,
            nombre=nombre,
            descripcion=descripcion,
            fecha_evento=fecha_evento,
            lugar=lugar,
            capacidad_total=capacidad_total,
            precio_base=precio_base,
            estado=estado
        )
        return evento.guardar()
    
    @staticmethod
    def buscar_eventos_por_nombre(nombre):
        return Evento.buscar_por_nombre(nombre)
    
    @staticmethod
    def obtener_asientos_por_evento(evento_id):
        return Evento.obtener_asientos_por_evento(evento_id)