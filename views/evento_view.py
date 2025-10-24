import tkinter as tk
from tkinter import ttk, messagebox
from controllers.evento_controller import EventoController
from datetime import datetime

class EventoView:
    def __init__(self, root):
        self.root = root
        self.setup_ui()
        self.cargar_eventos()
    
    def center_window(self, width, height):
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def setup_ui(self):
        self.root.title("Gestión de Eventos")
        self.root.geometry("1000x600")
        self.root.configure(bg='#ecf0f1')
        
        self.center_window(1000, 600)
        
        main_frame = tk.Frame(self.root, bg='#ecf0f1')
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        title_label = tk.Label(
            main_frame,
            text="GESTIÓN DE EVENTOS",
            font=('Arial', 16, 'bold'),
            fg='#2c3e50',
            bg='#ecf0f1'
        )
        title_label.pack(pady=(0, 20))
        
        search_frame = tk.Frame(main_frame, bg='#ecf0f1')
        search_frame.pack(fill='x', pady=(0, 10))
        
        tk.Label(
            search_frame,
            text="Buscar:",
            font=('Arial', 10),
            bg='#ecf0f1'
        ).pack(side='left')
        
        self.search_entry = tk.Entry(
            search_frame,
            font=('Arial', 10),
            width=30
        )
        self.search_entry.pack(side='left', padx=(5, 10))
        
        search_btn = tk.Button(
            search_frame,
            text="Buscar Evento",
            font=('Arial', 10),
            bg='#3498db',
            fg='white',
            command=self.buscar_eventos
        )
        search_btn.pack(side='left', padx=(0, 10))
        
        clear_btn = tk.Button(
            search_frame,
            text="Mostrar Todos",
            font=('Arial', 10),
            bg='#95a5a6',
            fg='white',
            command=self.cargar_eventos
        )
        clear_btn.pack(side='left')
        
        buttons_frame = tk.Frame(main_frame, bg='#ecf0f1')
        buttons_frame.pack(fill='x', pady=(0, 10))
        
        add_btn = tk.Button(
            buttons_frame,
            text="Agregar Evento",
            font=('Arial', 10, 'bold'),
            bg='#27ae60',
            fg='white',
            command=self.agregar_evento
        )
        add_btn.pack(side='left', padx=(0, 10))
        
        edit_btn = tk.Button(
            buttons_frame,
            text="Editar Evento",
            font=('Arial', 10, 'bold'),
            bg='#f39c12',
            fg='white',
            command=self.editar_evento
        )
        edit_btn.pack(side='left', padx=(0, 10))
        
        asientos_btn = tk.Button(
            buttons_frame,
            text="Ver Mapa de Asientos",
            font=('Arial', 10, 'bold'),
            bg='#3498db',
            fg='white',
            command=self.ver_mapa_asientos
        )
        asientos_btn.pack(side='left')
        
        tree_frame = tk.Frame(main_frame, bg='#ecf0f1')
        tree_frame.pack(fill='both', expand=True)
        
        columns = ('ID', 'Nombre', 'Fecha', 'Lugar', 'Capacidad', 'Disponibles', 'Precio Base', 'Estado')
        self.tree = ttk.Treeview(tree_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)
        
        scrollbar = ttk.Scrollbar(tree_frame, orient='vertical', command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
    
    def cargar_eventos(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        eventos = EventoController.obtener_eventos()
        for evento in eventos:
            self.tree.insert('', 'end', values=(
                evento['id'],
                evento['nombre'],
                evento['fecha_evento'].strftime('%Y-%m-%d %H:%M') if evento['fecha_evento'] else '',
                evento['lugar'],
                evento['capacidad_total'],
                evento['asientos_disponibles'],
                f"${evento['precio_base']:.2f}",
                evento['estado']
            ))
    
    def buscar_eventos(self):
        nombre = self.search_entry.get().strip()
        if not nombre:
            self.cargar_eventos()
            return
        
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        eventos = EventoController.buscar_eventos_por_nombre(nombre)
        for evento in eventos:
            self.tree.insert('', 'end', values=(
                evento['id'],
                evento['nombre'],
                evento['fecha_evento'].strftime('%Y-%m-%d %H:%M') if evento['fecha_evento'] else '',
                evento['lugar'],
                evento['capacidad_total'],
                'N/A',  # No disponible en búsqueda simple
                f"${evento['precio_base']:.2f}",
                evento['estado']
            ))
    
    def agregar_evento(self):
        self.mostrar_formulario_evento()
    
    def editar_evento(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Advertencia", "Por favor seleccione un evento para editar")
            return
        
        item = self.tree.item(selected_item[0])
        evento_id = item['values'][0]
        
        evento = EventoController.obtener_evento_por_id(evento_id)
        if evento:
            self.mostrar_formulario_evento(evento)
    
    def ver_mapa_asientos(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Advertencia", "Por favor seleccione un evento")
            return
        
        item = self.tree.item(selected_item[0])
        evento_id = item['values'][0]
        evento_nombre = item['values'][1]
        
        mapa_window = tk.Toplevel(self.root)
        mapa_window.title(f"Mapa de Asientos - {evento_nombre}")
        mapa_window.geometry("800x600")
        mapa_window.configure(bg='#ecf0f1')
        
        screen_width = mapa_window.winfo_screenwidth()
        screen_height = mapa_window.winfo_screenheight()
        x = (screen_width - 800) // 2
        y = (screen_height - 600) // 2
        mapa_window.geometry(f'800x600+{x}+{y}')
        
        from controllers.asiento_controller import AsientoController
        
        main_frame = tk.Frame(mapa_window, bg='#ecf0f1', padx=20, pady=20)
        main_frame.pack(fill='both', expand=True)
        
        title_label = tk.Label(
            main_frame,
            text=f"MAPA DE ASIENTOS - {evento_nombre}",
            font=('Arial', 14, 'bold'),
            fg='#2c3e50',
            bg='#ecf0f1'
        )
        title_label.pack(pady=(0, 20))
        
        # Obtener mapa de asientos
        mapa = AsientoController.obtener_mapa_asientos(evento_id)
        
        # Crear frame para el mapa
        mapa_frame = tk.Frame(main_frame, bg='#ecf0f1')
        mapa_frame.pack(fill='both', expand=True)
        
        # Mostrar leyenda
        legend_frame = tk.Frame(mapa_frame, bg='#ecf0f1')
        legend_frame.pack(fill='x', pady=(0, 10))
        
        tk.Label(legend_frame, text="Leyenda:", font=('Arial', 10, 'bold'), bg='#ecf0f1').pack(side='left')
        tk.Label(legend_frame, text="■ Disponible", fg='green', font=('Arial', 10), bg='#ecf0f1').pack(side='left', padx=(10, 5))
        tk.Label(legend_frame, text="■ Reservado", fg='orange', font=('Arial', 10), bg='#ecf0f1').pack(side='left', padx=(5, 5))
        tk.Label(legend_frame, text="■ Vendido", fg='red', font=('Arial', 10), bg='#ecf0f1').pack(side='left', padx=(5, 5))
        
        # Crear canvas para asientos
        canvas_frame = tk.Frame(mapa_frame, bg='white', relief='sunken', bd=1)
        canvas_frame.pack(fill='both', expand=True)
        
        # Mostrar asientos por fila
        row_frame = tk.Frame(canvas_frame, bg='white')
        row_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        for fila, asientos in mapa.items():
            fila_frame = tk.Frame(row_frame, bg='white')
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
                    relief='raised'
                )
                btn.pack(side='left', padx=1)
                btn.config(state='disabled')  # Solo visualización
    
    def mostrar_formulario_evento(self, evento=None):
        form_window = tk.Toplevel(self.root)
        form_window.title("Agregar Evento" if evento is None else "Editar Evento")
        form_window.geometry("500x500")
        form_window.configure(bg='#ecf0f1')
        form_window.resizable(False, False)
        
        screen_width = form_window.winfo_screenwidth()
        screen_height = form_window.winfo_screenheight()
        x = (screen_width - 500) // 2
        y = (screen_height - 500) // 2
        form_window.geometry(f'500x500+{x}+{y}')
        
        main_frame = tk.Frame(form_window, bg='#ecf0f1', padx=20, pady=20)
        main_frame.pack(fill='both', expand=True)
        
        # Campos del formulario
        campos = [
            ("Nombre:", "nombre", 200),
            ("Descripción:", "descripcion", 200),
            ("Fecha Evento (YYYY-MM-DD HH:MM):", "fecha_evento", 200),
            ("Lugar:", "lugar", 200),
            ("Capacidad Total:", "capacidad_total", 200),
            ("Precio Base:", "precio_base", 200)
        ]
        
        entries = {}
        
        for i, (label, key, width) in enumerate(campos):
            tk.Label(main_frame, text=label, bg='#ecf0f1', font=('Arial', 10)).grid(row=i, column=0, sticky='w', pady=5)
            if key == 'descripcion':
                entry = tk.Text(main_frame, font=('Arial', 10), width=30, height=4)
            else:
                entry = tk.Entry(main_frame, font=('Arial', 10), width=30)
            entry.grid(row=i, column=1, pady=5, padx=(10, 0))
            entries[key] = entry
        
        # Estado (solo para edición)
        if evento:
            tk.Label(main_frame, text="Estado:", bg='#ecf0f1', font=('Arial', 10)).grid(row=6, column=0, sticky='w', pady=5)
            estado_combobox = ttk.Combobox(main_frame, font=('Arial', 10), width=28, state='readonly')
            estado_combobox['values'] = ('ACTIVO', 'CANCELADO', 'COMPLETADO')
            estado_combobox.grid(row=6, column=1, pady=5, padx=(10, 0))
            entries['estado'] = estado_combobox
        
        # Llenar campos si es edición
        if evento:
            entries['nombre'].insert(0, evento['nombre'])
            entries['descripcion'].insert('1.0', evento['descripcion'])
            entries['fecha_evento'].insert(0, evento['fecha_evento'].strftime('%Y-%m-%d %H:%M') if evento['fecha_evento'] else '')
            entries['lugar'].insert(0, evento['lugar'])
            entries['capacidad_total'].insert(0, str(evento['capacidad_total']))
            entries['precio_base'].insert(0, str(evento['precio_base']))
            if 'estado' in entries:
                entries['estado'].set(evento['estado'])
        
        # Botones
        button_frame = tk.Frame(main_frame, bg='#ecf0f1')
        button_frame.grid(row=7, column=0, columnspan=2, pady=20)
        
        def guardar_evento():
            datos = {}
            for key, entry in entries.items():
                if key == 'descripcion':
                    datos[key] = entry.get('1.0', 'end-1c').strip()
                else:
                    datos[key] = entry.get().strip()
            
            # Validaciones
            required_fields = ['nombre', 'fecha_evento', 'lugar', 'capacidad_total', 'precio_base']
            if not all(datos[field] for field in required_fields):
                messagebox.showerror("Error", "Todos los campos son obligatorios")
                return
            
            try:
                int(datos['capacidad_total'])
            except ValueError:
                messagebox.showerror("Error", "La capacidad debe ser un número entero")
                return
            
            try:
                float(datos['precio_base'])
            except ValueError:
                messagebox.showerror("Error", "El precio base debe ser un número válido")
                return
            
            try:
                # Validar formato de fecha
                datetime.strptime(datos['fecha_evento'], '%Y-%m-%d %H:%M')
            except ValueError:
                messagebox.showerror("Error", "Formato de fecha inválido. Use YYYY-MM-DD HH:MM")
                return
            
            try:
                if evento:
                    estado = datos.get('estado', evento['estado'])
                    EventoController.actualizar_evento(
                        evento['id'], 
                        datos['nombre'], 
                        datos['descripcion'],
                        datos['fecha_evento'],
                        datos['lugar'],
                        int(datos['capacidad_total']),
                        float(datos['precio_base']),
                        estado
                    )
                    messagebox.showinfo("Éxito", "Evento actualizado correctamente")
                else:
                    EventoController.crear_evento(
                        datos['nombre'], 
                        datos['descripcion'],
                        datos['fecha_evento'],
                        datos['lugar'],
                        int(datos['capacidad_total']),
                        float(datos['precio_base'])
                    )
                    messagebox.showinfo("Éxito", "Evento creado correctamente")
                
                form_window.destroy()
                self.cargar_eventos()
                
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo guardar el evento: {str(e)}")
        
        save_btn = tk.Button(
            button_frame,
            text="Guardar",
            font=('Arial', 10, 'bold'),
            bg='#27ae60',
            fg='white',
            width=15,
            command=guardar_evento
        )
        save_btn.pack(side='left', padx=(0, 10))
        
        cancel_btn = tk.Button(
            button_frame,
            text="Cancelar",
            font=('Arial', 10),
            bg='#95a5a6',
            fg='white',
            width=15,
            command=form_window.destroy
        )
        cancel_btn.pack(side='left')