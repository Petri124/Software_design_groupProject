import tkinter as tk
from tkinter import messagebox, ttk

from models import CATEGORIES, CLUBS, Club

root = tk.Tk()
root.title("Carleton Clubs")
root.geometry("1000x600")
root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)

# notebook and tabs
notebook = ttk.Notebook(root, padding=10)
notebook.grid(row=0, column=0, sticky="nsew")

discover_tab = ttk.Frame(notebook, padding=15)
map_tab = ttk.Frame(notebook, padding=15)
notifications_tab = ttk.Frame(notebook, padding=15)
profile_tab = ttk.Frame(notebook, padding=15)
settings_tab = ttk.Frame(notebook, padding=15)

# hidden notebook pages for club details
club_details_tab = ttk.Frame(notebook, padding=15)
manage_club_tab = ttk.Frame(notebook, padding=15)
create_edit_club_tab = ttk.Frame(notebook, padding=15)

notebook.add(discover_tab, text="Discover")
notebook.add(map_tab, text="Map")
notebook.add(notifications_tab, text="Notifications")
notebook.add(profile_tab, text="Profile + My Clubs")
notebook.add(settings_tab, text="Settings")
notebook.add(club_details_tab, text="Club Details", state="hidden")
notebook.add(manage_club_tab, text="Manage Club", state="hidden")
notebook.add(create_edit_club_tab, text="Create / Edit Club", state="hidden")


# TAB 1
# discover clubs
discover_tab.columnconfigure(0, weight=1)
discover_tab.rowconfigure(0, weight=1)

discover_frame = ttk.Frame(discover_tab, padding=10)
discover_frame.grid(row=0, column=0, sticky="nsew")
discover_frame.columnconfigure(0, weight=1)
discover_frame.rowconfigure(3, weight=1)


discover_title = ttk.Label(discover_frame, text="Discover clubs", padding=5)
discover_title.grid(row=0, column=0, sticky="ew")

create_club_button = ttk.Button(discover_frame, text="Create a club")
create_club_button.grid(row=0, column=1, sticky="e")

search_var = tk.StringVar()
ttk.Entry(discover_frame, textvariable=search_var).grid(
    row=1, column=0, columnspan=2, sticky="ew", pady=(8, 8)
)

category_frame = ttk.Frame(discover_frame)
category_frame.grid(row=2, column=0, columnspan=2, sticky="w", pady=(0, 10))
selected_category = tk.StringVar(value="")
selected_category.set("All")

cards_container = ttk.Frame(discover_frame)
cards_container.grid(row=3, column=0, columnspan=2, sticky="nsew")


# TAB 2
# map


# TAB 3
# notification


# TAB 4
# profile
profile_tab.columnconfigure(0, weight=1)
profile_tab.columnconfigure(1, weight=2)
profile_tab.rowconfigure(0, weight=1)

profile_frame = ttk.Frame(profile_tab, padding=10)
profile_frame.grid(row=0, column=0, sticky="nsew")

# my clubs
my_clubs_frame = ttk.Frame(profile_tab, padding=10)
my_clubs_frame.grid(row=0, column=1, sticky="nsew")
my_clubs_frame.columnconfigure(0, weight=1)
my_clubs_frame.rowconfigure(1, weight=1)


# ========profile==========
profile_card = ttk.Frame(profile_frame, padding=15, borderwidth=5, relief="solid")
profile_card.grid(row=0, column=0, sticky="nw")

Profile_title = ttk.Label(profile_card, text="Profile", padding=20)
Profile_title.grid(row=0, column=0, sticky="new")

Profile_picture = ttk.Frame(profile_card, width=100, height=100, borderwidth=5, relief="solid")
Profile_picture.grid(row=1, column=0, sticky="ew")

info_frame = ttk.Frame(profile_card, padding=15)
info_frame.grid(row=2, column=0, sticky="nw")

Profile_name = ttk.Label(info_frame, text="Name here", padding=10)
Profile_name.grid(row=2, column=0, sticky="ew")
edit_name_field = ttk.Entry(info_frame)
edit_name_field.grid(row=2, column=0, sticky="ew")
edit_name_field.grid_remove()
edit_name_button = ttk.Button(info_frame, text="Edit")
edit_name_button.grid(row=2, column=1, sticky="ew")

