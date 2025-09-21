import tkinter as tk
from tkinter import ttk
import datetime

class BetsWindow:
    def __init__(self, root, db, user, notebook):
        # Inicializa la ventana de apuestas.
        # Guarda la ventana principal (root), la conexión a la base de datos (db), 
        # el usuario (user) y el widget de pestañas (notebook).
        self.root = root
        self.db = db
        self.user = user
        self.notebook = notebook

        # Limpia la ventana principal de cualquier widget que existiera antes.
        for widget in self.root.winfo_children():
            widget.destroy()

        # Llama a la función para crear todos los widgets de esta ventana.
        self.create_widgets()
        # Llama a la función para cargar las apuestas del usuario en la tabla.
        self.load_bets()

    def create_widgets(self):
        # Esta función crea todos los widgets de la ventana de apuestas.

        # Crea un marco (frame) principal para organizar los widgets de la ventana.
        self.frame = ttk.Frame(self.root, padding=20)
        self.frame.grid(row=0, column=0, sticky="nsew")

        # Configura el sistema de grillas (grid) para que se expanda correctamente.
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)
        self.frame.grid_rowconfigure(2, weight=1)
        for i in range(6):
            self.frame.grid_columnconfigure(i, weight=1)

        # Aquí se crea la etiqueta para el título de la ventana.
        title_label = ttk.Label(self.frame, text="🎯 MIS APUESTAS", font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=6, pady=10)

        # Define los nombres de las columnas para la tabla de apuestas.
        columns = ("ID", "Juego", "Monto", "Resultado", "Ganancia", "Fecha")

        # Crea las etiquetas para las cabeceras de la tabla.
        for i, col in enumerate(columns):
            header_label = ttk.Label(self.frame, text=col, font=("Arial", 10, "bold"))
            header_label.grid(row=1, column=i, pady=5, padx=5, sticky="w")

        # Aquí se crea el botón para volver al panel principal del usuario.
        back_button = ttk.Button(self.frame, text="Volver", command=self.back_to_dashboard)
        back_button.grid(row=3, column=0, columnspan=6, pady=10)


    def load_bets(self):
        # Esta función carga los datos de las apuestas en la tabla.
        
        # Datos de ejemplo. TODO: Reemplazar con datos reales de la base de datos.
        dummy_bets = [
            {'idapuesta': 1, 'juego': 'Tragamonedas', 'monto': 10.0, 'resultado': 'Ganó', 'ganancia': 20.0, 'fecha_apuesta': datetime.date(2023, 10, 27)},
            {'idapuesta': 2, 'juego': 'Tragamonedas', 'monto': 5.0, 'resultado': 'Perdió', 'ganancia': 0.0, 'fecha_apuesta': datetime.date(2023, 10, 26)},
        ]

        # Crea una fila de etiquetas para cada apuesta en los datos de ejemplo.
        for i, bet in enumerate(dummy_bets):
            ttk.Label(self.frame, text=bet['idapuesta']).grid(row=i + 2, column=0, pady=2, padx=5, sticky="w")
            ttk.Label(self.frame, text=bet['juego']).grid(row=i + 2, column=1, pady=2, padx=5, sticky="w")
            ttk.Label(self.frame, text=f"${bet['monto']:.2f}").grid(row=i + 2, column=2, pady=2, padx=5, sticky="w")
            ttk.Label(self.frame, text=bet['resultado']).grid(row=i + 2, column=3, pady=2, padx=5, sticky="w")
            ttk.Label(self.frame, text=f"${bet['ganancia']:.2f}").grid(row=i + 2, column=4, pady=2, padx=5, sticky="w")
            ttk.Label(self.frame, text=bet['fecha_apuesta']).grid(row=i + 2, column=5, pady=2, padx=5, sticky="w")


    def back_to_dashboard(self):
        # Esta función sirve para cambiar a la pestaña del panel de usuario (Dashboard).
        self.notebook.select(2) # Asume que el Dashboard es la tercera pestaña (índice 2).