import tkinter as tk
from _pyrepl.commands import refresh
from tkinter import ttk
from models import Club,StudentProfile, Current_User
from discover_view import build_discover_view

def build_notifications_view(parent, app):
    parent.columnconfigure(0, weight=1)
    parent.rowconfigure(0, weight=1)
    title_frame = ttk.Frame(parent)
    title_frame.pack(expand="yes", fill="x", anchor="nw")
    title=tk.Label(title_frame, text="Notifications")
    title.pack(side="left")
    refresh_button = ttk.Button(title_frame, text="Refresh")
    refresh_button.pack(side="right")

    content_frame = ttk.Frame(parent)
    content_frame.pack(expand="yes", fill="both", anchor="nw")

    def refresh_notifs():
        for widget in content_frame.winfo_children():
            widget.pack_forget()
        for membership in Current_User.memberships:
            for item in membership.notification_list:
                    notif_frame = ttk.Frame(content_frame, height=55, borderwidth=2, relief="solid")
                    notif_frame.pack(expand="yes", fill="x", anchor="nw")
                    notif_title = tk.Label(notif_frame, text=item.title)
                    notif_title.pack(side="left")
                    club_orgin = tk.Label(notif_frame, text=item.club)
                    club_orgin.pack(side="right")
    refresh_button.config(command=refresh_notifs)
