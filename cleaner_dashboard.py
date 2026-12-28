"""Cleaner dashboard UI."""
import tkinter as tk
from tkinter import messagebox, ttk

import analytics
import charts
from data_cleaning import FLOOR_TO_MAIN_BIN
from data_handler import history, main_bins, record
from student_dashboard import BG, GREEN, card


def show_cleaner_menu(root, logout):
    for widget in root.winfo_children():
        widget.destroy()
    alerts = analytics.alert_bins(main_bins)

    def confirm_collection(num):
        if not messagebox.askyesno("Confirm", f"Confirm collection of Bin {num}?"):
            return
        main_bins[num].empty_bin()
        try:
            record(main_bins[num], "collected")
        except OSError as error:
            messagebox.showerror("Save failed", str(error))
        else:
            messagebox.showinfo("Collected", "The main bin has been emptied")
        show_cleaner_menu(root, logout)

    tk.Label(root, text="Cleaner Dashboard  |  Block A, KSJ", bg=GREEN, fg="white",
             font=("Arial", 18, "bold"), pady=8).pack(fill="x")
    cards = tk.Frame(root, bg=BG)
    cards.pack(fill="x", padx=10, pady=6)
    card(cards, "Total Main Bins", len(main_bins))
    card(cards, "Average Capacity", f"{analytics.average_fill(main_bins):.0f}%")
    card(cards, "Bins Near Full (70%+)", len(alerts))
    card(cards, "Collections This Week", analytics.collections_this_week(history))

    message = "Pickup alert: " + ", ".join(
        f"Bin {b.main_bin_num} ({b.fill_percentage}%)" for b in alerts
    ) if alerts else "All bins are normal."
    tk.Label(root, text=message, bg="#fecaca" if alerts else "#bbf7d0",
             pady=5, font=("Arial", 11, "bold")).pack(fill="x", padx=15)

    buttons = tk.Frame(root, bg=BG)
    buttons.pack(side="bottom", fill="x", padx=10, pady=8)
    for num in main_bins:
        tk.Button(buttons, text=f"Collect Bin {num}", bg="#16a34a", fg="white", pady=6,
                  command=lambda n=num: confirm_collection(n)).pack(
            side="left", expand=True, fill="x", padx=4)
    tk.Button(buttons, text="Logout", pady=6, command=logout).pack(side="left", padx=4)

    columns = ("Floors", "Main Bin", "Fill %", "Status", "Last Updated")
    table = ttk.Treeview(root, columns=columns, show="headings", height=4)
    for column in columns:
        table.heading(column, text=column)
        table.column(column, anchor="center", width=120)
    table.tag_configure("alert", background="#fee2e2")
    for num, b in main_bins.items():
        floors = ", ".join(str(f) for f, n in FLOOR_TO_MAIN_BIN.items() if n == num)
        table.insert("", "end", tags=("alert",) if b.is_alert_triggered() else (),
                     values=(floors, f"Bin {num}", f"{b.fill_percentage}%",
                             b.status, b.updated))
    table.pack(side="bottom", fill="x", padx=15)

    graphs = tk.Frame(root, bg=BG)
    graphs.pack(fill="both", expand=True, padx=10, pady=6)
    charts.distribution(graphs, main_bins).pack(side="left", fill="both", expand=True)
    charts.trend(graphs, history, list(main_bins)).pack(side="left", fill="both", expand=True)
