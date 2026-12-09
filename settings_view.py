import tkinter as tk
from tkinter import ttk

def build_settings_view(parent, app):
    parent.columnconfigure(0, weight=1)
    parent.columnconfigure(1, weight=2)
    parent.rowconfigure(0, weight=1)