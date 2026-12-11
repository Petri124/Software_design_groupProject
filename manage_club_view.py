import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from models import ClubMember, ClubPost, MediaAsset, validate_media_asset


def build_manage_club_view(parent, app):
    parent.columnconfigure(0, weight=1)
    parent.rowconfigure(0, weight=1)

    manage_frame = ttk.Frame(parent, padding=12)
    manage_frame.grid(row=0, column=0, sticky="nsew")
    manage_frame.columnconfigure(0, weight=3)
    manage_frame.columnconfigure(1, weight=2)
    manage_frame.rowconfigure(2, weight=1)

    title_label = ttk.Label(manage_frame, text="Manage Club", style="Title.TLabel")
    title_label.grid(row=0, column=0, sticky="w")

    top_actions = ttk.Frame(manage_frame)
    top_actions.grid(row=0, column=1, sticky="e")

    subtitle_label = ttk.Label(manage_frame, text="Visible to club leaders only.")
    subtitle_label.grid(row=1, column=0, columnspan=2, sticky="w", pady=(2, 10))

    # left column: club leader post an update/event
    post_box = ttk.LabelFrame(manage_frame, text="Post an update or event", padding=12)
    post_box.grid(row=2, column=0, sticky="nsew", padx=(0, 10))
    post_box.columnconfigure(0, weight=1)
    post_box.columnconfigure(1, weight=1)

    ttk.Label(post_box, text="Title").grid(row=0, column=0, columnspan=2, sticky="w")
    title_var = tk.StringVar()
    ttk.Entry(post_box, textvariable=title_var).grid(row=1, column=0, columnspan=2, sticky="ew", pady=(2, 8))

    ttk.Label(post_box, text="Details").grid(row=2, column=0, columnspan=2, sticky="w")
    details_text = tk.Text(post_box, height=4, width=36)
    details_text.grid(row=3, column=0, columnspan=2, sticky="ew", pady=(2, 8))

    ttk.Label(post_box, text="Date and time").grid(row=4, column=0, sticky="w")
    ttk.Label(post_box, text="Room").grid(row=4, column=1, sticky="w", padx=(8, 0))

    datetime_var = tk.StringVar()
    ttk.Entry(post_box, textvariable=datetime_var).grid(row=5, column=0, sticky="ew", pady=(2, 8))

    room_var = tk.StringVar()
    ttk.Entry(post_box, textvariable=room_var).grid(row=5, column=1, sticky="ew", padx=(8, 0), pady=(2, 8))

    attachment_label = ttk.Label(post_box, text="No media attached")
    attachment_label.grid(row=6, column=0, columnspan=2, sticky="w", pady=(0, 6))

    post_btn_row = ttk.Frame(post_box)
    post_btn_row.grid(row=7, column=0, columnspan=2, sticky="w")

    # right column: members and media
    right_col = ttk.Frame(manage_frame)
    right_col.grid(row=2, column=1, sticky="nsew")
    right_col.columnconfigure(0, weight=1)
    right_col.rowconfigure(0, weight=1)
    right_col.rowconfigure(1, weight=1)

    members_box = ttk.LabelFrame(right_col, text="Members", padding=10)
    members_box.grid(row=0, column=0, sticky="nsew", pady=(0, 10))
    members_box.columnconfigure(0, weight=1)

    members_list_frame = ttk.Frame(members_box)
    members_list_frame.grid(row=0, column=0, sticky="nsew")
    members_list_frame.columnconfigure(0, weight=1)

    media_box = ttk.LabelFrame(right_col, text="Photos, videos and map", padding=10)
    media_box.grid(row=1, column=0, sticky="nsew")
    media_box.columnconfigure(0, weight=1)

    ttk.Label(media_box, text="Maximum size: photo 10 MB, video 100 MB").grid(row=0, column=0, sticky="w", pady=(0, 6))

    assets_list_frame = ttk.Frame(media_box)
    assets_list_frame.grid(row=1, column=0, sticky="nsew")
    assets_list_frame.columnconfigure(0, weight=1)

    # local state for the active club, staged post attachment, and asset ID counter
    state = {
        "club": None,
        "draft_attachment": None,
        "asset_counter": 1,
    }

    def render_members():
        #c lear memebr list
        for child in members_list_frame.winfo_children():
            child.destroy()

        club = state["club"]
        if club is None:
            return

        # fill in default examples if there are no user memebers joined
        if not club.member_list:
            club.member_list = [
                ClubMember("m1", "Jane Smith", "", [], "She/her", "Member"),
                ClubMember("m2", "John Smith", "", [], "He/him", "Member"),
                ClubMember("m3", "Alex Chen", "", [], "They/them", "Member"),
            ]

        def make_remove_member_command(member_obj):
            #confirm choice to remove a memeber
            def on_remove():
                confirmed = messagebox.askyesno("Confirm Remove", f"Remove {member_obj.name} from {club.name}?")
                if not confirmed:
                    return
                if member_obj in club.member_list:
                    club.member_list.remove(member_obj)
                    club.members = max(0, club.members - 1)
                    render_members()

            return on_remove

        #display memebrs list
        for idx, member in enumerate(club.member_list):
            row_frame = ttk.Frame(members_list_frame)
            row_frame.grid(row=idx, column=0, sticky="ew", pady=3)
            row_frame.columnconfigure(0, weight=1)

            ttk.Label(row_frame, text=member.name, style="CardTitle.TLabel").grid(row=0, column=0, sticky="w")
            sub = f"{member.pronouns} · {member.role}" if member.pronouns else member.role
            ttk.Label(row_frame, text=sub).grid(row=1, column=0, sticky="w")
            ttk.Button(row_frame, text="Remove", command=make_remove_member_command(member)).grid(row=0, column=1, rowspan=2, sticky="e")

    def render_assets():
        for child in assets_list_frame.winfo_children():
            child.destroy()

        club = state["club"]
        if club is None:
            return

        def make_edit_asset_command(asset_obj):
            #replace media asset is replacement file is valid
            def on_edit():
                new_name = filedialog.askopenfilename(
                    title="Replace Media Asset",
                    filetypes=[
                        ("Media & Docs", "*.png *.gif *.jpg *.jpeg *.mp4 *.mov *.pdf"),
                        ("All Files", "*.*"),
                    ],
                )
                if not new_name:
                    return

                ok, msg, size_kb, kind = validate_media_asset(new_name)
                if not ok:
                    messagebox.showwarning("Invalid Media Asset", msg)
                    return

                asset_obj.filename = os.path.basename(new_name)
                asset_obj.file_path = new_name
                asset_obj.size_kb = size_kb
                asset_obj.kind = kind
                asset_obj.uploaded_label = "Updated just now"
                render_assets()

            return on_edit

        def make_delete_asset_command(asset_obj):
            # remove a media asset from the club after confirmation
            def on_delete():
                confirmed = messagebox.askyesno("Confirm Delete", f"Remove '{asset_obj.filename}' from {club.name}?")
                if not confirmed:
                    return
                if asset_obj in club.assets:
                    club.assets.remove(asset_obj)
                    render_assets()

            return on_delete

        for idx, asset in enumerate(club.assets):
            row_frame = ttk.Frame(assets_list_frame)
            row_frame.grid(row=idx, column=0, sticky="ew", pady=3)
            row_frame.columnconfigure(0, weight=1)

            ttk.Label(row_frame, text=asset.filename, style="CardTitle.TLabel").grid(row=0, column=0, sticky="w")
            ttk.Label(row_frame, text=asset.uploaded_label).grid(row=1, column=0, sticky="w")
            ttk.Button(row_frame, text="Edit", command=make_edit_asset_command(asset)).grid(row=0, column=1, rowspan=2, sticky="e", padx=(0, 4))
            ttk.Button(row_frame, text="Delete", command=make_delete_asset_command(asset)).grid(row=0, column=2, rowspan=2, sticky="e")

    def handle_attach_post_media():
        # stage a validated photo or video for the draft update/event post
        file_path = filedialog.askopenfilename(
            title="Attach Photo or Video to Update/Event",
            filetypes=[
                ("Photos & Videos", "*.png *.gif *.jpg *.jpeg *.mp4 *.mov"),
                ("Photos", "*.png *.gif *.jpg *.jpeg"),
                ("Videos", "*.mp4 *.mov"),
                ("All Files", "*.*"),
            ],
        )
        if not file_path:
            return

        ok, msg, size_kb, kind = validate_media_asset(file_path)
        if not ok:
            messagebox.showwarning("Invalid Media File", msg)
            return

        state["asset_counter"] += 1
        asset = MediaAsset(
            asset_id=f"post_asset_{state['asset_counter']}",
            filename=os.path.basename(file_path),
            uploaded_label="Attached to post",
            kind=kind,
            file_path=file_path,
            size_kb=size_kb,
        )
        state["draft_attachment"] = asset
        attachment_label.config(text=f"Attached: {asset.filename} ({asset.kind})")

    def handle_upload_asset():
        # upload and validate a media or document asset directly to the club
        club = state["club"]
        if club is None:
            return
        file_path = filedialog.askopenfilename(
            title="Upload Club Photo, Video, or Map Asset",
            filetypes=[
                ("Photos, Videos & Docs", "*.png *.gif *.jpg *.jpeg *.mp4 *.mov *.pdf"),
                ("All Files", "*.*"),
            ],
        )
        if not file_path:
            return

        ok, msg, size_kb, kind = validate_media_asset(file_path)
        if not ok:
            messagebox.showwarning("Invalid Media Asset", msg)
            return

        state["asset_counter"] += 1
        asset = MediaAsset(
            asset_id=f"club_asset_{state['asset_counter']}",
            filename=os.path.basename(file_path),
            uploaded_label="Uploaded just now",
            kind=kind,
            file_path=file_path,
            size_kb=size_kb,
        )
        club.assets.append(asset)
        if kind == "photo" and not club.photo_path:
            club.photo_path = file_path
        render_assets()

    def handle_publish():
        # validate inputs, add the new post to the front, attach media, notify memebrs
        club = state["club"]
        if club is None:
            return

        post_title = title_var.get().strip()
        post_details = details_text.get("1.0", tk.END).strip()
        post_dt = datetime_var.get().strip()
        post_room = room_var.get().strip() or club.room

        if not post_title or not post_details:
            messagebox.showwarning("Missing Fields", "Please enter both a Title and Details for the update or event.")
            return

        attached = state["draft_attachment"]
        attachment_name = attached.filename if attached is not None else ""
        attachment_path = attached.file_path if attached is not None else ""

        new_post = ClubPost(
            title=post_title,
            details=post_details,
            date_time=post_dt,
            room=post_room,
            attachment=attachment_name,
            file_path=attachment_path,
        )
        club.posts.insert(0, new_post)

        # save the staged attacthment into club asset and reset draft state
        if attached is not None:
            club.assets.append(attached)
            if attached.kind == "photo" and attached.file_path and not club.photo_path:
                club.photo_path = attached.file_path
            state["draft_attachment"] = None
            attachment_label.config(text="No media attached")
            render_assets()

        title_var.set("")
        details_text.delete("1.0", tk.END)
        datetime_var.set("")
        notice = f"Published '{post_title}'."
        should_notify = True
        if should_notify:
            club.notify_members(new_post)
            notice = f"{notice} Members notified."
        messagebox.showinfo("Update Published", notice)

    def handle_edit_club_details():
        # open the create/edit club view preloaded with the active club
        club = state["club"]
        open_create = app.get("open_create_club")
        if club is not None and callable(open_create):
            open_create(club)

    def handle_back_to_club():
        # return to the club details tab for the active club
        club = state["club"]
        open_details = app.get("open_club_details")
        if club is not None and callable(open_details):
            open_details(club)

    ttk.Button(post_btn_row, text="Attach photo or video", command=handle_attach_post_media).pack(side="left", padx=(0, 8))
    ttk.Button(post_btn_row, text="Publish", command=handle_publish).pack(side="left")

    ttk.Button(media_box, text="Upload asset", command=handle_upload_asset).grid(row=2, column=0, sticky="ew", pady=(8, 0))

    ttk.Button(top_actions, text="Edit club details", command=handle_edit_club_details).pack(side="left", padx=(0, 8))
    ttk.Button(top_actions, text="Back to club", command=handle_back_to_club).pack(side="left")

    def open_manage_club(club):
        # load the selected club into the manage form and open its tab
        state["club"] = club
        state["draft_attachment"] = None
        title_label.config(text=f"Manage {club.name}")
        room_var.set(club.room)
        title_var.set("")
        details_text.delete("1.0", tk.END)
        datetime_var.set("")
        attachment_label.config(text="No media attached")

        render_members()
        render_assets()

        notebook = app.get("notebook")
        manage_tab = app.get("manage_club_tab")
        if notebook is not None and manage_tab is not None:
            notebook.tab(manage_tab, state="normal")
            notebook.select(manage_tab)

    app["open_manage_club"] = open_manage_club
