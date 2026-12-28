"""The only file we run."""
import tkinter as tk
from tkinter import messagebox

from cleaner_dashboard import show_cleaner_menu
from data_cleaning import REGISTERED_BIN_IDS, REGISTERED_EMPLOYEE_IDS, is_valid_id
from data_handler import load_data
from student_dashboard import BG, GREEN, show_student_menu


def clear_window():
    for widget in root.winfo_children():
        widget.destroy()


def show_role_screen():
    clear_window()
    tk.Label(root, text="Welcome to Smart Bin Dashboard", bg=BG, fg=GREEN,
             font=("Arial", 22, "bold")).pack(pady=(150, 30))
    for role in ("Student", "Cleaner"):
        tk.Button(root, text=role, width=20, pady=10, bg=GREEN, fg="white",
                  command=lambda r=role: show_login_screen(r)).pack(pady=8)
    tk.Button(root, text="Exit", width=20, command=root.destroy).pack(pady=8)


def show_login_screen(role):
    clear_window()
    attempts = 0
    prompt = "Enter small bin ID" if role == "Student" else "Enter employee ID"
    tk.Label(root, text=prompt, bg=BG, font=("Arial", 16)).pack(pady=(180, 10))
    entry = tk.Entry(root, font=("Arial", 14), justify="center")
    entry.pack()
    entry.focus()

    def verify_id(event=None):
        nonlocal attempts
        ids = REGISTERED_BIN_IDS if role == "Student" else REGISTERED_EMPLOYEE_IDS
        if is_valid_id(entry.get(), ids):
            if role == "Student":
                show_student_menu(root, int(entry.get()), show_role_screen)
            else:
                show_cleaner_menu(root, show_role_screen)
            return
        attempts += 1
        if attempts >= 3:
            messagebox.showerror("Login", "Access Denied")
            root.destroy()
            return
        messagebox.showwarning("Login", f"Invalid ID. {3 - attempts} attempt(s) left.")
        entry.delete(0, "end")

    entry.bind("<Return>", verify_id)
    tk.Button(root, text="Login", width=15, command=verify_id).pack(pady=10)
    tk.Button(root, text="Back", width=15, command=show_role_screen).pack()


root = tk.Tk()
root.title("Waste Management System")
root.geometry("1000x680")
root.configure(bg=BG)
warning = load_data()
show_role_screen()
if warning:
    messagebox.showwarning("Data", warning)
root.mainloop()
