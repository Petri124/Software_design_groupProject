import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from models import CATEGORIES, CLUBS, Club, MediaAsset, validate_media_asset


def build_create_club_view(parent, app):
    parent.columnconfigure(0, weight=1)
    parent.rowconfigure(0, weight=1)

    form_frame = ttk.Frame(parent, padding=14)
    form_frame.grid(row=0, column=0, sticky="nsew")
    form_frame.columnconfigure(1, weight=1)

    title_label = ttk.Label(form_frame, text="Create a New Club", style="Title.TLabel")
    title_label.grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 10))

    # basic club fields
    ttk.Label(form_frame, text="Club Name *").grid(row=1, column=0, sticky="w", pady=4)
    name_var = tk.StringVar()
    ttk.Entry(form_frame, textvariable=name_var).grid(row=1, column=1, sticky="ew", pady=4)

    ttk.Label(form_frame, text="Category *").grid(row=2, column=0, sticky="w", pady=4)
    category_choices = [c for c in CATEGORIES if c != "All"]
    category_var = tk.StringVar(value=category_choices[0] if category_choices else "Academic")
    ttk.Combobox(form_frame, textvariable=category_var, values=category_choices, state="readonly").grid(row=2, column=1, sticky="ew", pady=4)

    ttk.Label(form_frame, text="Room / Location *").grid(row=3, column=0, sticky="w", pady=4)
    room_var = tk.StringVar()
    ttk.Entry(form_frame, textvariable=room_var).grid(row=3, column=1, sticky="ew", pady=4)

    ttk.Label(form_frame, text="Contact Link").grid(row=4, column=0, sticky="w", pady=4)
    contact_var = tk.StringVar()
    ttk.Entry(form_frame, textvariable=contact_var).grid(row=4, column=1, sticky="ew", pady=4)

    ttk.Label(form_frame, text="Description").grid(row=5, column=0, sticky="nw", pady=4)
    description_text = tk.Text(form_frame, height=4, width=40)
    description_text.grid(row=5, column=1, sticky="ew", pady=4)

    # draft media assets
    ttk.Label(form_frame, text="Media Assets").grid(row=6, column=0, sticky="nw", pady=(8, 4))
    media_section = ttk.Frame(form_frame)
    media_section.grid(row=6, column=1, sticky="ew", pady=(8, 4))
    media_section.columnconfigure(0, weight=1)

    media_controls = ttk.Frame(media_section)
    media_controls.grid(row=0, column=0, sticky="ew", pady=(0, 6))

    media_listbox = tk.Listbox(media_section, height=4)
    media_listbox.grid(row=1, column=0, sticky="ew")

    state = {
        "editing_club": None,
        "draft_assets": [],
        "asset_counter": 1,
    }

    def render_draft_assets():
        # refresh listbox with currently staged media assets
        media_listbox.delete(0, tk.END)
        for asset in state["draft_assets"]:
            size_note = f" ({asset.size_kb} KB)" if asset.size_kb > 0 else ""
            entry_text = f"[{asset.kind.upper()}] {asset.filename}{size_note}"
            media_listbox.insert(tk.END, entry_text)

    def handle_attach_media():
        # pick a file, validate it, and add it to draft_assets
        file_path = filedialog.askopenfilename(
            title="Select Club Media Asset",
            filetypes=[
                ("Supported Media & Docs", "*.png *.gif *.jpg *.jpeg *.mp4 *.mov *.pdf"),
                ("Images", "*.png *.gif *.jpg *.jpeg"),
                ("Videos", "*.mp4 *.mov"),
                ("PDF Documents", "*.pdf"),
                ("All Files", "*.*"),
            ],
        )
        if not file_path:
            return

        is_valid, message, size_kb, kind = validate_media_asset(file_path)
        if not is_valid:
            messagebox.showwarning("Invalid Media Asset", message)
            return

        state["asset_counter"] += 1
        new_asset = MediaAsset(
            asset_id=f"asset_{state['asset_counter']}",
            filename=os.path.basename(file_path),
            uploaded_label="Attached in form",
            kind=kind,
            file_path=file_path,
            size_kb=size_kb,
        )
        state["draft_assets"].append(new_asset)
        render_draft_assets()

    def handle_remove_media():
        # remove selected draft asset after user confirmation
        selection = media_listbox.curselection()
        if not selection:
            messagebox.showwarning("No Asset Selected", "Select a media item to remove.")
            return

        idx = selection[0]
        if idx < 0 or idx >= len(state["draft_assets"]):
            return

        asset = state["draft_assets"][idx]
        confirmed = messagebox.askyesno("Confirm Delete", f"Remove '{asset.filename}' from this club?")
        if not confirmed:
            return

        state["draft_assets"].pop(idx)
        render_draft_assets()

    ttk.Button(media_controls, text="Attach Media", command=handle_attach_media).pack(side="left", padx=(0, 6))
    ttk.Button(media_controls, text="Remove Selected", command=handle_remove_media).pack(side="left")

    button_row = ttk.Frame(form_frame)
    button_row.grid(row=7, column=0, columnspan=2, sticky="e", pady=(12, 0))

    def handle_cancel():
        # confirm discarding changes before returning to Discover
        if state["editing_club"] is None:
            prompt_title = "Cancel Create Club"
            prompt_body = "Discard this new club and return to Discover?"
        else:
            prompt_title = "Cancel Edit Club"
            prompt_body = f"Discard unsaved changes to {state['editing_club'].name}?"

        confirmed = messagebox.askyesno(prompt_title, prompt_body)
        if not confirmed:
            return

        notebook = app.get("notebook")
        discover_tab = app.get("discover_tab")
        if notebook is not None and discover_tab is not None:
            notebook.select(discover_tab)

    def handle_save_club():
        # validate required fields and create or update the club in CLUBS
        club_name = name_var.get().strip()
        category = category_var.get().strip()
        room = room_var.get().strip()
        contact = contact_var.get().strip()
        description = description_text.get("1.0", tk.END).strip()

        if not club_name:
            messagebox.showwarning("Missing Information", "Please enter a club name.")
            return
        if not category:
            messagebox.showwarning("Missing Information", "Please select a category.")
            return
        if not room:
            messagebox.showwarning("Missing Information", "Please enter a room or location.")
            return


        editing_club = state["editing_club"]
        if editing_club is None:
            slug_base = "".join(ch.lower() if ch.isalnum() else "_" for ch in club_name).strip("_")
            club_id = f"{slug_base or 'club'}_{len(CLUBS) + 1}"
            new_club = Club(
                club_id=club_id,
                name=club_name,
                category=category,
                room=room,
                description=description,
                contact_link=contact,
                assets=list(state["draft_assets"]),
            )
            CLUBS.append(new_club)
            target_club = new_club
        else:
            editing_club.name = club_name
            editing_club.category = category
            editing_club.room = room
            editing_club.description = description
            editing_club.contact_link = contact
            editing_club.assets = list(state["draft_assets"])
            target_club = editing_club

        # refresh other views and open the saved club's details page
        refresh_discover = app.get("refresh_discover")
        if callable(refresh_discover):
            refresh_discover()

        refresh_map = app.get("render_map_room_list")
        if callable(refresh_map):
            refresh_map()

        open_details = app.get("open_club_details")
        if callable(open_details):
            open_details(target_club)
        else:
            handle_cancel()

    ttk.Button(button_row, text="Cancel", command=handle_cancel).pack(side="left", padx=(0, 8))
    ttk.Button(button_row, text="Save Club", command=handle_save_club).pack(side="left")

    def open_create_club(club_to_edit=None):
        # reset or prefill form fields for creating a new club or editing an existing one
        state["editing_club"] = club_to_edit
        if club_to_edit is None:
            title_label.config(text="Create a New Club")
            name_var.set("")
            category_var.set(category_choices[0] if category_choices else "Academic")
            room_var.set("")
            contact_var.set("")
            description_text.delete("1.0", tk.END)
            state["draft_assets"] = []
        else:
            title_label.config(text=f"Edit Club · {club_to_edit.name}")
            name_var.set(club_to_edit.name)
            category_var.set(club_to_edit.category)
            room_var.set(club_to_edit.room)
            contact_var.set(club_to_edit.contact_link)
            description_text.delete("1.0", tk.END)
            description_text.insert("1.0", club_to_edit.description)
            state["draft_assets"] = list(club_to_edit.assets)

        render_draft_assets()
        
        # enable and switch to the create/edit club tab
        notebook = app.get("notebook")
        create_tab = app.get("create_edit_club_tab")
        if notebook is not None and create_tab is not None:
            notebook.tab(create_tab, state="normal")
            notebook.select(create_tab)

    app["open_create_club"] = open_create_club