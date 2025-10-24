import tkinter as tk
from tkinter import ttk, messagebox
from views.evento_view import EventoView
from views.reserva_view import ReservaView
from views.ticket_view import TicketView

class MainView:
    def __init__(self, root):
        self.root = root
        self.setup_ui()
    
    def center_window(self, width, height):
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def setup_ui(self):
        self.root.title("Sistema de Venta de Tickets")
        self.root.geometry("1000x700")
        self.root.configure(bg='#ecf0f1')
        
        self.center_window(1000, 700)
        
        header_frame = tk.Frame(self.root, bg='#2c3e50', height=80)
        header_frame.pack(fill='x', side='top')
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(
            header_frame,
            text="SISTEMA DE VENTA DE TICKETS",
            font=('Arial', 18, 'bold'),
            fg='white',
            bg='#2c3e50'
        )
        title_label.pack(pady=20)
        
        main_container = tk.Frame(self.root, bg='#ecf0f1')
        main_container.pack(fill='both', expand=True, padx=20, pady=20)
        
        welcome_label = tk.Label(
            main_container,
            text="Bienvenido al Sistema de Gestión de Tickets",
            font=('Arial', 14),
            fg='#2c3e50',
            bg='#ecf0f1'
        )
        welcome_label.pack(pady=(0, 30))
        
        buttons_frame = tk.Frame(main_container, bg='#ecf0f1')
        buttons_frame.pack(pady=20)
        
        # Botones principales
        eventos_btn = tk.Button(
            buttons_frame,
            text="Gestión de Eventos",
            font=('Arial', 12, 'bold'),
            bg='#3498db',
            fg='white',
            width=20,
            height=2,
            command=self.abrir_gestion_eventos
        )
        eventos_btn.pack(pady=10)
        
        reservas_btn = tk.Button(
            buttons_frame,
            text="Venta y Reservas",
            font=('Arial', 12, 'bold'),
            bg='#27ae60',
            fg='white',
            width=20,
            height=2,
            command=self.abrir_venta_reservas
        )
        reservas_btn.pack(pady=10)
        
        control_btn = tk.Button(
            buttons_frame,
            text="Control de Acceso",
            font=('Arial', 12, 'bold'),
            bg='#f39c12',
            fg='white',
            width=20,
            height=2,
            command=self.abrir_control_acceso
        )
        control_btn.pack(pady=10)
        
        reportes_btn = tk.Button(
            buttons_frame,
            text="Reportes y Consultas",
            font=('Arial', 12, 'bold'),
            bg='#9b59b6',
            fg='white',
            width=20,
            height=2,
            command=self.mostrar_reportes
        )
        reportes_btn.pack(pady=10)
        
        exit_btn = tk.Button(
            buttons_frame,
            text="Salir",
            font=('Arial', 12, 'bold'),
            bg='#e74c3c',
            fg='white',
            width=20,
            height=2,
            command=self.salir
        )
        exit_btn.pack(pady=10)
    
    def abrir_gestion_eventos(self):
        evento_window = tk.Toplevel(self.root)
        EventoView(evento_window)
    
    def abrir_venta_reservas(self):
        reserva_window = tk.Toplevel(self.root)
        ReservaView(reserva_window)
    
    def abrir_control_acceso(self):
        ticket_window = tk.Toplevel(self.root)
        TicketView(ticket_window)
    
    def mostrar_reportes(self):
        report_window = tk.Toplevel(self.root)
        report_window.title("Reportes del Sistema de Tickets")
        report_window.geometry("800x600")
        report_window.configure(bg='#ecf0f1')
        
        screen_width = report_window.winfo_screenwidth()
        screen_height = report_window.winfo_screenheight()
        x = (screen_width - 800) // 2
        y = (screen_height - 600) // 2
        report_window.geometry(f'800x600+{x}+{y}')
        
        from controllers.evento_controller import EventoController
        from controllers.reserva_controller import ReservaController
        
        main_frame = tk.Frame(report_window, bg='#ecf0f1', padx=20, pady=20)
        main_frame.pack(fill='both', expand=True)
        
        title_label = tk.Label(
            main_frame,
            text="REPORTES DEL SISTEMA DE TICKETS",
            font=('Arial', 16, 'bold'),
            fg='#2c3e50',
            bg='#ecf0f1'
        )
        title_label.pack(pady=(0, 20))
        
        # Estadísticas
        eventos = EventoController.obtener_eventos()
        
        stats_frame = tk.Frame(main_frame, bg='#ecf0f1')
        stats_frame.pack(fill='x', pady=(0, 20))
        
        tk.Label(stats_frame, text=f"Total de Eventos: {len(eventos)}", 
                font=('Arial', 12), bg='#ecf0f1').pack(anchor='w')
        
        if eventos:
            eventos_activos = sum(1 for e in eventos if e['estado'] == 'ACTIVO')
            total_capacidad = sum(e['capacidad_total'] for e in eventos)
            total_disponibles = sum(e['asientos_disponibles'] for e in eventos)
            total_vendidos = total_capacidad - total_disponibles
            
            tk.Label(stats_frame, text=f"Eventos Activos: {eventos_activos}", 
                    font=('Arial', 12), bg='#ecf0f1').pack(anchor='w')
            tk.Label(stats_frame, text=f"Capacidad Total: {total_capacidad} asientos", 
                    font=('Arial', 12), bg='#ecf0f1').pack(anchor='w')
            tk.Label(stats_frame, text=f"Asientos Vendidos/Reservados: {total_vendidos}", 
                    font=('Arial', 12), bg='#ecf0f1').pack(anchor='w')
            tk.Label(stats_frame, text=f"Asientos Disponibles: {total_disponibles}", 
                    font=('Arial', 12), bg='#ecf0f1').pack(anchor='w')
            
            if total_capacidad > 0:
                porcentaje_ocupacion = (total_vendidos / total_capacidad) * 100
                tk.Label(stats_frame, text=f"Porcentaje de Ocupación: {porcentaje_ocupacion:.1f}%", 
                        font=('Arial', 12), bg='#ecf0f1').pack(anchor='w')
    
    def salir(self):
        if messagebox.askyesno("Salir", "¿Está seguro que desea salir?"):
            self.root.quit()