import tkinter as tk
from tkinter import ttk, messagebox

class LoginWindow:
    def __init__(self, root, db, notebook):
        self.root = root
        self.db = db
        self.notebook = notebook
        self.create_widgets()

    def create_widgets(self):
        # Frame principal
        frame = ttk.Frame(self.root, padding=20)
        frame.pack()

        ttk.Label(frame, text="🎰 CASINO VICARIO", font=("Arial", 16, "bold")).pack(pady=10)
        ttk.Label(frame, text="Email:").pack(pady=5)

        self.email = ttk.Entry(frame, width=30)
        self.email.pack(pady=5)

        ttk.Label(frame, text="Contraseña:").pack(pady=5)
        self.password = ttk.Entry(frame, width=30, show="*")
        self.password.pack(pady=5)

        ttk.Button(frame, text="Ingresar", command=self.login).pack(pady=10)
        ttk.Button(frame, text="Registrar", command=self.open_register).pack(pady=5)

    def login(self):
        messagebox.showinfo("Login", "login complete")
        self.notebook.select(2) # Switch to Dashboard tab

    def open_register(self):
        self.notebook.select(1) # Switch to Register tab
