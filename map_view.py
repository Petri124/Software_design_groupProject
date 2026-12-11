import tkinter as tk
from tkinter import ttk
from models import CLUBS


def build_map_view(parent, app):
    parent.columnconfigure(0, weight=1)
    parent.rowconfigure(0, weight=1)

    map_main_frame = ttk.Frame(parent, padding=10)
    map_main_frame.grid(row=0, column=0, sticky="nsew")
    map_main_frame.columnconfigure(0, weight=1, minsize=350)
    map_main_frame.columnconfigure(1, weight=2)
    map_main_frame.rowconfigure(2, weight=1)

    ttk.Label(map_main_frame, text="Find club rooms", style="Title.TLabel").grid(row=0, column=0, columnspan=2, sticky="w")
    ttk.Label(map_main_frame, text="Select a club to highlight its building and room.").grid(row=1, column=0, columnspan=2, sticky="w", pady=(2, 12))

    # left column: room search input and scrollable club room cards
    left_panel = ttk.Frame(map_main_frame)
    left_panel.grid(row=2, column=0, sticky="nsew", padx=(0, 16))
    left_panel.columnconfigure(0, weight=1)
    left_panel.rowconfigure(2, weight=1)

    ttk.Label(left_panel, text="Search rooms").grid(row=0, column=0, sticky="w")
    room_search_var = tk.StringVar()
    ttk.Entry(left_panel, textvariable=room_search_var).grid(row=1, column=0, sticky="ew", pady=(4, 10))

    room_list_container = ttk.Frame(left_panel)
    room_list_container.grid(row=2, column=0, sticky="nsew")
    room_list_container.columnconfigure(0, weight=1)
    room_list_container.rowconfigure(0, weight=1)

    room_list_canvas = tk.Canvas(room_list_container, highlightthickness=0)
    room_list_canvas.grid(row=0, column=0, sticky="nsew")

    room_list_scrollbar = ttk.Scrollbar(room_list_container, orient="vertical", command=room_list_canvas.yview)
    room_list_scrollbar.grid(row=0, column=1, sticky="ns")
    room_list_canvas.config(yscrollcommand=room_list_scrollbar.set)

    room_list_frame = ttk.Frame(room_list_canvas)
    room_list_window_id = room_list_canvas.create_window((0, 0), window=room_list_frame, anchor="nw")
    room_list_frame.columnconfigure(0, weight=1)

    # right column: campus map canvas and highlighted club/room text
    map_canvas = tk.Canvas(map_main_frame, highlightthickness=0)
    map_canvas.grid(row=2, column=1, sticky="nsew")

    placeholder_id = map_canvas.create_text(0, 0, text="MAP PLACEHOLDER · official campus map", fill="#991b1b")
    highlight_id = map_canvas.create_text(0, 0, text="", fill="#991b1b", font=("Arial", 12, "bold"))

    # local state tracking whichever club is currently highlighted on the map
    state = {"selected_club": None}

    def update_room_list_scrollregion(event):
        # keep canvas scroll area matched to the inner card list height
        room_list_canvas.config(scrollregion=room_list_canvas.bbox("all"))

    def resize_room_list_frame(event):
        # stretch the inner frame width to match the scrollable canvas width
        room_list_canvas.itemconfig(room_list_window_id, width=event.width)

    def center_map_text(event):
        # center map labels with resize
        mid_x = event.width / 2
        mid_y = event.height / 2
        map_canvas.coords(placeholder_id, mid_x, mid_y - 14)
        map_canvas.coords(highlight_id, mid_x, mid_y + 16)

    def select_map_club(club):
        # highlight the chosen club's room on the map and refresh card selection state
        state["selected_club"] = club
        map_canvas.itemconfig(highlight_id, text=f"Highlighted: {club.name} · {club.room}")
        render_map_room_list()

    def make_map_club_command(target_club):
        def on_click():
            select_map_club(target_club)

        return on_click

    def on_room_search_change(*args):
        # re-filter and re-do the room list whenever the search text changes
        render_map_room_list()

    def render_map_room_list():
        # clear existing cards and filter CLUBS by name, category, or room
        for child in room_list_frame.winfo_children():
            child.destroy()

        query = room_search_var.get().strip().lower()
        matching = []
        for club in CLUBS:
            searchable_text = f"{club.name} {club.category} {club.room}".lower()
            matches_query = not query or query in searchable_text
            if matches_query:
                matching.append(club)
                
        # build a card for each matching club
        for idx, club in enumerate(matching):
            selected = state["selected_club"]
            is_selected = selected is not None and club.club_id == selected.club_id
            card = ttk.Frame(room_list_frame, padding=10, borderwidth=2 if is_selected else 1, relief="solid" if is_selected else "groove",)
            card.grid(row=idx, column=0, sticky="ew", padx=(0, 4), pady=(0, 8))
            card.columnconfigure(0, weight=1)

            ttk.Label(card, text=club.name, style="CardTitle.TLabel").grid(row=0, column=0, sticky="w")
            ttk.Label(card, text=f"{club.category} · {club.room}").grid(row=1, column=0, sticky="w")
            ttk.Button(card, text="Selected" if is_selected else "Locate", command=make_map_club_command(club),).grid(row=0, column=1, rowspan=2, sticky="e", padx=(8, 0))

        # reset scroll position to the top after filtering
        room_list_canvas.yview_moveto(0)
        room_list_canvas.update_idletasks()
        room_list_canvas.config(scrollregion=room_list_canvas.bbox("all"))

    room_list_frame.bind("<Configure>", update_room_list_scrollregion)
    room_list_canvas.bind("<Configure>", resize_room_list_frame)
    room_search_var.trace_add("write", on_room_search_change)
    map_canvas.bind("<Configure>", center_map_text)
    app["render_map_room_list"] = render_map_room_list
    render_map_room_list()