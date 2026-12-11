import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from models import CATEGORIES, CLUBS, Club, MediaAsset, validate_media_asset, StudentProfile, Current_User, ClubMember




def build_create_club_view(parent, app):
    parent.columnconfigure(0, weight=1)
    parent.rowconfigure(0, weight=1)

    form_frame = ttk.Frame(parent, padding=14)
    form_frame.grid(row=0, column=0, sticky="nsew")
    form_frame.columnconfigure(1, weight=1)

    title_label = ttk.Label(form_frame, text="Create a New Club", style="Title.TLabel")
    title_label.grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 10))

    ttk.Label(form_frame, text="Club Name *").grid(row=1, column=0, sticky="w", pady=4)
    name_var = tk.StringVar()
    ttk.Entry(form_frame, textvariable=name_var).grid(row=1, column=1, sticky="ew", pady=4)

    ttk.Label(form_frame, text="Category *").grid(row=2, column=0, sticky="w", pady=4)
    category_choices = [c for c in CATEGORIES if c != "All"]
    category_var = tk.StringVar(value=category_choices[0] if category_choices else "Academic")
    ttk.Combobox(
        form_frame,
        textvariable=category_var,
        values=category_choices,
        state="readonly",
    ).grid(row=2, column=1, sticky="ew", pady=4)

    ttk.Label(form_frame, text="Room / Location *").grid(row=3, column=0, sticky="w", pady=4)
    room_var = tk.StringVar()
    ttk.Entry(form_frame, textvariable=room_var).grid(row=3, column=1, sticky="ew", pady=4)

    ttk.Label(form_frame, text="Contact Link").grid(row=4, column=0, sticky="w", pady=4)
    contact_var = tk.StringVar()
    ttk.Entry(form_frame, textvariable=contact_var).grid(row=4, column=1, sticky="ew", pady=4)

    ttk.Label(form_frame, text="Description").grid(row=5, column=0, sticky="nw", pady=4)
    description_text = tk.Text(form_frame, height=4, width=40)
    description_text.grid(row=5, column=1, sticky="ew", pady=4)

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
        media_listbox.delete(0, tk.END)
        for asset in state["draft_assets"]:
            size_note = f" ({asset.size_kb} KB)" if asset.size_kb > 0 else ""
            entry_text = f"[{asset.kind.upper()}] {asset.filename}{size_note}"
            media_listbox.insert(tk.END, entry_text)

    def handle_attach_media():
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
        selection = media_listbox.curselection()
        if not selection:
            messagebox.showwarning("No Asset Selected", "Select a media item to remove.")
            return

        idx = selection[0]
        if 0 <= idx < len(state["draft_assets"]):
            state["draft_assets"].pop(idx)
            render_draft_assets()

    ttk.Button(media_controls, text="Attach Media", command=handle_attach_media).pack(
        side="left", padx=(0, 6)
    )
    ttk.Button(media_controls, text="Remove Selected", command=handle_remove_media).pack(
        side="left"
    )

    button_row = ttk.Frame(form_frame)
    button_row.grid(row=7, column=0, columnspan=2, sticky="e", pady=(12, 0))

    def handle_cancel():
        notebook = app.get("notebook")
        discover_tab = app.get("discover_tab")
        if notebook is not None and discover_tab is not None:
            notebook.select(discover_tab)

    def handle_save_club():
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

        first_photo = ""
        for asset in state["draft_assets"]:
            if asset.kind == "photo" and asset.file_path:
                first_photo = asset.file_path
                break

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
                photo_path=first_photo,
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
            if first_photo:
                editing_club.photo_path = first_photo
            target_club = editing_club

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

        notebook = app.get("notebook")
        create_tab = app.get("create_edit_club_tab")
        if notebook is not None and create_tab is not None:
            notebook.tab(create_tab, state="normal")
            notebook.select(create_tab)

    app["open_create_club"] = open_create_club


