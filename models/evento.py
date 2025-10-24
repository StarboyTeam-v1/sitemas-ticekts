from models.database import Database
from datetime import datetime

class Evento:
    def __init__(self, id=None, nombre="", descripcion="", fecha_evento=None, 
                 lugar="", capacidad_total=0, precio_base=0.0, estado="ACTIVO"):
        self.id = id
        self.nombre = nombre
        self.descripcion = descripcion
        self.fecha_evento = fecha_evento
        self.lugar = lugar
        self.capacidad_total = capacidad_total
        self.precio_base = precio_base
        self.estado = estado
    
    @staticmethod
    def crear_tablas():
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor()
        
        # Tabla de eventos
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS eventos (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nombre VARCHAR(200) NOT NULL,
                descripcion TEXT,
                fecha_evento DATETIME NOT NULL,
                lugar VARCHAR(200) NOT NULL,
                capacidad_total INT NOT NULL,
                precio_base DECIMAL(10,2) NOT NULL,
                estado ENUM('ACTIVO', 'CANCELADO', 'COMPLETADO') DEFAULT 'ACTIVO',
                fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Tabla de tipos de asiento
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tipos_asiento (
                id INT AUTO_INCREMENT PRIMARY KEY,
                tipo VARCHAR(50) UNIQUE NOT NULL,
                multiplicador_precio DECIMAL(5,2) DEFAULT 1.0,
                descripcion TEXT
            )
        ''')
        
        # Insertar tipos de asiento
        tipos_asiento = [
            ('General', 1.0, 'Asiento general'),
            ('VIP', 2.0, 'Asiento VIP con mejores vistas'),
            ('Platinum', 3.0, 'Asiento platinum con servicios exclusivos')
        ]
        
        cursor.execute("SELECT COUNT(*) FROM tipos_asiento")
        if cursor.fetchone()[0] == 0:
            cursor.executemany('''
                INSERT INTO tipos_asiento (tipo, multiplicador_precio, descripcion)
                VALUES (%s, %s, %s)
            ''', tipos_asiento)
        
        # Tabla de asientos
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS asientos (
                id INT AUTO_INCREMENT PRIMARY KEY,
                evento_id INT NOT NULL,
                tipo_asiento_id INT NOT NULL,
                fila VARCHAR(5) NOT NULL,
                numero INT NOT NULL,
                estado ENUM('DISPONIBLE', 'RESERVADO', 'VENDIDO') DEFAULT 'DISPONIBLE',
                precio_final DECIMAL(10,2) NOT NULL,
                FOREIGN KEY (evento_id) REFERENCES eventos(id),
                FOREIGN KEY (tipo_asiento_id) REFERENCES tipos_asiento(id),
                UNIQUE KEY unique_asiento_evento (evento_id, fila, numero)
            )
        ''')
        
        # Tabla de usuarios
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS usuarios (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nombre VARCHAR(100) NOT NULL,
                email VARCHAR(150) UNIQUE NOT NULL,
                telefono VARCHAR(15),
                fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Tabla de reservas
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS reservas (
                id INT AUTO_INCREMENT PRIMARY KEY,
                usuario_id INT NOT NULL,
                evento_id INT NOT NULL,
                asiento_id INT NOT NULL,
                estado ENUM('PENDIENTE', 'CONFIRMADA', 'CANCELADA', 'EXPIRADA') DEFAULT 'PENDIENTE',
                fecha_reserva TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                fecha_expiracion DATETIME,
                codigo_reserva VARCHAR(20) UNIQUE NOT NULL,
                FOREIGN KEY (usuario_id) REFERENCES usuarios(id),
                FOREIGN KEY (evento_id) REFERENCES eventos(id),
                FOREIGN KEY (asiento_id) REFERENCES asientos(id)
            )
        ''')
        
        # Tabla de tickets
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tickets (
                id INT AUTO_INCREMENT PRIMARY KEY,
                reserva_id INT NOT NULL,
                codigo_qr VARCHAR(100) UNIQUE,
                fecha_emision TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                usado ENUM('NO', 'SI') DEFAULT 'NO',
                fecha_uso DATETIME,
                FOREIGN KEY (reserva_id) REFERENCES reservas(id)
            )
        ''')
        
        # Tabla de usuarios del sistema
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS usuarios_sistema (
                id INT AUTO_INCREMENT PRIMARY KEY,
                usuario VARCHAR(50) UNIQUE NOT NULL,
                password VARCHAR(100) NOT NULL,
                rol ENUM('ADMIN', 'VENDEDOR', 'CONTROL') DEFAULT 'VENDEDOR'
            )
        ''')
        
        # Insertar usuario por defecto
        cursor.execute("SELECT COUNT(*) FROM usuarios_sistema WHERE usuario = 'admin'")
        if cursor.fetchone()[0] == 0:
            cursor.execute('''
                INSERT INTO usuarios_sistema (usuario, password, rol) 
                VALUES ('admin', 'admintickets', 'ADMIN')
            ''')
        
        # Insertar datos de ejemplo
        cursor.execute("SELECT COUNT(*) FROM eventos")
        if cursor.fetchone()[0] == 0:
            # Insertar eventos de ejemplo
            eventos_ejemplo = [
                ('Concierto de Rock', 'Concierto de bandas locales de rock', '2024-02-15 20:00:00', 'Auditorio Nacional', 1000, 50.00),
                ('Obra de Teatro: Hamlet', 'Clásica obra de Shakespeare', '2024-02-20 19:30:00', 'Teatro Municipal', 500, 30.00),
                ('Festival de Comedia', 'Show de comedia en vivo', '2024-02-25 21:00:00', 'Centro de Convenciones', 800, 25.00)
            ]
            
            for evento in eventos_ejemplo:
                cursor.execute('''
                    INSERT INTO eventos (nombre, descripcion, fecha_evento, lugar, capacidad_total, precio_base)
                    VALUES (%s, %s, %s, %s, %s, %s)
                ''', evento)
                
                evento_id = cursor.lastrowid
                
                # Crear asientos para el evento
                tipos_asiento_ids = [1, 2, 3]  # General, VIP, Platinum
                filas = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']
                
                for tipo_id in tipos_asiento_ids:
                    for fila in filas[:2] if tipo_id == 3 else filas[2:5] if tipo_id == 2 else filas[5:]:
                        for numero in range(1, 21):
                            # Calcular precio según tipo - CORRECCIÓN AQUÍ
                            cursor.execute('SELECT multiplicador_precio FROM tipos_asiento WHERE id = %s', (tipo_id,))
                            resultado = cursor.fetchone()
                            multiplicador = float(resultado[0])  # Convertir a float explícitamente
                            precio_base = float(evento[5])  # Convertir a float explícitamente
                            precio_final = precio_base * multiplicador
                            
                            cursor.execute('''
                                INSERT INTO asientos (evento_id, tipo_asiento_id, fila, numero, precio_final)
                                VALUES (%s, %s, %s, %s, %s)
                            ''', (evento_id, tipo_id, fila, numero, precio_final))
            
            # Insertar usuarios de ejemplo
            usuarios_ejemplo = [
                ('Juan Pérez', 'juan@email.com', '5555-1234'),
                ('María García', 'maria@email.com', '5555-5678'),
                ('Carlos López', 'carlos@email.com', '5555-9012')
            ]
            
            cursor.executemany('''
                INSERT INTO usuarios (nombre, email, telefono)
                VALUES (%s, %s, %s)
            ''', usuarios_ejemplo)
        
        conn.commit()
        cursor.close()
    
    def guardar(self):
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor()
        
        if self.id is None:
            cursor.execute('''
                INSERT INTO eventos (nombre, descripcion, fecha_evento, lugar, capacidad_total, precio_base, estado)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            ''', (self.nombre, self.descripcion, self.fecha_evento, self.lugar, self.capacidad_total, self.precio_base, self.estado))
            self.id = cursor.lastrowid
        else:
            cursor.execute('''
                UPDATE eventos 
                SET nombre=%s, descripcion=%s, fecha_evento=%s, lugar=%s, capacidad_total=%s, precio_base=%s, estado=%s
                WHERE id=%s
            ''', (self.nombre, self.descripcion, self.fecha_evento, self.lugar, self.capacidad_total, self.precio_base, self.estado, self.id))
        
        conn.commit()
        cursor.close()
        return self.id
    
    @staticmethod
    def obtener_todos():
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute('''
            SELECT e.*, 
                   COUNT(a.id) as asientos_totales,
                   SUM(CASE WHEN a.estado = 'DISPONIBLE' THEN 1 ELSE 0 END) as asientos_disponibles
            FROM eventos e
            LEFT JOIN asientos a ON e.id = a.evento_id
            GROUP BY e.id
            ORDER BY e.fecha_evento
        ''')
        eventos = cursor.fetchall()
        cursor.close()
        
        return eventos
    
    @staticmethod
    def buscar_por_id(id):
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute('SELECT * FROM eventos WHERE id=%s', (id,))
        evento = cursor.fetchone()
        cursor.close()
        
        return evento
    
    @staticmethod
    def buscar_por_nombre(nombre):
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute('SELECT * FROM eventos WHERE nombre LIKE %s', (f'%{nombre}%',))
        eventos = cursor.fetchall()
        cursor.close()
        
        return eventos
    
    @staticmethod
    def obtener_asientos_por_evento(evento_id):
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute('''
            SELECT a.*, ta.tipo, ta.multiplicador_precio
            FROM asientos a
            JOIN tipos_asiento ta ON a.tipo_asiento_id = ta.id
            WHERE a.evento_id = %s
            ORDER BY a.fila, a.numero
        ''', (evento_id,))
        asientos = cursor.fetchall()
        cursor.close()
        
        return asientos