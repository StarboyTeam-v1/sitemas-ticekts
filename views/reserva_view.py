import tkinter as tk
from tkinter import ttk, messagebox
from controllers.reserva_controller import ReservaController
from controllers.evento_controller import EventoController
from controllers.asiento_controller import AsientoController
from models.usuario import Usuario

class ReservaView:
    def __init__(self, root):
        self.root = root
        self.evento_seleccionado = None
        self.asiento_seleccionado = None
        self.setup_ui()
        self.cargar_eventos()
    
    def center_window(self, width, height):
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def setup_ui(self):
        self.root.title("Venta y Reservas de Tickets")
        self.root.geometry("1100x700")
        self.root.configure(bg='#ecf0f1')
        
        self.center_window(1100, 700)
        
        # Notebook para pestañas
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Pestaña de Nueva Reserva
        reserva_frame = tk.Frame(notebook, bg='#ecf0f1')
        notebook.add(reserva_frame, text="Nueva Reserva")
        
        # Pestaña de Confirmación
        confirmacion_frame = tk.Frame(notebook, bg='#ecf0f1')
        notebook.add(confirmacion_frame, text="Confirmar Reserva")
        
        self.setup_reserva_tab(reserva_frame)
        self.setup_confirmacion_tab(confirmacion_frame)
    
    def setup_reserva_tab(self, parent):
        main_frame = tk.Frame(parent, bg='#ecf0f1', padx=20, pady=20)
        main_frame.pack(fill='both', expand=True)
        
        title_label = tk.Label(
            main_frame,
            text="NUEVA RESERVA - SELECCIÓN DE ASIENTOS",
            font=('Arial', 14, 'bold'),
            fg='#2c3e50',
            bg='#ecf0f1'
        )
        title_label.pack(pady=(0, 20))
        
        # Frame de selección de evento
        evento_frame = tk.Frame(main_frame, bg='#ecf0f1')
        evento_frame.pack(fill='x', pady=(0, 20))
        
        tk.Label(evento_frame, text="Seleccionar Evento:", bg='#ecf0f1', font=('Arial', 11)).pack(anchor='w')
        
        self.evento_combobox = ttk.Combobox(evento_frame, font=('Arial', 10), width=50, state='readonly')
        self.evento_combobox.pack(fill='x', pady=(5, 0))
        self.evento_combobox.bind('<<ComboboxSelected>>', self.on_evento_seleccionado)
        
        # Frame de mapa de asientos
        mapa_frame = tk.Frame(main_frame, bg='#ecf0f1')
        mapa_frame.pack(fill='both', expand=True, pady=(0, 20))
        
        tk.Label(mapa_frame, text="Mapa de Asientos:", bg='#ecf0f1', font=('Arial', 11)).pack(anchor='w')
        
        self.mapa_container = tk.Frame(mapa_frame, bg='white', relief='sunken', bd=1, height=300)
        self.mapa_container.pack(fill='both', expand=True, pady=(5, 0))
        self.mapa_container.pack_propagate(False)
        
        # Leyenda
        legend_frame = tk.Frame(mapa_frame, bg='#ecf0f1')
        legend_frame.pack(fill='x', pady=(5, 0))
        
        tk.Label(legend_frame, text="Leyenda:", font=('Arial', 9, 'bold'), bg='#ecf0f1').pack(side='left')
        tk.Label(legend_frame, text="■ Disponible", fg='green', font=('Arial', 9), bg='#ecf0f1').pack(side='left', padx=(10, 5))
        tk.Label(legend_frame, text="■ Reservado", fg='orange', font=('Arial', 9), bg='#ecf0f1').pack(side='left', padx=(5, 5))
        tk.Label(legend_frame, text="■ Vendido", fg='red', font=('Arial', 9), bg='#ecf0f1').pack(side='left', padx=(5, 5))
        tk.Label(legend_frame, text="■ Seleccionado", fg='blue', font=('Arial', 9), bg='#ecf0f1').pack(side='left', padx=(5, 5))
        
        # Frame de información y usuario
        info_frame = tk.Frame(main_frame, bg='#ecf0f1')
        info_frame.pack(fill='x', pady=(0, 20))
        
        # Información del asiento seleccionado
        self.info_label = tk.Label(
            info_frame,
            text="Seleccione un asiento para ver información",
            font=('Arial', 10),
            fg='#7f8c8d',
            bg='#ecf0f1'
        )
        self.info_label.pack(anchor='w')
        
        # Formulario de usuario
        user_frame = tk.Frame(info_frame, bg='#ecf0f1')
        user_frame.pack(fill='x', pady=(10, 0))
        
        tk.Label(user_frame, text="Datos del Cliente:", font=('Arial', 11, 'bold'), bg='#ecf0f1').pack(anchor='w')
        
        form_frame = tk.Frame(user_frame, bg='#ecf0f1')
        form_frame.pack(fill='x', pady=(5, 0))
        
        tk.Label(form_frame, text="Nombre:", bg='#ecf0f1', font=('Arial', 10)).grid(row=0, column=0, sticky='w', pady=2)
        self.nombre_entry = tk.Entry(form_frame, font=('Arial', 10), width=25)
        self.nombre_entry.grid(row=0, column=1, pady=2, padx=(5, 0))
        
        tk.Label(form_frame, text="Email:", bg='#ecf0f1', font=('Arial', 10)).grid(row=0, column=2, sticky='w', pady=2, padx=(10, 0))
        self.email_entry = tk.Entry(form_frame, font=('Arial', 10), width=25)
        self.email_entry.grid(row=0, column=3, pady=2, padx=(5, 0))
        
        tk.Label(form_frame, text="Teléfono:", bg='#ecf0f1', font=('Arial', 10)).grid(row=1, column=0, sticky='w', pady=2)
        self.telefono_entry = tk.Entry(form_frame, font=('Arial', 10), width=25)
        self.telefono_entry.grid(row=1, column=1, pady=2, padx=(5, 0))
        
        # Botón de reserva
        button_frame = tk.Frame(main_frame, bg='#ecf0f1')
        button_frame.pack(fill='x')
        
        self.reservar_btn = tk.Button(
            button_frame,
            text="Realizar Reserva",
            font=('Arial', 12, 'bold'),
            bg='#27ae60',
            fg='white',
            width=20,
            height=2,
            state='disabled',
            command=self.realizar_reserva
        )
        self.reservar_btn.pack()
    
    def setup_confirmacion_tab(self, parent):
        main_frame = tk.Frame(parent, bg='#ecf0f1', padx=20, pady=20)
        main_frame.pack(fill='both', expand=True)
        
        title_label = tk.Label(
            main_frame,
            text="CONFIRMAR RESERVA Y GENERAR TICKET",
            font=('Arial', 14, 'bold'),
            fg='#2c3e50',
            bg='#ecf0f1'
        )
        title_label.pack(pady=(0, 20))
        
        # Formulario de confirmación
        form_frame = tk.Frame(main_frame, bg='#ecf0f1')
        form_frame.pack(fill='x', pady=(0, 20))
        
        tk.Label(form_frame, text="Código de Reserva:", bg='#ecf0f1', font=('Arial', 11)).grid(row=0, column=0, sticky='w', pady=5)
        self.codigo_reserva_entry = tk.Entry(form_frame, font=('Arial', 11), width=20)
        self.codigo_reserva_entry.grid(row=0, column=1, pady=5, padx=(10, 0))
        
        confirmar_btn = tk.Button(
            form_frame,
            text="Confirmar Reserva",
            font=('Arial', 10, 'bold'),
            bg='#f39c12',
            fg='white',
            width=15,
            command=self.confirmar_reserva
        )
        confirmar_btn.grid(row=0, column=2, pady=5, padx=(10, 0))
        
        # Información de la reserva
        self.info_reserva_frame = tk.Frame(main_frame, bg='#ecf0f1')
        self.info_reserva_frame.pack(fill='x', pady=(0, 20))
        
        # Botón para generar ticket
        self.generar_ticket_btn = tk.Button(
            main_frame,
            text="Generar Ticket QR",
            font=('Arial', 12, 'bold'),
            bg='#9b59b6',
            fg='white',
            width=20,
            height=2,
            state='disabled',
            command=self.generar_ticket
        )
        self.generar_ticket_btn.pack()
    
    def cargar_eventos(self):
        eventos = EventoController.obtener_eventos()
        evento_dict = {}
        eventos_lista = []
        
        for evento in eventos:
            if evento['estado'] == 'ACTIVO':
                texto = f"{evento['nombre']} - {evento['fecha_evento'].strftime('%d/%m/%Y %H:%M')} - {evento['lugar']}"
                eventos_lista.append(texto)
                evento_dict[texto] = evento['id']
        
        self.evento_combobox['values'] = eventos_lista
        self.evento_dict = evento_dict
    
    def on_evento_seleccionado(self, event):
        evento_texto = self.evento_combobox.get()
        if evento_texto in self.evento_dict:
            self.evento_seleccionado = self.evento_dict[evento_texto]
            self.mostrar_mapa_asientos()
    
    def mostrar_mapa_asientos(self):
        # Limpiar mapa anterior
        for widget in self.mapa_container.winfo_children():
            widget.destroy()
        
        if not self.evento_seleccionado:
            return
        
        # Obtener mapa de asientos
        mapa = AsientoController.obtener_mapa_asientos(self.evento_seleccionado)
        
        # Crear canvas con scroll
        canvas = tk.Canvas(self.mapa_container, bg='white')
        scrollbar = ttk.Scrollbar(self.mapa_container, orient='vertical', command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='white')
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Mostrar asientos
        for fila, asientos in mapa.items():
            fila_frame = tk.Frame(scrollable_frame, bg='white')
            fila_frame.pack(fill='x', pady=2)
            
            tk.Label(fila_frame, text=f"Fila {fila}:", width=8, font=('Arial', 9), bg='white').pack(side='left')
            
            for asiento in asientos:
                color = 'green' if asiento['estado'] == 'DISPONIBLE' else 'orange' if asiento['estado'] == 'RESERVADO' else 'red'
                
                btn = tk.Button(
                    fila_frame,
                    text=f"{asiento['numero']}",
                    font=('Arial', 8),
                    bg=color,
                    fg='white',
                    width=3,
                    relief='raised',
                    command=lambda a=asiento: self.seleccionar_asiento(a)
                )
                
                if asiento['estado'] != 'DISPONIBLE':
                    btn.config(state='disabled')
                
                btn.pack(side='left', padx=1)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
    
    def seleccionar_asiento(self, asiento):
        self.asiento_seleccionado = asiento
        
        # Actualizar información
        info_text = f"Asiento: Fila {asiento['fila']} - Número {asiento['numero']} | " \
                   f"Tipo: {asiento['tipo']} | " \
                   f"Precio: ${asiento['precio_final']:.2f} | " \
                   f"Estado: {asiento['estado']}"
        
        self.info_label.config(text=info_text, fg='#2c3e50')
        
        # Habilitar botón de reserva si hay usuario
        self.verificar_reserva_disponible()
    
    def verificar_reserva_disponible(self):
        if (self.asiento_seleccionado and 
            self.asiento_seleccionado['estado'] == 'DISPONIBLE' and
            self.nombre_entry.get().strip() and 
            self.email_entry.get().strip()):
            self.reservar_btn.config(state='normal')
        else:
            self.reservar_btn.config(state='disabled')
    
    def realizar_reserva(self):
        nombre = self.nombre_entry.get().strip()
        email = self.email_entry.get().strip()
        telefono = self.telefono_entry.get().strip()
        
        if not nombre or not email:
            messagebox.showerror("Error", "Nombre y email son obligatorios")
            return
        
        # Buscar o crear usuario
        from models.usuario import Usuario
        usuario = Usuario.obtener_por_email(email)
        if not usuario:
            usuario_obj = Usuario(nombre=nombre, email=email, telefono=telefono)
            usuario_id = usuario_obj.guardar()
        else:
            usuario_id = usuario['id']
        
        # Crear reserva
        success, message = ReservaController.crear_reserva(
            usuario_id, 
            self.evento_seleccionado, 
            self.asiento_seleccionado['id']
        )
        
        if success:
            messagebox.showinfo("Éxito", message)
            # Mostrar código de reserva
            self.codigo_reserva_entry.delete(0, tk.END)
            self.codigo_reserva_entry.insert(0, message.split(": ")[1])
            
            # Limpiar selección
            self.asiento_seleccionado = None
            self.info_label.config(text="Seleccione un asiento para ver información", fg='#7f8c8d')
            self.reservar_btn.config(state='disabled')
            
            # Actualizar mapa
            self.mostrar_mapa_asientos()
        else:
            messagebox.showerror("Error", message)
    
    def confirmar_reserva(self):
        codigo_reserva = self.codigo_reserva_entry.get().strip()
        
        if not codigo_reserva:
            messagebox.showerror("Error", "Ingrese un código de reserva")
            return
        
        success, message = ReservaController.confirmar_reserva(codigo_reserva)
        
        if success:
            messagebox.showinfo("Éxito", message)
            self.generar_ticket_btn.config(state='normal')
            self.mostrar_info_reserva(codigo_reserva)
        else:
            messagebox.showerror("Error", message)
    
    def mostrar_info_reserva(self, codigo_reserva):
        # Limpiar frame anterior
        for widget in self.info_reserva_frame.winfo_children():
            widget.destroy()
        
        reserva = ReservaController.obtener_reserva_por_codigo(codigo_reserva)
        
        if reserva:
            info_text = f"""
Reserva Confirmada:
Evento: {reserva['evento_nombre']}
Fecha: {reserva['fecha_evento'].strftime('%d/%m/%Y %H:%M')}
Lugar: {reserva['lugar']}
Asiento: Fila {reserva['fila']} - Número {reserva['numero']}
Tipo: {reserva['tipo_asiento']}
Precio: ${reserva['precio_final']:.2f}
Cliente: {reserva['usuario_nombre']}
Email: {reserva['email']}
            """
            
            tk.Label(
                self.info_reserva_frame,
                text=info_text.strip(),
                font=('Arial', 10),
                justify='left',
                bg='#ecf0f1'
            ).pack(anchor='w')
    
    def generar_ticket(self):
        codigo_reserva = self.codigo_reserva_entry.get().strip()
        
        if not codigo_reserva:
            messagebox.showerror("Error", "Ingrese un código de reserva")
            return
        
        reserva = ReservaController.obtener_reserva_por_codigo(codigo_reserva)
        
        if reserva and reserva['estado'] == 'CONFIRMADA':
            from controllers.ticket_controller import TicketController
            ticket_id = TicketController.generar_ticket(reserva['id'])
            
            messagebox.showinfo("Éxito", f"Ticket generado exitosamente. ID: {ticket_id}")
        else:
            messagebox.showerror("Error", "La reserva no está confirmada o no existe")