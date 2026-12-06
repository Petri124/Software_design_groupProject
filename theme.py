from tkinter import ttk


def apply_theme(root):
    style = ttk.Style(root)
    style.theme_use("clam")
    style.configure("TFrame", padding=4)
    style.configure("TLabel", font=("Arial", 10))
    style.configure("Title.TLabel", font=("Arial", 16, "bold"))
    style.configure("CardTitle.TLabel", font=("Arial", 11, "bold"))
    style.configure("TButton", font=("Arial", 10), padding=5)