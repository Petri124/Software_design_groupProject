import tkinter as tk
from tkinter import messagebox, ttk
from models import ClubMember, Current_User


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

    # left column: latest update + Past updates
    left_col = ttk.Frame(details_frame)
    left_col.grid(row=3, column=0, sticky="nsew", padx=(0, 12))
    left_col.columnconfigure(0, weight=1)
    left_col.rowconfigure(1, weight=1)

    # most recent update
    latest_box = ttk.LabelFrame(left_col, text="Latest update", padding=10)
    latest_box.grid(row=0, column=0, sticky="ew", pady=(0, 10))
    latest_box.columnconfigure(0, weight=1)

    latest_title_label = ttk.Label(latest_box, text="No updates yet", style="CardTitle.TLabel")
    latest_title_label.grid(row=0, column=0, sticky="w")

    latest_meta_label = ttk.Label(latest_box, text="")
    latest_meta_label.grid(row=1, column=0, sticky="w", pady=(2, 4))

    latest_body_label = ttk.Label(latest_box, text="Leaders can post updates and events from the Manage page.", wraplength=480)
    latest_body_label.grid(row=2, column=0, sticky="w")

    latest_media_canvas = tk.Canvas(latest_box, height=95, background="#f3f4f6", highlightthickness=1, highlightbackground="#d1d5db")
    latest_media_canvas.grid(row=3, column=0, sticky="ew", pady=(8, 0))
    latest_media_canvas.grid_remove()

    # past updates
    past_updates_box = ttk.LabelFrame(left_col, text="Past updates", padding=10)
    past_updates_box.grid(row=1, column=0, sticky="nsew")
    past_updates_box.columnconfigure(0, weight=1)

    past_updates_frame = ttk.Frame(past_updates_box)
    past_updates_frame.grid(row=0, column=0, sticky="ew")
    past_updates_frame.columnconfigure(0, weight=1)

    # Right column: upcoming events, members, link, meedia assets
    right_col = ttk.Frame(details_frame)
    right_col.grid(row=3, column=1, sticky="nsew")
    right_col.columnconfigure(0, weight=1)
    right_col.rowconfigure(3, weight=1)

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
    contact_box.grid(row=2, column=0, sticky="ew", pady=(0, 10))
    contact_box.columnconfigure(0, weight=1)

    contact_label = ttk.Label(contact_box, text="", wraplength=280)
    contact_label.grid(row=0, column=0, sticky="w")

    assets_frame = ttk.LabelFrame(right_col, text="Club Media Assets", padding=8)
    assets_frame.grid(row=3, column=0, sticky="nsew")
    assets_frame.columnconfigure(0, weight=1)
    assets_frame.rowconfigure(0, weight=1)

    assets_listbox = tk.Listbox(assets_frame, height=4)
    assets_listbox.grid(row=0, column=0, sticky="nsew")


    state = {
        "current_club": None,
    }

    def enroll_current_user(club):
        club.joined = True
        new_membership = ClubMember(f"m{club.members + 1}", Current_User.username, club.name, [])
        Current_User.add_membership(new_membership)
        club.member_list.append(new_membership)
        club.members += 1

    def refresh_member_display(club):
        # update details based on being member or not
        join_button.config(text="Leave Club" if club.joined else "Join Club")
        member_status = "You are a member" if club.joined else "Not a member"
        meta_label.config(text=f"{club.category} · {club.room} · {club.members} members · {member_status}")

        if club.member_list:
            names = [f"{m.name} ({m.role})" for m in club.member_list[:4]]
            members_summary_label.config(text="\n".join(names))
        else:
            members_summary_label.config(text=f"{club.members} active members")

    def render_post_media(canvas, post, club):
        # Clear any previous drawing on the post's media canvas.
        canvas.delete("all")

        # get image file path for post
        matched_asset = None
        if club and post:
            for asset in club.assets:
                if (post.file_path and asset.file_path == post.file_path) or (
                    post.attachment and asset.filename == post.attachment
                ):
                    matched_asset = asset
                    break

        file_path = post.file_path if post and post.file_path else (matched_asset.file_path if matched_asset is not None else "")
        label = post.attachment if post and post.attachment else (matched_asset.filename if matched_asset is not None else "")
        kind = matched_asset.kind if matched_asset is not None else ""

        # Hide the media box when a post has no attachment.
        if not label and not file_path:
            canvas.grid_remove()
            return

        # display attachment title/label and file path as a text preview
        canvas.grid()
        canvas.update_idletasks()
        width = max(canvas.winfo_width(), 260)
        height = max(canvas.winfo_height(), 85)

        kind_tag = f"[{kind.upper()}] " if kind else ""
        display_name = label or file_path
        preview_lines = [f"Attachment: {kind_tag}{display_name}"]
        if file_path and file_path != display_name:
            preview_lines.append(f"Path: {file_path}")

        canvas.create_text(width / 2, height / 2, text="\n".join(preview_lines), fill="#1f2937", justify="center")

    def render_posts_and_events(club):
        # reset most recent post
        latest_media_canvas.delete("all")
        latest_media_canvas.grid_remove()

        for child in past_updates_frame.winfo_children():
            child.destroy()
        for child in events_list_frame.winfo_children():
            child.destroy()

        if not club.posts:
            latest_title_label.config(text="No updates posted yet")
            latest_meta_label.config(text="")
            latest_body_label.config(text="Leaders can post an update or event from Manage.")
            ttk.Label(past_updates_frame, text="No past updates.").grid(row=0, column=0, sticky="w")
            ttk.Label(events_list_frame, text="No upcoming events scheduled.").grid(row=0, column=0, sticky="w")
            return

        # LIFO ordered club posts, 0 is most recent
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

        # display older posts
        older_posts = club.posts[1:]
        if not older_posts:
            ttk.Label(past_updates_frame, text="No earlier updates yet.").grid(row=0, column=0, sticky="w")
        else:
            for idx, post in enumerate(older_posts):
                card = ttk.Frame(past_updates_frame, padding=8, borderwidth=1, relief="groove")
                card.grid(row=idx, column=0, sticky="ew", pady=(0, 6))
                card.columnconfigure(0, weight=1)

                header_parts = [post.title]
                if post.date_time:
                    header_parts.append(post.date_time)
                ttk.Label(card, text=" · ".join(header_parts), style="CardTitle.TLabel").grid(row=0, column=0, sticky="w")
                ttk.Label(card, text=post.details, wraplength=460).grid(row=1, column=0, sticky="w", pady=(2, 0))
                if post.attachment:
                    ttk.Label(card, text=f"Attachment: {post.attachment}").grid(row=2, column=0, sticky="w", pady=(2, 0))
                    if post.file_path:
                        ttk.Label(card, text=f"Path: {post.file_path}").grid(row=3, column=0, sticky="w", pady=(0, 4))
                        canvas_row = 4
                    else:
                        canvas_row = 3

                    post_canvas = tk.Canvas(card,height=85, background="#f3f4f6", highlightthickness=1, highlightbackground="#d1d5db")
                    post_canvas.grid(row=canvas_row, column=0, sticky="ew", pady=(4, 0))
                    render_post_media(post_canvas, post, club)

        # set upcoming events from posts that have a date/time
        scheduled = [p for p in club.posts if p.date_time.strip()]
        if not scheduled:
            ttk.Label(events_list_frame, text="No upcoming events scheduled.").grid(row=0, column=0, sticky="w")
        else:
            for idx, ev in enumerate(scheduled):
                ev_row = ttk.Frame(events_list_frame)
                ev_row.grid(row=idx, column=0, sticky="ew", pady=(0, 6))
                ev_row.columnconfigure(0, weight=1)

                ttk.Label(ev_row, text=ev.title, style="CardTitle.TLabel").grid(row=0, column=0, sticky="w")
                sub = f"{ev.date_time} · {ev.room}" if ev.room else ev.date_time
                ttk.Label(ev_row, text=sub).grid(row=1, column=0, sticky="w")

    def handle_back_to_discover():
        # goes back to discover tab (for "back to discover" button)
        notebook = app.get("notebook")
        discover_tab = app.get("discover_tab")
        if notebook is not None and discover_tab is not None:
            notebook.select(discover_tab)

    def handle_manage_club():
        # opens the manager view of currently open club (for "manage" button)
        club = state["current_club"]
        open_manage = app.get("open_manage_club")
        if club is not None and callable(open_manage):
            open_manage(club)

    def handle_join_toggle():
        # toggles if user is joined the club or not with confirmation if choosing to leave club
        club = state["current_club"]
        if club is None:
            return

        if club.joined:
            confirmed = messagebox.askyesno("Leave Club", f"Are you sure you want to leave {club.name}?",)
            if not confirmed:
                return
            club.joined = False
            club.members = max(0, club.members - 1)
            club.remove_member_by_name(Current_User.username)
            Current_User.remove_membership_by_club(club.name)
            club.member_list = [m for m in club.member_list if m.name != Current_User.username]
            Current_User.memberships = [m for m in Current_User.memberships if m.club_name != club.name]
        else:
            enroll_current_user(club)

        refresh_member_display(club)

        refresh_discover = app.get("refresh_discover")
        if callable(refresh_discover):
            refresh_discover()

    ttk.Button(top_bar, text="Back to Discover", command=handle_back_to_discover).grid(row=0, column=1, padx=(0, 6))
    ttk.Button(top_bar, text="Manage (leaders)", command=handle_manage_club).grid(row=0, column=2, padx=(0, 6))
    join_button = ttk.Button(top_bar, text="Join Club", command=handle_join_toggle)
    join_button.grid(row=0, column=3)

    def open_club_details(club, join=False):
        # if opened the club details from the join/joined button on the discover page make updates acordingly

        #join club if not already joined
        if join and not club.joined:
            enroll_current_user(club)
            refresh_discover = app.get("refresh_discover")
            if callable(refresh_discover):
                refresh_discover()

        state["current_club"] = club

        club_title_label.config(text=club.name)
        description_label.config(text=club.description or "No club description provided yet.")
        refresh_member_display(club)

        render_posts_and_events(club)

        contact_label.config(text=club.contact_link or "No external contact links listed.")

        assets_listbox.delete(0, tk.END)
        for asset in club.assets:
            size_note = f" ({asset.size_kb} KB)" if asset.size_kb > 0 else ""
            assets_listbox.insert(tk.END, f"[{asset.kind.upper()}] {asset.filename}{size_note} — {asset.uploaded_label}")

        notebook = app.get("notebook")
        details_tab = app.get("club_details_tab")
        if notebook is not None and details_tab is not None:
            notebook.tab(details_tab, state="normal")
            notebook.select(details_tab)

    app["open_club_details"] = open_club_details