Profile_ID = ttk.Label(info_frame, text="student Id", padding=10)
Profile_ID.grid(row=3, column=0, sticky="ew")
edit_ID_field = ttk.Entry(info_frame)
edit_ID_field.grid(row=3, column=0, sticky="ew")
edit_ID_field.grid_remove()
edit_ID_button = ttk.Button(info_frame, text="Edit")
edit_ID_button.grid(row=3, column=1, sticky="ew")

Profile_bio = ttk.Label(info_frame, text="Bio here", padding=10)
Profile_bio.grid(row=4, column=0, sticky="ew")
edit_bio_field = ttk.Entry(info_frame)
edit_bio_field.grid(row=4, column=0, sticky="ew")
edit_bio_field.grid_remove()
edit_bio_button = ttk.Button(info_frame, text="Edit")
edit_bio_button.grid(row=4, column=1, sticky="ew")

memberships_title = ttk.Label(info_frame, text="Memberships", padding=5)
memberships_title.grid(row=5, column=0, sticky="ew")

memberships = ttk.Treeview(profile_frame, columns=("name", "host"), height=2, show="headings")
memberships.heading("name", text="Name", anchor="w")
memberships.heading("host", text="Host", anchor="w")
memberships.column("name", width=100)
memberships.column("host", width=100)
memberships.grid(row=6, column=0)

# ========my clubs========
clublist_title = ttk.Label(my_clubs_frame, text="My Clubs", padding=5)
clublist_title.grid(row=0, column=0, sticky="ew")
clublist = ttk.Treeview(my_clubs_frame)
clublist.grid(row=1, column=0, sticky="nsew")


# TAB 5
# settings


# TAB 6
# club details
club_details_tab.columnconfigure(0, weight=1)
detail_title_lbl = ttk.Label(club_details_tab, text="")
detail_title_lbl.grid(row=0, column=0, sticky="w")
detail_info_lbl = ttk.Label(club_details_tab, text="")
detail_info_lbl.grid(row=1, column=0, sticky="w", pady=(4, 12))

back_to_discover_button = ttk.Button(club_details_tab, text="← Back to Discover")
back_to_discover_button.grid(row=2, column=0, sticky="w")


# TAB 7
# club manage view


# TAB 8
# create/edit club
create_edit_club_tab.columnconfigure(0, weight=1)

ttk.Label(
    create_edit_club_tab, text="Create or edit your club", style="Title.TLabel"
).grid(row=0, column=0, sticky="w")
ttk.Label(
    create_edit_club_tab, text="Verified students only. Fields can be changed later."
).grid(row=1, column=0, sticky="w", pady=(2, 12))

form_frame = ttk.Frame(create_edit_club_tab)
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

form_actions = ttk.Frame(create_edit_club_tab)
form_actions.grid(row=3, column=0, sticky="w")

save_club_button = ttk.Button(form_actions, text="Save club")
save_club_button.pack(side="left", padx=(0, 8))

cancel_club_button = ttk.Button(form_actions, text="Cancel")
cancel_club_button.pack(side="left")


# =========Functions===========
SECONDARY_TABS = (club_details_tab, manage_club_tab, create_edit_club_tab)


def hide_inactive_secondary_tabs():
    current_tab = notebook.select()
    for tab in SECONDARY_TABS:
        if str(tab) != current_tab:
            notebook.tab(tab, state="hidden")


def on_tab_changed(event):
    hide_inactive_secondary_tabs()


def edit_item(item, item_entry, button_val):
    if button_val.cget("text") == "Edit":
        item.grid_remove()
        item_entry.grid()
        item_entry.delete(0, tk.END)
        item_entry.insert(0, item.cget("text"))
        button_val.config(text="Save")
    else:
        newitem = item_entry.get()
        item.config(text=newitem)
        item.grid()
        item_entry.grid_remove()
        button_val.config(text="Edit")


