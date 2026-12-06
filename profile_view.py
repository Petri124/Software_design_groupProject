import tkinter as tk
from tkinter import ttk


def build_profile_view(parent, app):
    parent.columnconfigure(0, weight=1)
    parent.columnconfigure(1, weight=2)
    parent.rowconfigure(0, weight=1)

    profile_frame = ttk.Frame(parent, padding=10)
    profile_frame.grid(row=0, column=0, sticky="nsew")

    my_clubs_frame = ttk.Frame(parent, padding=10)
    my_clubs_frame.grid(row=0, column=1, sticky="nsew")
    my_clubs_frame.columnconfigure(0, weight=1)
    my_clubs_frame.rowconfigure(1, weight=1)

    profile_card = ttk.Frame(profile_frame, padding=15, borderwidth=2, relief="groove")
    profile_card.grid(row=0, column=0, sticky="nw")

    ttk.Label(profile_card, text="Profile", style="Title.TLabel", padding=10).grid(
        row=0, column=0, sticky="new"
    )
    ttk.Frame(profile_card, width=100, height=100, borderwidth=2, relief="sunken").grid(
        row=1, column=0, sticky="ew"
    )

    info_frame = ttk.Frame(profile_card, padding=10)
    info_frame.grid(row=2, column=0, sticky="nw")

    profile_name = ttk.Label(info_frame, text="Name here", padding=6)
    profile_name.grid(row=2, column=0, sticky="ew")
    edit_name_field = ttk.Entry(info_frame)
    edit_name_field.grid(row=2, column=0, sticky="ew")
    edit_name_field.grid_remove()
    edit_name_button = ttk.Button(info_frame, text="Edit")
    edit_name_button.grid(row=2, column=1, sticky="ew")

    profile_id = ttk.Label(info_frame, text="student Id", padding=6)
    profile_id.grid(row=3, column=0, sticky="ew")
    edit_id_field = ttk.Entry(info_frame)
    edit_id_field.grid(row=3, column=0, sticky="ew")
    edit_id_field.grid_remove()
    edit_id_button = ttk.Button(info_frame, text="Edit")
    edit_id_button.grid(row=3, column=1, sticky="ew")

    profile_bio = ttk.Label(info_frame, text="Bio here", padding=6)
    profile_bio.grid(row=4, column=0, sticky="ew")
    edit_bio_field = ttk.Entry(info_frame)
    edit_bio_field.grid(row=4, column=0, sticky="ew")
    edit_bio_field.grid_remove()
    edit_bio_button = ttk.Button(info_frame, text="Edit")
    edit_bio_button.grid(row=4, column=1, sticky="ew")

    ttk.Label(info_frame, text="Memberships", padding=5).grid(row=5, column=0, sticky="ew")

    memberships = ttk.Treeview(profile_frame, columns=("name", "host"), height=2, show="headings")
    memberships.heading("name", text="Name", anchor="w")
    memberships.heading("host", text="Host", anchor="w")
    memberships.column("name", width=100)
    memberships.column("host", width=100)
    memberships.grid(row=6, column=0)

    ttk.Label(my_clubs_frame, text="My Clubs", padding=5).grid(row=0, column=0, sticky="ew")
    clublist = ttk.Treeview(my_clubs_frame)
    clublist.grid(row=1, column=0, sticky="nsew")

    def edit_item(item, item_entry, button_val):
        if button_val.cget("text") == "Edit":
            item.grid_remove()
            item_entry.grid()
            item_entry.delete(0, tk.END)
            item_entry.insert(0, item.cget("text"))
            button_val.config(text="Save")
        else:
            item.config(text=item_entry.get())
            item.grid()
            item_entry.grid_remove()
            button_val.config(text="Edit")

    def handle_edit_name():
        edit_item(profile_name, edit_name_field, edit_name_button)

    def handle_edit_id():
        edit_item(profile_id, edit_id_field, edit_id_button)

    def handle_edit_bio():
        edit_item(profile_bio, edit_bio_field, edit_bio_button)

    def get_student_id():
        return profile_id.cget("text")

    edit_name_button.config(command=handle_edit_name)
    edit_id_button.config(command=handle_edit_id)
    edit_bio_button.config(command=handle_edit_bio)

    app["get_student_id"] = get_student_id