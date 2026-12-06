import tkinter as tk
from tkinter import messagebox, ttk
from models import CATEGORIES, CLUBS, Club


def build_club_details_view(parent, app):
    parent.columnconfigure(0, weight=1)
    detail_title_lbl = ttk.Label(parent, text="", style="Title.TLabel")
    detail_title_lbl.grid(row=0, column=0, sticky="w")
    detail_info_lbl = ttk.Label(parent, text="")
    detail_info_lbl.grid(row=1, column=0, sticky="w", pady=(4, 12))

    def close_club_details():
        app["notebook"].select(app["discover_tab"])
        app["notebook"].tab(parent, state="hidden")

    def open_club_details(club, join=False):
        if join and not club.joined:
            club.joined = True
            club.members += 1
            app["render_discover_cards"]()

        status = "Joined" if club.joined else "Not joined"
        detail_title_lbl.config(text=club.name)
        detail_info_lbl.config(
            text=f"{club.category} · {club.room} · {club.members} members · {status}\n{club.description}"
        )
        app["notebook"].tab(parent, state="normal")
        app["notebook"].select(parent)

    back_btn = ttk.Button(parent, text="← Back to Discover", command=close_club_details)
    back_btn.grid(row=2, column=0, sticky="w")

    app["open_club_details"] = open_club_details


def build_create_club_view(parent, app):
    parent.columnconfigure(0, weight=1)

    ttk.Label(parent, text="Create or edit your club", style="Title.TLabel").grid(
        row=0, column=0, sticky="w"
    )
    ttk.Label(parent, text="Verified students only. Fields can be changed later.").grid(
        row=1, column=0, sticky="w", pady=(2, 12)
    )

    form_frame = ttk.Frame(parent)
    form_frame.grid(row=2, column=0, sticky="ew")
    form_frame.columnconfigure(0, weight=1)

    ttk.Label(form_frame, text="Club name").grid(row=0, column=0, sticky="w")
    club_name_entry = ttk.Entry(form_frame)
    club_name_entry.grid(row=1, column=0, sticky="ew", pady=(2, 8))

    ttk.Label(form_frame, text="Category").grid(row=2, column=0, sticky="w")
    category_options = [c for c in CATEGORIES if c != "All"]
    club_category_box = ttk.Combobox(form_frame, values=category_options, state="readonly")
    club_category_box.set(category_options[0])
    club_category_box.grid(row=3, column=0, sticky="ew", pady=(2, 8))

    ttk.Label(form_frame, text="Description").grid(row=4, column=0, sticky="w")
    club_desc_text = tk.Text(form_frame, height=4)
    club_desc_text.grid(row=5, column=0, sticky="ew", pady=(2, 8))

    ttk.Label(form_frame, text="Room").grid(row=6, column=0, sticky="w")
    club_room_entry = ttk.Entry(form_frame)
    club_room_entry.grid(row=7, column=0, sticky="ew", pady=(2, 8))

    ttk.Label(form_frame, text="External contact link").grid(row=8, column=0, sticky="w")
    club_link_entry = ttk.Entry(form_frame)
    club_link_entry.insert(0, "https://")
    club_link_entry.grid(row=9, column=0, sticky="ew", pady=(2, 12))

    def clear_form():
        club_name_entry.delete(0, tk.END)
        club_category_box.set(category_options[0])
        club_desc_text.delete("1.0", tk.END)
        club_room_entry.delete(0, tk.END)
        club_link_entry.delete(0, tk.END)
        club_link_entry.insert(0, "https://")

    def open_create_club():
        clear_form()
        app["notebook"].tab(parent, state="normal")
        app["notebook"].select(parent)

    def cancel_create_club():
        app["notebook"].select(app["discover_tab"])
        app["notebook"].tab(parent, state="hidden")

    def save_new_club():
        name = club_name_entry.get().strip()
        if not name:
            messagebox.showwarning("Missing Club Name", "Please enter a club name before saving.")
            return

        new_club = Club(
            club_id=name.lower().replace(" ", "_") + f"_{len(CLUBS) + 1}",
            name=name,
            category=club_category_box.get() or "Academic",
            room=club_room_entry.get().strip() or "TBD",
            description=club_desc_text.get("1.0", tk.END).strip(),
            contact_link=club_link_entry.get().strip(),
            creator_id=app["get_student_id"](),
            members=1,
            joined=True,
        )
        CLUBS.append(new_club)
        app["render_discover_cards"]()
        if "render_map_room_list" in app:
            app["render_map_room_list"]()
        messagebox.showinfo("Club Created", f'"{new_club.name}" has been added to Discover.')
        cancel_create_club()

    form_actions = ttk.Frame(parent)
    form_actions.grid(row=3, column=0, sticky="w")
    ttk.Button(form_actions, text="Save club", command=save_new_club).pack(side="left", padx=(0, 8))
    ttk.Button(form_actions, text="Cancel", command=cancel_create_club).pack(side="left")

    app["open_create_club"] = open_create_club