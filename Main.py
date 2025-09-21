import tkinter as tk
from tkinter import ttk
from UI.login_window import LoginWindow
from UI.register_window import RegisterWindow
from UI.user_dashboard import UserDashboard
from UI.slot_machine import SlotMachine
from UI.bets_window import BetsWindow
from UI.transaction_window import TransactionsWindow

def main():
    root = tk.Tk()
    root.title("Casino Vicario")
    root.geometry("800x600")

    notebook = ttk.Notebook(root)
    notebook.pack(pady=10, padx=10, fill="both", expand=True)

    # Create a dummy db object for now
    db_placeholder = None
    user_placeholder = {'idcedula': 1, 'nombre': 'Test User', 'saldo': 1000}

    # Create tabs
    login_frame = ttk.Frame(notebook, width=400, height=280)
    register_frame = ttk.Frame(notebook, width=400, height=280)
    dashboard_frame = ttk.Frame(notebook, width=400, height=280)
    slot_machine_frame = ttk.Frame(notebook, width=400, height=280)
    bets_frame = ttk.Frame(notebook, width=400, height=280)
    transactions_frame = ttk.Frame(notebook, width=400, height=280)

    login_frame.pack(fill="both", expand=True)
    register_frame.pack(fill="both", expand=True)
    dashboard_frame.pack(fill="both", expand=True)
    slot_machine_frame.pack(fill="both", expand=True)
    bets_frame.pack(fill="both", expand=True)
    transactions_frame.pack(fill="both", expand=True)

    notebook.add(login_frame, text="Login")
    notebook.add(register_frame, text="Register")
    notebook.add(dashboard_frame, text="Dashboard")
    notebook.add(slot_machine_frame, text="Slot Machine")
    notebook.add(bets_frame, text="Bets")
    notebook.add(transactions_frame, text="Transactions")

    # Populate tabs
    LoginWindow(login_frame, db_placeholder, notebook)
    RegisterWindow(register_frame, db_placeholder)
    UserDashboard(dashboard_frame, db_placeholder, user_placeholder, notebook)
    SlotMachine(slot_machine_frame, db_placeholder, user_placeholder, notebook)
    BetsWindow(bets_frame, db_placeholder, user_placeholder, notebook)
    TransactionsWindow(transactions_frame, db_placeholder, user_placeholder, notebook)


    root.mainloop()


if __name__ == "__main__":
    main()