def build_club_details_view(parent, app):
    parent.columnconfigure(0, weight=1)
    parent.rowconfigure(0, weight=1)

    details_frame = ttk.Frame(parent, padding=14)
    details_frame.grid(row=0, column=0, sticky="nsew")
    details_frame.columnconfigure(0, weight=3)
    details_frame.columnconfigure(1, weight=2)
    details_frame.rowconfigure(3, weight=1)

    top_bar = ttk.Frame(details_frame)
    top_bar.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 6))
    top_bar.columnconfigure(0, weight=1)

    club_title_label = ttk.Label(top_bar, text="Club Details", style="Title.TLabel")
    club_title_label.grid(row=0, column=0, sticky="w")

    meta_label = ttk.Label(details_frame, text="")
    meta_label.grid(row=1, column=0, columnspan=2, sticky="w", pady=(0, 4))

    description_label = ttk.Label(details_frame, text="", wraplength=760)
    description_label.grid(row=2, column=0, columnspan=2, sticky="w", pady=(0, 12))

    # Left column: Latest update + Past updates + Club Media Assets list
    left_col = ttk.Frame(details_frame)
    left_col.grid(row=3, column=0, sticky="nsew", padx=(0, 12))
    left_col.columnconfigure(0, weight=1)
    left_col.rowconfigure(2, weight=1)

    latest_box = ttk.LabelFrame(left_col, text="Latest update", padding=10)
    latest_box.grid(row=0, column=0, sticky="ew", pady=(0, 10))
    latest_box.columnconfigure(0, weight=1)

    latest_title_label = ttk.Label(latest_box, text="No updates yet", style="CardTitle.TLabel")
    latest_title_label.grid(row=0, column=0, sticky="w")

    latest_meta_label = ttk.Label(latest_box, text="")
    latest_meta_label.grid(row=1, column=0, sticky="w", pady=(2, 4))

    latest_body_label = ttk.Label(
        latest_box,
        text="Leaders can post updates and events from the Manage page.",
        wraplength=480,
    )
    latest_body_label.grid(row=2, column=0, sticky="w")

    latest_media_canvas = tk.Canvas(
        latest_box,
        height=105,
        background="#f3f4f6",
        highlightthickness=1,
        highlightbackground="#d1d5db",
    )
    latest_media_canvas.grid(row=3, column=0, sticky="ew", pady=(8, 0))
    latest_media_canvas.grid_remove()

    past_updates_box = ttk.LabelFrame(left_col, text="Past updates", padding=10)
    past_updates_box.grid(row=1, column=0, sticky="ew", pady=(0, 10))
    past_updates_box.columnconfigure(0, weight=1)

    past_updates_frame = ttk.Frame(past_updates_box)
    past_updates_frame.grid(row=0, column=0, sticky="ew")
    past_updates_frame.columnconfigure(0, weight=1)

    assets_frame = ttk.LabelFrame(left_col, text="Club Media Assets", padding=8)
    assets_frame.grid(row=2, column=0, sticky="nsew")
    assets_frame.columnconfigure(0, weight=1)
    assets_frame.rowconfigure(0, weight=1)

    assets_listbox = tk.Listbox(assets_frame, height=4)
    assets_listbox.grid(row=0, column=0, sticky="nsew")

    # Right column: Upcoming events + Members + Contact
    right_col = ttk.Frame(details_frame)
    right_col.grid(row=3, column=1, sticky="nsew")
    right_col.columnconfigure(0, weight=1)

    events_box = ttk.LabelFrame(right_col, text="Upcoming events", padding=10)
    events_box.grid(row=0, column=0, sticky="ew", pady=(0, 10))
    events_box.columnconfigure(0, weight=1)

    events_list_frame = ttk.Frame(events_box)
    events_list_frame.grid(row=0, column=0, sticky="ew")
    events_list_frame.columnconfigure(0, weight=1)

    members_box = ttk.LabelFrame(right_col, text="Members", padding=10)
    members_box.grid(row=1, column=0, sticky="ew", pady=(0, 10))
    members_box.columnconfigure(0, weight=1)

    members_summary_label = ttk.Label(members_box, text="", wraplength=280)
    members_summary_label.grid(row=0, column=0, sticky="w")

    contact_box = ttk.LabelFrame(right_col, text="Contact (external links)", padding=10)
    contact_box.grid(row=2, column=0, sticky="ew")
    contact_box.columnconfigure(0, weight=1)

    contact_label = ttk.Label(contact_box, text="", wraplength=280)
    contact_label.grid(row=0, column=0, sticky="w")

    state = {
        "current_club": None,
        "photo_refs": [],
    }

    def find_asset_for_post(club, post):
        if post is None or club is None:
            return None
        if post.file_path:
            for asset in club.assets:
                if asset.file_path == post.file_path:
                    return asset
        if post.attachment:
            for asset in club.assets:
                if asset.filename == post.attachment:
                    return asset
        return None

    def render_post_media(canvas, post, club):
        canvas.delete("all")
        asset = find_asset_for_post(club, post)
        file_path = post.file_path if post and post.file_path else (
            asset.file_path if asset is not None else ""
        )
        label = post.attachment if post and post.attachment else (
            asset.filename if asset is not None else ""
        )
        kind = asset.kind if asset is not None else ""

        if not label and not file_path:
            canvas.grid_remove()
            return

        canvas.grid()
        canvas.update_idletasks()
        width = max(canvas.winfo_width(), 260)
        height = max(canvas.winfo_height(), 95)

        ext = os.path.splitext(file_path)[1].lower() if file_path else ""
        if (
            (kind == "photo" or ext in {".png", ".gif"})
            and file_path
            and os.path.exists(file_path)
            and ext in {".png", ".gif"}
        ):
            try:
                img = tk.PhotoImage(file=file_path)
                while img.width() > 180 or img.height() > 80:
                    img = img.subsample(2, 2)
                state["photo_refs"].append(img)
                canvas.create_image(width / 2, height / 2, image=img, anchor="center")
                return
            except tk.TclError:
                pass

        kind_tag = f"[{kind.upper()}] " if kind else ""
        canvas.create_text(
            width / 2,
            height / 2,
            text=f"{kind_tag}{label}",
            fill="#1f2937",
        )

    def render_posts_and_events(club):
        state["photo_refs"].clear()
        latest_media_canvas.delete("all")
        latest_media_canvas.grid_remove()

        for child in past_updates_frame.winfo_children():
            child.destroy()
        for child in events_list_frame.winfo_children():
            child.destroy()

        if not club.posts:
            latest_title_label.config(text="No updates posted yet")
            latest_meta_label.config(text="")
            latest_body_label.config(
                text="Leaders can post an update or event from Manage."
            )
            ttk.Label(past_updates_frame, text="No past updates.").grid(
                row=0, column=0, sticky="w"
            )
            ttk.Label(events_list_frame, text="No upcoming events scheduled.").grid(
                row=0, column=0, sticky="w"
            )
            return

        newest = club.posts[0]
        latest_title_label.config(text=newest.title)
        meta_parts = []
        if newest.date_time:
            meta_parts.append(newest.date_time)
        if newest.room:
            meta_parts.append(newest.room)
        if newest.attachment:
            meta_parts.append(f"Attachment: {newest.attachment}")
        latest_meta_label.config(text=" · ".join(meta_parts))
        latest_body_label.config(text=newest.details)
        render_post_media(latest_media_canvas, newest, club)

        older_posts = club.posts[1:]
        if not older_posts:
            ttk.Label(past_updates_frame, text="No earlier updates yet.").grid(
                row=0, column=0, sticky="w"
            )
        else:
            for idx, post in enumerate(older_posts):
                card = ttk.Frame(
                    past_updates_frame, padding=8, borderwidth=1, relief="groove"
                )
                card.grid(row=idx, column=0, sticky="ew", pady=(0, 6))
                card.columnconfigure(0, weight=1)

                header_parts = [post.title]
                if post.date_time:
                    header_parts.append(post.date_time)
                ttk.Label(
                    card, text=" · ".join(header_parts), style="CardTitle.TLabel"
                ).grid(row=0, column=0, sticky="w")
                ttk.Label(card, text=post.details, wraplength=460).grid(
                    row=1, column=0, sticky="w", pady=(2, 0)
                )
                if post.attachment:
                    ttk.Label(card, text=f"Attachment: {post.attachment}").grid(
                        row=2, column=0, sticky="w", pady=(2, 4)
                    )
                    post_canvas = tk.Canvas(
                        card,
                        height=85,
                        background="#f3f4f6",
                        highlightthickness=1,
                        highlightbackground="#d1d5db",
                    )
                    post_canvas.grid(row=3, column=0, sticky="ew", pady=(4, 0))
                    render_post_media(post_canvas, post, club)

        scheduled = [p for p in club.posts if p.date_time.strip()]
        if not scheduled:
            ttk.Label(events_list_frame, text="No upcoming events scheduled.").grid(
                row=0, column=0, sticky="w"
            )
        else:
            for idx, ev in enumerate(scheduled):
                ev_row = ttk.Frame(events_list_frame)
                ev_row.grid(row=idx, column=0, sticky="ew", pady=(0, 6))
                ev_row.columnconfigure(0, weight=1)

                ttk.Label(ev_row, text=ev.title, style="CardTitle.TLabel").grid(
                    row=0, column=0, sticky="w"
                )
                sub = f"{ev.date_time} · {ev.room}" if ev.room else ev.date_time
                ttk.Label(ev_row, text=sub).grid(row=1, column=0, sticky="w")

    def handle_back_to_discover():
        notebook = app.get("notebook")
        discover_tab = app.get("discover_tab")
        if notebook is not None and discover_tab is not None:
            notebook.select(discover_tab)

    def handle_manage_club():
        club = state["current_club"]
        open_manage = app.get("open_manage_club")
        if club is not None and callable(open_manage):
            open_manage(club)

    def handle_join_toggle():
        club = state["current_club"]
        if club is None:
            return
        club.joined = not club.joined
        if club.joined:
            new_membership = ClubMember(f"m{club.members+1}", Current_User.username, club.name,[])
            Current_User.add_membership(new_membership)
            club.member_list.append(new_membership)
            club.members += 1
        else:

            club.members = max(0, club.members - 1)
        join_button.config(text="Leave Club" if club.joined else "Join Club")
        member_status = "You are a member" if club.joined else "Not a member"
        meta_label.config(
            text=f"{club.category} · {club.room} · {club.members} members · {member_status}"
        )

        refresh_discover = app.get("refresh_discover")
        if callable(refresh_discover):
            refresh_discover()

    ttk.Button(top_bar, text="Back to Discover", command=handle_back_to_discover).grid(
        row=0, column=1, padx=(0, 6)
    )
    ttk.Button(top_bar, text="Manage (leaders)", command=handle_manage_club).grid(
        row=0, column=2, padx=(0, 6)
    )
    join_button = ttk.Button(top_bar, text="Join Club", command=handle_join_toggle)
    join_button.grid(row=0, column=3)


    def open_club_details(club, join=False):
        if join and not club.joined:
            club.joined = True
            new_membership = ClubMember(f"m{club.members + 1}", Current_User.username, club.name,[])
            Current_User.add_membership(new_membership)
            club.member_list.append(new_membership)
            club.members += 1
            refresh_discover = app.get("refresh_discover")
            if callable(refresh_discover):
                refresh_discover()

        state["current_club"] = club
        club_title_label.config(text=club.name)
        member_status = "You are a member" if club.joined else "Not a member"
        meta_label.config(
            text=f"{club.category} · {club.room} · {club.members} members · {member_status}"
        )
        description_label.config(
            text=club.description or "No club description provided yet."
        )
        join_button.config(text="Leave Club" if club.joined else "Join Club")

        render_posts_and_events(club)

        if club.member_list:
            names = [f"{m.name} ({m.role})" for m in club.member_list[:4]]
            members_summary_label.config(text="\n".join(names))
        else:
            members_summary_label.config(text=f"{club.members} active members")

        contact_label.config(
            text=club.contact_link or "No external contact links listed."
        )

        assets_listbox.delete(0, tk.END)
        for asset in club.assets:
            size_note = f" ({asset.size_kb} KB)" if asset.size_kb > 0 else ""
            assets_listbox.insert(
                tk.END,
                f"[{asset.kind.upper()}] {asset.filename}{size_note} — {asset.uploaded_label}",
            )

        notebook = app.get("notebook")
        details_tab = app.get("club_details_tab")
        if notebook is not None and details_tab is not None:
            notebook.tab(details_tab, state="normal")
            notebook.select(details_tab)

    app["open_club_details"] = open_club_details