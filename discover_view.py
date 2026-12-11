import tkinter as tk
from tkinter import messagebox, ttk
from models import CATEGORIES, CLUBS


def build_discover_view(parent, app):
    parent.columnconfigure(0, weight=1)
    parent.rowconfigure(0, weight=1)

    discover_frame = ttk.Frame(parent, padding=10)
    discover_frame.grid(row=0, column=0, sticky="nsew")
    discover_frame.columnconfigure(0, weight=1)
    discover_frame.rowconfigure(3, weight=1)

    ttk.Label(discover_frame, text="Discover clubs", style="Title.TLabel", padding=5).grid(
        row=0, column=0, sticky="ew"
    )

    create_club_button = ttk.Button(discover_frame, text="Create a club")
    create_club_button.grid(row=0, column=1, sticky="e")

    # search bar
    ttk.Label(discover_frame, text="Search", padding=5).grid(row=1, column=0, sticky="ew")
    search_var = tk.StringVar()
    ttk.Entry(discover_frame, textvariable=search_var).grid(row=1, column=1, columnspan=2, sticky="ew")

    # category filters
    category_frame = ttk.Frame(discover_frame)
    category_frame.grid(row=2, column=0, columnspan=2, sticky="w", pady=(0, 10))
    selected_category = tk.StringVar(value="All")

    # club card container (scrollable)
    cards_container = ttk.Frame(discover_frame)
    cards_container.grid(row=3, column=0, columnspan=2, sticky="nsew")
    cards_container.columnconfigure(0, weight=1)
    cards_container.rowconfigure(0, weight=1)

    cards_canvas = tk.Canvas(cards_container, highlightthickness=0)
    cards_canvas.grid(row=0, column=0, sticky="nsew")

    cards_scrollbar = ttk.Scrollbar(cards_container, orient="vertical", command=cards_canvas.yview)
    cards_scrollbar.grid(row=0, column=1, sticky="ns")
    cards_canvas.config(yscrollcommand=cards_scrollbar.set)

    cards_grid = ttk.Frame(cards_canvas)
    cards_window_id = cards_canvas.create_window((0, 0), window=cards_grid, anchor="nw")

    def update_cards_scrollregion(event):
        cards_canvas.config(scrollregion=cards_canvas.bbox("all"))

    def resize_cards_grid(event):
        cards_canvas.itemconfig(cards_window_id, width=event.width)

    def make_club_command(target_club, join):
        def on_click():
            was_already_joined = target_club.joined
            open_details = app.get("open_club_details")

            if join and not was_already_joined:
                #joins club and confirms if you want to see club details or kep exploring
                open_details(target_club, join=True)
                view_club = messagebox.askyesno(
                    f"Joined {target_club.name}",
                    f"You joined {target_club.name}. View the club page now?\n"
                    "(Choose No to stay on Discover.)",
                )
                if not view_club:
                    notebook = app.get("notebook")
                    discover_tab = app.get("discover_tab")
                    if notebook is not None and discover_tab is not None:
                        notebook.select(discover_tab)
            else:
                open_details(target_club, join=join)

        return on_click

    def make_category_command(cat_name):
        #creates click handler for each category button
        def on_click():
            selected_category.set(cat_name)
            render_discover_cards()

        return on_click

    def on_search_change(*args):
        render_discover_cards()

    def render_discover_cards():
        #clear cards before displaying search/filter results
        for child in cards_grid.winfo_children():
            child.destroy()

        query = search_var.get().strip().lower()
        cat = selected_category.get()
        # creates list of filtered clubs based on search/category search match
        filtered = []
        for club in CLUBS:
            matches_category = cat == "All" or club.category.lower() == cat.lower()
            searchable_text = f"{club.name} {club.category} {club.room} {club.description}".lower()
            matches_query = not query or query in searchable_text
            if matches_category and matches_query:
                filtered.append(club)

        # setup 3 columns of club cards
        for col in range(3):
            cards_grid.columnconfigure(col, weight=1, uniform="cards")

        for idx, club in enumerate(filtered):
            row, col = divmod(idx, 3)
            card = ttk.Frame(cards_grid, padding=10, borderwidth=1, relief="groove")
            card.grid(row=row, column=col, sticky="nsew", padx=5, pady=5)

            ttk.Label(card, text=club.name, style="CardTitle.TLabel").pack(anchor="w")
            ttk.Label(card, text=f"{club.category} · {club.room}").pack(anchor="w")
            ttk.Label(card, text=club.description, wraplength=240).pack(anchor="w", pady=(2, 8))

            btns = ttk.Frame(card)
            btns.pack(anchor="w")

            ttk.Button(btns, text="View", command=make_club_command(club, False)).pack(side="left", padx=(0, 6))
            ttk.Button(btns, text="Joined" if club.joined else "Join", command=make_club_command(club, True),).pack(side="left")

        # resetting scroll position for refresh on new category/search
        cards_canvas.yview_moveto(0)
        cards_canvas.config(scrollregion=cards_canvas.bbox("all"))

    # category filter buttons
    for idx, cat in enumerate(CATEGORIES):
        ttk.Button(category_frame, text=cat, command=make_category_command(cat)).grid(row=0, column=idx, padx=(0, 6))

    cards_grid.bind("<Configure>", update_cards_scrollregion)
    cards_canvas.bind("<Configure>", resize_cards_grid)
    search_var.trace_add("write", on_search_change)
    create_club_button.config(command=app["open_create_club"])

    app["render_discover_cards"] = render_discover_cards
    app["refresh_discover"] = render_discover_cards
    render_discover_cards()