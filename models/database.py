import mysql.connector
from config.database_config import DB_CONFIG

class Database:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Database, cls).__new__(cls)
            cls._instance.connection = None
            cls._instance.connect()
        return cls._instance
    
    def connect(self):
        try:
            self.connection = mysql.connector.connect(**DB_CONFIG)
            print("Conexión a la base de datos establecida")
        except mysql.connector.Error as e:
            print(f"Error conectando a la base de datos: {e}")
    
    def get_connection(self):
        if self.connection is None or not self.connection.is_connected():
            self.connect()
        return self.connection
    
    def close_connection(self):
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("Conexión cerrada")