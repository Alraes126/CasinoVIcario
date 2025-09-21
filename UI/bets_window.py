import tkinter as tk
from tkinter import ttk
import datetime

class BetsWindow:
    def __init__(self, root, db, user, notebook):
        self.root = root
        self.db = db
        self.user = user
        self.notebook = notebook

        for widget in self.root.winfo_children():
            widget.destroy()

        self.create_widgets()
        self.load_bets()

    def create_widgets(self):
        frame = ttk.Frame(self.root, padding=20)
        frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(frame, text="🎯 MIS APUESTAS", font=("Arial", 16, "bold")).pack(pady=10)

        columns = ("ID", "Juego", "Monto", "Resultado", "Ganancia", "Fecha")
        self.tree = ttk.Treeview(frame, columns=columns, show="headings", height=10)

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)

        self.tree.pack(pady=10, fill=tk.BOTH, expand=True)

        ttk.Button(frame, text="Volver", command=self.back_to_dashboard).pack(pady=10)

    def load_bets(self):
        # Placeholder data
        dummy_bets = [
            {'idapuesta': 1, 'juego': 'Tragamonedas', 'monto': 10.0, 'resultado': 'Ganó', 'ganancia': 20.0, 'fecha_apuesta': datetime.date(2023, 10, 27)},
            {'idapuesta': 2, 'juego': 'Tragamonedas', 'monto': 5.0, 'resultado': 'Perdió', 'ganancia': 0.0, 'fecha_apuesta': datetime.date(2023, 10, 26)},
        ]

        for bet in dummy_bets:
            self.tree.insert("", "end", values=(
                bet['idapuesta'],
                bet['juego'],
                f"${bet['monto']:.2f}",
                bet['resultado'],
                f"${bet['ganancia']:.2f}",
                bet['fecha_apuesta']
            ))

    def back_to_dashboard(self):
        self.notebook.select(2) # Switch to Dashboard tab
