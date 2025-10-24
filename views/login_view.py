import tkinter as tk
from tkinter import messagebox, ttk

class LoginView:
    def __init__(self, root, on_login_success):
        self.root = root
        self.on_login_success = on_login_success
        self.setup_ui()
    
    def center_window(self, width, height):
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def setup_ui(self):
        self.root.title("Sistema de Tickets - Login")
        self.root.geometry("400x300")
        self.root.configure(bg='#2c3e50')
        self.root.resizable(False, False)
        
        self.center_window(400, 300)
        
        main_frame = tk.Frame(self.root, bg='#2c3e50', padx=30, pady=40)
        main_frame.pack(expand=True, fill='both')
        
        title_label = tk.Label(
            main_frame, 
            text="SISTEMA DE VENTA DE TICKETS", 
            font=('Arial', 16, 'bold'),
            fg='white',
            bg='#2c3e50'
        )
        title_label.pack(pady=(0, 30))
        
        form_frame = tk.Frame(main_frame, bg='#34495e', padx=20, pady=20)
        form_frame.pack(expand=True, fill='both')
        
        tk.Label(
            form_frame, 
            text="Usuario:", 
            font=('Arial', 11),
            fg='white',
            bg='#34495e'
        ).grid(row=0, column=0, sticky='w', pady=(0, 10))
        
        self.usuario_entry = tk.Entry(
            form_frame, 
            font=('Arial', 11),
            width=20
        )
        self.usuario_entry.grid(row=0, column=1, pady=(0, 10), padx=(10, 0))
        
        tk.Label(
            form_frame, 
            text="Contraseña:", 
            font=('Arial', 11),
            fg='white',
            bg='#34495e'
        ).grid(row=1, column=0, sticky='w', pady=(0, 20))
        
        self.password_entry = tk.Entry(
            form_frame, 
            font=('Arial', 11),
            width=20,
            show='*'
        )
        self.password_entry.grid(row=1, column=1, pady=(0, 20), padx=(10, 0))
        
        login_btn = tk.Button(
            form_frame,
            text="Iniciar Sesión",
            font=('Arial', 11, 'bold'),
            bg='#3498db',
            fg='white',
            width=15,
            height=2,
            command=self.login
        )
        login_btn.grid(row=2, column=0, columnspan=2, pady=(10, 0))
        
        self.root.bind('<Return>', lambda event: self.login())
        self.usuario_entry.focus()
    
    def login(self):
        from controllers.auth_controller import AuthController
        
        usuario = self.usuario_entry.get().strip()
        password = self.password_entry.get().strip()
        
        if not usuario or not password:
            messagebox.showerror("Error", "Por favor complete todos los campos")
            return
        
        if AuthController.login(usuario, password):
            self.on_login_success()
        else:
            messagebox.showerror("Error", "Credenciales incorrectas")
            self.password_entry.delete(0, tk.END)
            self.password_entry.focus()