import tkinter as tk
from tkinter import ttk

class UserDashboard:
    def __init__(self, root, db, user, notebook):
        self.root = root
        self.db = db
        self.user = user
        self.notebook = notebook
        self.create_widgets()

    def create_widgets(self):
        # Dashboard principal
        frame = ttk.Frame(self.root, padding=20)
        frame.pack()

        ttk.Label(frame, text=f"👋 Bienvenido {self.user['nombre']}",
                  font=("Arial", 16, "bold")).pack(pady=10)

        ttk.Label(frame, text=f"Saldo: ${self.user['saldo']:.2f}",
                  font=("Arial", 14)).pack(pady=5)

        ttk.Label(frame, text="🎰 ¿Qué quieres hacer hoy?",
                  font=("Arial", 12)).pack(pady=20)

        ttk.Button(frame, text="Jugar Tragamonedas",
                   command=self.open_slots, width=20).pack(pady=5)
        ttk.Button(frame, text="Ver mis Transacciones",
                   command=self.open_transactions, width=20).pack(pady=5)
        ttk.Button(frame, text="Ver mis Apuestas",
                   command=self.open_bets, width=20).pack(pady=5)

    def open_slots(self):
        self.notebook.select(3) # Switch to Slot Machine tab

    def open_transactions(self):
        self.notebook.select(5) # Switch to Transactions tab

    def open_bets(self):
        self.notebook.select(4) # Switch to Bets tab
