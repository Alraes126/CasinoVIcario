import tkinter as tk
from tkinter import ttk, messagebox

class RegisterWindow:
    def __init__(self, root, db):
        self.root = root
        self.db = db
        self.create_widgets()

    def create_widgets(self):
        frame = ttk.Frame(self.root, padding=20)
        frame.pack()

        ttk.Label(frame, text="📝 Registro Nuevo Usuario", font=("Arial", 14)).pack(pady=10)

        self.entries = {}

        # Nombre
        ttk.Label(frame, text="Nombre:").pack(pady=5)
        self.entries['nombre'] = ttk.Entry(frame, width=30)
        self.entries['nombre'].pack(pady=5)

        # Email
        ttk.Label(frame, text="Email:").pack(pady=5)
        self.entries['email'] = ttk.Entry(frame, width=30)
        self.entries['email'].pack(pady=5)

        # Contraseña
        ttk.Label(frame, text="Contraseña:").pack(pady=5)
        self.entries['password'] = ttk.Entry(frame, width=30, show="*")
        self.entries['password'].pack(pady=5)

        # Edad
        ttk.Label(frame, text="Edad:").pack(pady=5)
        self.entries['edad'] = ttk.Entry(frame, width=30)
        self.entries['edad'].pack(pady=5)

        # Celular
        ttk.Label(frame, text="Celular:").pack(pady=5)
        self.entries['celular'] = ttk.Entry(frame, width=30)
        self.entries['celular'].pack(pady=5)

        # Apodo
        ttk.Label(frame, text="Apodo:").pack(pady=5)
        self.entries['apodo'] = ttk.Entry(frame, width=30)
        self.entries['apodo'].pack(pady=5)


        ttk.Button(frame, text="Registrar", command=self.register).pack(pady=20)

    def register(self):
        # Basic validation
        data = {key: entry.get() for key, entry in self.entries.items()}
        if not all(data.values()):
            messagebox.showerror("Error", "Todos los campos son requeridos")
            return

        try:
            edad = int(data['edad'])
            if edad < 18:
                messagebox.showerror("Error", "Debes ser mayor de 18 años")
                return
        except ValueError:
            messagebox.showerror("Error", "Edad inválida")
            return

        messagebox.showinfo("Éxito", "register complete")