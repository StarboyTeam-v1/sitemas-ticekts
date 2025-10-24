import tkinter as tk
from models.evento import Evento
from views.login_view import LoginView
from views.main_view import MainView

class SistemaTickets:
    def __init__(self):
        # Inicializar base de datos
        Evento.crear_tablas()
        
        # Crear ventana principal
        self.root = tk.Tk()
        self.mostrar_login()
    
    def mostrar_login(self):
        # Ocultar ventana principal temporalmente
        self.root.withdraw()
        
        # Crear ventana de login
        login_window = tk.Toplevel(self.root)
        LoginView(login_window, self.on_login_success)
        
        # Cuando se cierra la ventana de login
        login_window.protocol("WM_DELETE_WINDOW", self.root.quit)
    
    def on_login_success(self):
        # Cerrar ventana de login y mostrar principal
        self.root.deiconify()
        MainView(self.root)
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = SistemaTickets()
    app.run()