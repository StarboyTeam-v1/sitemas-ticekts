from models.asiento import Asiento
from models.evento import Evento

class AsientoController:
    @staticmethod
    def obtener_mapa_asientos(evento_id):
        asientos = Evento.obtener_asientos_por_evento(evento_id)
        
        # Organizar asientos por fila
        mapa = {}
        for asiento in asientos:
            fila = asiento['fila']
            if fila not in mapa:
                mapa[fila] = []
            mapa[fila].append(asiento)
        
        # Ordenar filas y números
        for fila in mapa:
            mapa[fila] = sorted(mapa[fila], key=lambda x: x['numero'])
        
        return dict(sorted(mapa.items()))
    
    @staticmethod
    def verificar_disponibilidad(evento_id, fila, numero):
        asiento = Asiento.obtener_por_evento_y_ubicacion(evento_id, fila, numero)
        return asiento and asiento['estado'] == 'DISPONIBLE'
    
    @staticmethod
    def obtener_tipos_asiento():
        return Asiento.obtener_tipos_asiento()