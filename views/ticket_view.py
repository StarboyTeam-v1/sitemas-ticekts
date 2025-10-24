import tkinter as tk
from tkinter import ttk, messagebox
from controllers.ticket_controller import TicketController
from PIL import Image, ImageTk
import os

class TicketView:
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
        self.root.title("Control de Acceso - Validación de Tickets")
        self.root.geometry("800x600")
        self.root.configure(bg='#ecf0f1')
        
        self.center_window(800, 600)
        
        main_frame = tk.Frame(self.root, bg='#ecf0f1', padx=20, pady=20)
        main_frame.pack(fill='both', expand=True)
        
        title_label = tk.Label(
            main_frame,
            text="CONTROL DE ACCESO - VALIDACIÓN DE TICKETS",
            font=('Arial', 16, 'bold'),
            fg='#2c3e50',
            bg='#ecf0f1'
        )
        title_label.pack(pady=(0, 20))
        
        # Frame de validación
        validacion_frame = tk.Frame(main_frame, bg='#ecf0f1')
        validacion_frame.pack(fill='x', pady=(0, 20))
        
        tk.Label(validacion_frame, text="Código QR del Ticket:", bg='#ecf0f1', font=('Arial', 11)).pack(anchor='w')
        
        self.codigo_qr_entry = tk.Entry(validacion_frame, font=('Arial', 11), width=40)
        self.codigo_qr_entry.pack(fill='x', pady=(5, 0))
        
        button_frame = tk.Frame(validacion_frame, bg='#ecf0f1')
        button_frame.pack(fill='x', pady=(10, 0))
        
        validar_btn = tk.Button(
            button_frame,
            text="Validar Ticket",
            font=('Arial', 11, 'bold'),
            bg='#3498db',
            fg='white',
            width=15,
            command=self.validar_ticket
        )
        validar_btn.pack(side='left', padx=(0, 10))
        
        marcar_usado_btn = tk.Button(
            button_frame,
            text="Marcar como Usado",
            font=('Arial', 11, 'bold'),
            bg='#f39c12',
            fg='white',
            width=15,
            command=self.marcar_ticket_usado
        )
        marcar_usado_btn.pack(side='left')
        
        # Frame de información del ticket
        self.info_frame = tk.Frame(main_frame, bg='#ecf0f1')
        self.info_frame.pack(fill='both', expand=True)
        
        # Inicialmente vacío
        self.mostrar_mensaje_inicial()
    
    def mostrar_mensaje_inicial(self):
        for widget in self.info_frame.winfo_children():
            widget.destroy()
        
        mensaje_label = tk.Label(
            self.info_frame,
            text="Ingrese un código QR para validar el ticket",
            font=('Arial', 12),
            fg='#7f8c8d',
            bg='#ecf0f1'
        )
        mensaje_label.pack(expand=True)
    
    def validar_ticket(self):
        codigo_qr = self.codigo_qr_entry.get().strip()
        
        if not codigo_qr:
            messagebox.showerror("Error", "Ingrese un código QR")
            return
        
        ticket = TicketController.validar_ticket(codigo_qr)
        
        if ticket:
            self.mostrar_info_ticket(ticket)
        else:
            messagebox.showerror("Error", "Ticket no válido o no encontrado")
            self.mostrar_mensaje_inicial()
    
    def marcar_ticket_usado(self):
        codigo_qr = self.codigo_qr_entry.get().strip()
        
        if not codigo_qr:
            messagebox.showerror("Error", "Ingrese un código QR")
            return
        
        ticket = TicketController.validar_ticket(codigo_qr)
        
        if ticket:
            if ticket['usado'] == 'SI':
                messagebox.showwarning("Advertencia", "Este ticket ya fue usado anteriormente")
            else:
                TicketController.marcar_ticket_usado(ticket['id'])
                messagebox.showinfo("Éxito", "Ticket marcado como usado")
                self.validar_ticket()  # Refrescar información
        else:
            messagebox.showerror("Error", "Ticket no válido o no encontrado")
    
    def mostrar_info_ticket(self, ticket):
        for widget in self.info_frame.winfo_children():
            widget.destroy()
        
        # Crear frame principal con scroll
        container = tk.Frame(self.info_frame, bg='#ecf0f1')
        container.pack(fill='both', expand=True)
        
        # Información del ticket
        info_text = f"""
INFORMACIÓN DEL TICKET:
──────────────────────
Código de Reserva: {ticket['codigo_reserva']}
Evento: {ticket['evento_nombre']}
Fecha del Evento: {ticket['fecha_evento'].strftime('%d/%m/%Y %H:%M') if ticket['fecha_evento'] else 'N/A'}
Cliente: {ticket['usuario_nombre']}
Asiento: Fila {ticket['fila']} - Número {ticket['numero']}
Estado: {'USADO' if ticket['usado'] == 'SI' else 'VÁLIDO'}
Fecha de Uso: {ticket['fecha_uso'].strftime('%d/%m/%Y %H:%M') if ticket['fecha_uso'] else 'No usado'}
        """
        
        info_label = tk.Label(
            container,
            text=info_text.strip(),
            font=('Arial', 11),
            justify='left',
            bg='#ecf0f1',
            fg='#2c3e50'
        )
        info_label.pack(anchor='w', pady=(0, 20))
        
        # Mostrar código QR si existe el archivo
        if ticket['codigo_qr'] and os.path.exists(ticket['codigo_qr']):
            try:
                # Cargar y mostrar imagen QR
                image = Image.open(ticket['codigo_qr'])
                image = image.resize((200, 200), Image.Resampling.LANCZOS)
                photo = ImageTk.PhotoImage(image)
                
                qr_label = tk.Label(container, image=photo, bg='#ecf0f1')
                qr_label.image = photo  # Guardar referencia
                qr_label.pack(pady=10)
                
            except Exception as e:
                tk.Label(container, text="Error al cargar código QR", fg='red', bg='#ecf0f1').pack()
        
        # Indicador visual del estado
        estado_color = 'red' if ticket['usado'] == 'SI' else 'green'
        estado_text = 'TICKET USADO' if ticket['usado'] == 'SI' else 'TICKET VÁLIDO'
        
        estado_label = tk.Label(
            container,
            text=estado_text,
            font=('Arial', 14, 'bold'),
            fg='white',
            bg=estado_color,
            width=20,
            height=2
        )
        estado_label.pack(pady=10)