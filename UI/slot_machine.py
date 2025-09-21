import tkinter as tk
from tkinter import ttk, messagebox
import random

class SlotMachine:
    def __init__(self, root, db, user, notebook):
        self.root = root
        self.db = db
        self.user = user
        self.notebook = notebook

        # Limpiar ventana
        for widget in self.root.winfo_children():
            widget.destroy()

        self.create_widgets()

    def create_widgets(self):
        frame = ttk.Frame(self.root, padding=20)
        frame.pack()

        ttk.Label(frame, text="🎰 TRAGAMONEDAS", font=("Arial", 16, "bold")).pack(pady=10)
        self.saldo_label = ttk.Label(frame, text=f"Saldo: ${self.user['saldo']:.2f}")
        self.saldo_label.pack(pady=5)

        # Rodillos
        self.slots_frame = ttk.Frame(frame)
        self.slots_frame.pack(pady=20)

        self.slots = []
        for i in range(3):
            label = ttk.Label(self.slots_frame, text="🍒", font=("Arial", 32), width=3)
            label.grid(row=0, column=i, padx=5)
            self.slots.append(label)

        # Apuesta
        ttk.Label(frame, text="Apuesta:").pack(pady=5)
        self.bet = ttk.Spinbox(frame, from_=10, to=1000, increment=10, width=10)
        self.bet.pack(pady=5)
        self.bet.set(10)

        # Botones
        ttk.Button(frame, text="JUGAR", command=self.play).pack(pady=10)
        ttk.Button(frame, text="Volver", command=self.back_to_dashboard).pack(pady=5)

        self.result_label = ttk.Label(frame, text="", font=("Arial", 12))
        self.result_label.pack(pady=10)

    def play(self):
        try:
            bet_amount = float(self.bet.get())
            if bet_amount > self.user['saldo']:
                messagebox.showerror("Error", "Saldo insuficiente")
                return

            # Girar rodillos
            symbols = ["🍒", "🍋", "🍊", "🍇", "🔔", "💎", "7️⃣"]
            results = [random.choice(symbols) for _ in range(3)]

            for i, symbol in enumerate(results):
                self.slots[i].config(text=symbol)

            # Verificar resultado
            if results[0] == results[1] == results[2]:
                win = bet_amount * 3
                message = f"🎉 JACKPOT! Ganas ${win:.2f}"
            elif results[0] == results[1] or results[1] == results[2]:
                win = bet_amount * 2
                message = f"👍 Ganas ${win:.2f}"
            else:
                win = 0
                message = "😢 Perdiste"

            self.result_label.config(text=message)

            # Actualizar saldo en UI
            self.user['saldo'] += (win - bet_amount)
            self.saldo_label.config(text=f"Saldo: ${self.user['saldo']:.2f}")
            messagebox.showinfo("Resultado", message)


        except Exception as e:
            messagebox.showerror("Error", str(e))

    def back_to_dashboard(self):
        self.notebook.select(2) # Switch to Dashboard tab
