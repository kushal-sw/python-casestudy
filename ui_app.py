import tkinter as tk
from tkinter import messagebox
from email_validator import EmailValidator, ADMIN_PASSWORD
root = tk.Tk()
root.title("User Registration System")
root.geometry("400x300")

validator = EmailValidator()
def main_menu():
    clear_window()

    tk.Label(root, text="User Registration System", font=("Arial", 16)).pack(pady=20)

    tk.Button(root, text="Register User", width=20, command=register_screen).pack(pady=5)
    tk.Button(root, text="Admin Login", width=20, command=admin_login_screen).pack(pady=5)
    tk.Button(root, text="Exit", width=20, command=root.quit).pack(pady=5)

def register_screen():
    clear_window()

    tk.Label(root, text="Register User", font=("Arial", 14)).pack(pady=10)

    email_entry = tk.Entry(root, width=30)
    email_entry.pack(pady=5)

    def register():
        email = email_entry.get()
        result = validator.register_email(email)
        messagebox.showinfo("Result", result)

    tk.Button(root, text="Register", command=register).pack(pady=10)
    tk.Button(root, text="Back", command=main_menu).pack()

def admin_login_screen():
    clear_window()

    tk.Label(root, text="Admin Login", font=("Arial", 14)).pack(pady=10)

    password_entry = tk.Entry(root, width=30, show="*")
    password_entry.pack(pady=5)

    def login():
        if password_entry.get() == ADMIN_PASSWORD:
            admin_dashboard()
        else:
            messagebox.showerror("Access Denied", "Incorrect admin password")

    tk.Button(root, text="Login", command=login).pack(pady=10)
    tk.Button(root, text="Back", command=main_menu).pack()


def admin_dashboard():
    clear_window()

    tk.Label(root, text="Admin Dashboard", font=("Arial", 14)).pack(pady=10)

    tk.Label(root, text=f"Total Registered Users: {len(validator.registered_emails)}").pack(pady=5)

    domain_count = {}
    for email in validator.registered_emails:
        domain = email.split("@")[1]
        domain_count[domain] = domain_count.get(domain, 0) + 1

    tk.Label(root, text="Registrations by Domain", font=("Arial", 12)).pack(pady=5)
    for domain, count in domain_count.items():
        tk.Label(root, text=f"{domain}: {count}").pack()

    tk.Button(root, text="Back", command=main_menu).pack(pady=15)


def clear_window():
    for widget in root.winfo_children():
        widget.destroy()

main_menu()
root.mainloop()