def handle_edit_name():
    edit_item(Profile_name, edit_name_field, edit_name_button)


def handle_edit_id():
    edit_item(Profile_ID, edit_ID_field, edit_ID_button)


def handle_edit_bio():
    edit_item(Profile_bio, edit_bio_field, edit_bio_button)


def clear_create_club_form():
    club_name_entry.delete(0, tk.END)
    club_category_box.set(category_options[0])
    club_desc_text.delete("1.0", tk.END)
    club_room_entry.delete(0, tk.END)
    club_link_entry.delete(0, tk.END)
    club_link_entry.insert(0, "https://")


def open_create_club():
    clear_create_club_form()
    notebook.tab(create_edit_club_tab, state="normal")
    notebook.select(create_edit_club_tab)


def cancel_create_club():
    notebook.select(discover_tab)
    notebook.tab(create_edit_club_tab, state="hidden")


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
        creator_id=Profile_ID.cget("text"),
        members=1,
        joined=True,
    )
    CLUBS.append(new_club)
    render_discover_cards()
    messagebox.showinfo("Club Created", f'"{new_club.name}" has been added to Discover.')
    cancel_create_club()


def open_club_details(club: Club, join: bool = False):
    if join and not club.joined:
        club.joined = True
        club.members += 1
        render_discover_cards()

    status = "Joined" if club.joined else "Not joined"
    detail_title_lbl.config(text=club.name)
    detail_info_lbl.config(
        text=f"{club.category} · {club.room} · {club.members} members · {status}\n{club.description}"
    )
    notebook.tab(club_details_tab, state="normal")
    notebook.select(club_details_tab)


def close_club_details():
    notebook.select(discover_tab)
    notebook.tab(club_details_tab, state="hidden")


def make_club_command(target_club: Club, join: bool):
    def on_click():
        open_club_details(target_club, join=join)

    return on_click


def make_category_command(cat_name: str):
    def on_click():
        selected_category.set(cat_name)
        render_discover_cards()

    return on_click


def on_search_change(*args):
    render_discover_cards()


def render_discover_cards():
    for child in cards_container.winfo_children():
        child.destroy()

    query = search_var.get().strip().lower()
    cat = selected_category.get()

    filtered = [
        c
        for c in CLUBS
        if (cat == "All" or c.category.lower() == cat.lower())
        and (not query or query in f"{c.name} {c.category} {c.room} {c.description}".lower())
    ]

    for col in range(3):
        cards_container.columnconfigure(col, weight=1, uniform="cards")

    for idx, club in enumerate(filtered):
        row, col = divmod(idx, 3)
        card = ttk.Frame(cards_container, padding=10, borderwidth=1, relief="groove")
        card.grid(row=row, column=col, sticky="nsew", padx=5, pady=5)

        ttk.Label(card, text=club.name, style="CardTitle.TLabel").pack(anchor="w")
        ttk.Label(card, text=f"{club.category} · {club.room}").pack(anchor="w")
        ttk.Label(card, text=club.description, wraplength=240).pack(anchor="w", pady=(2, 8))

        btns = ttk.Frame(card)
        btns.pack(anchor="w")

        ttk.Button(btns, text="View", command=make_club_command(club, False)).pack(
            side="left", padx=(0, 6)
        )
        ttk.Button(
            btns,
            text="Joined" if club.joined else "Join",
            command=make_club_command(club, True),
        ).pack(side="left")


for idx, cat in enumerate(CATEGORIES):
    ttk.Button(category_frame, text=cat, command=make_category_command(cat)).grid(
        row=0, column=idx, padx=(0, 6)
    )

# ========actions========
notebook.bind("<<NotebookTabChanged>>", on_tab_changed)
search_var.trace_add("write", on_search_change)
create_club_button.config(command=open_create_club)
save_club_button.config(command=save_new_club)
cancel_club_button.config(command=cancel_create_club)
back_to_discover_button.config(command=close_club_details)

edit_name_button.config(command=handle_edit_name)
edit_ID_button.config(command=handle_edit_id)
edit_bio_button.config(command=handle_edit_bio)

render_discover_cards()
root.mainloop()