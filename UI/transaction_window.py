import tkinter as tk
from tkinter import ttk
import datetime

class TransactionsWindow:
    def __init__(self, root, db, user, notebook):
        # Inicializa la ventana de transacciones.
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
        # Llama a la función para cargar las transacciones del usuario en la tabla.
        self.load_transactions()

    def create_widgets(self):
        # Esta función crea todos los widgets de la ventana de transacciones.

        # Crea un marco (frame) principal para organizar los widgets de la ventana.
        self.frame = ttk.Frame(self.root, padding=20)
        self.frame.grid(row=0, column=0, sticky="nsew")

        # Configura el sistema de grillas (grid) para que se expanda correctamente.
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)
        self.frame.grid_rowconfigure(2, weight=1)
        for i in range(5):
            self.frame.grid_columnconfigure(i, weight=1)

        # Aquí se crea la etiqueta para el título de la ventana.
        title_label = ttk.Label(self.frame, text="💳 MIS TRANSACCIONES", font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=5, pady=10)

        # Define los nombres de las columnas para la tabla de transacciones.
        columns = ("ID", "Tipo", "Monto", "Fecha", "Estado")

        # Crea las etiquetas para las cabeceras de la tabla.
        for i, col in enumerate(columns):
            header_label = ttk.Label(self.frame, text=col, font=("Arial", 10, "bold"))
            header_label.grid(row=1, column=i, pady=5, padx=5, sticky="w")

        # Aquí se crea el botón para volver al panel principal del usuario.
        back_button = ttk.Button(self.frame, text="Volver", command=self.back_to_dashboard)
        back_button.grid(row=3, column=0, columnspan=5, pady=10)


    def load_transactions(self):
        # Esta función carga los datos de las transacciones en la tabla.

        # Datos de ejemplo. TODO: Reemplazar con datos reales de la base de datos.
        dummy_transactions = [
            {'idtransaccion': 1, 'tipo': 'Depósito', 'monto_transaccion': 100.0, 'fecha_transaccion': datetime.date(2023, 10, 27), 'estado': 'Completado'},
            {'idtransaccion': 2, 'tipo': 'Retiro', 'monto_transaccion': 50.0, 'fecha_transaccion': datetime.date(2023, 10, 26), 'estado': 'Completado'},
        ]

        # Crea una fila de etiquetas para cada transacción en los datos de ejemplo.
        for i, trans in enumerate(dummy_transactions):
            ttk.Label(self.frame, text=trans['idtransaccion']).grid(row=i + 2, column=0, pady=2, padx=5, sticky="w")
            ttk.Label(self.frame, text=trans['tipo']).grid(row=i + 2, column=1, pady=2, padx=5, sticky="w")
            ttk.Label(self.frame, text=f"${trans['monto_transaccion']:.2f}").grid(row=i + 2, column=2, pady=2, padx=5, sticky="w")
            ttk.Label(self.frame, text=trans['fecha_transaccion']).grid(row=i + 2, column=3, pady=2, padx=5, sticky="w")
            ttk.Label(self.frame, text=trans['estado']).grid(row=i + 2, column=4, pady=2, padx=5, sticky="w")

    def back_to_dashboard(self):
        # Esta función sirve para cambiar a la pestaña del panel de usuario (Dashboard).
        self.notebook.select(2) # Asume que el Dashboard es la tercera pestaña (índice 2).
