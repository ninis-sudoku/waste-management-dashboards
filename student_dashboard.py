"""Student dashboard UI."""
import tkinter as tk
from tkinter import messagebox

import charts
from data_cleaning import FLOOR_TO_MAIN_BIN, floor_of
from data_handler import history, main_bins, record

BG, GREEN = "#f3f4f6", "#14532d"


def card(parent, title, value):
    box = tk.Frame(parent, bg="white", padx=15, pady=8)
    tk.Label(box, text=title, bg="white", fg="#4b5563").pack()
    tk.Label(box, text=value, bg="white", font=("Arial", 18, "bold")).pack()
    box.pack(side="left", expand=True, fill="x", padx=5)


def button(parent, text, colour, command):
    tk.Button(parent, text=text, bg=colour, fg="white", pady=10, command=command).pack(
        side="left", expand=True, fill="x", padx=5)


def show_student_menu(root, bin_id, logout):
    for widget in root.winfo_children():
        widget.destroy()
    floor = floor_of(bin_id)
    num = FLOOR_TO_MAIN_BIN[floor]
    main_bin = main_bins[num]

    def report_full():
        if main_bin.fill_percentage >= 100:
            messagebox.showwarning("Report", "Main bin is full")
        else:
            messagebox.showinfo("Report", "You can empty small bin")

    def confirm_emptied():
        if main_bin.fill_percentage >= 100:
            messagebox.showwarning("Full", "Main bin is full")
            return
        if not messagebox.askyesno("Confirm", "Confirm small bin emptied?"):
            return
        main_bin.add_trash(5)
        try:
            record(main_bin, "emptied")
        except OSError as error:
            messagebox.showerror("Save failed", str(error))
        else:
            messagebox.showinfo("Updated", "Main bin fill percentage has been updated")
        show_student_menu(root, bin_id, logout)

    def view_status():
        messagebox.showinfo("Status", f"Main bin {num}: {main_bin.fill_percentage}% "
                            f"({main_bin.status})")

    tk.Label(root, text="Student Dashboard  |  Block A, KSJ", bg=GREEN, fg="white",
             font=("Arial", 18, "bold"), pady=12).pack(fill="x")
    cards = tk.Frame(root, bg=BG)
    cards.pack(fill="x", padx=10, pady=10)
    card(cards, "Your Small Bin ID", bin_id)
    card(cards, "Assigned Floor", f"Floor {floor}")
    card(cards, "Main Bin Number", f"Bin {num}")

    if main_bin.is_alert_triggered():
        tk.Label(root, text=f"Warning: the main bin is {main_bin.status.lower()}.",
                 bg="#fde68a", pady=6).pack(fill="x", padx=15)

    buttons = tk.Frame(root, bg=BG)
    buttons.pack(side="bottom", fill="x", padx=10, pady=10)
    button(buttons, "Report Small Bin Full", "#2563eb", report_full)
    button(buttons, "Confirm Small Bin Emptied", "#16a34a", confirm_emptied)
    button(buttons, "View Status", "#0f766e", view_status)
    button(buttons, "Logout", "#6b7280", logout)

    graphs = tk.Frame(root, bg=BG)
    graphs.pack(fill="both", expand=True, padx=10)
    charts.gauge(graphs, main_bin).pack(side="left", fill="both", expand=True, padx=5)
    charts.trend(graphs, history, [num]).pack(side="left", fill="both", expand=True, padx=5)
