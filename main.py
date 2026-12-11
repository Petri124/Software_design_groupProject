import tkinter as tk
from tkinter import messagebox, ttk

from club_details_view import build_club_details_view
from create_club_view import build_create_club_view
from manage_club_view import build_manage_club_view
from discover_view import build_discover_view
from map_view import build_map_view
from notification_view import build_notifications_view
from profile_view import build_profile_view
from settings_view import build_settings_view



from theme import apply_theme

root = tk.Tk()
root.title("Carleton Club Finder")
root.geometry("1000x600")
root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)

# notebook and tabs
notebook = ttk.Notebook(root, padding=10)
notebook.grid(row=0, column=0, sticky="nsew")

discover_tab = ttk.Frame(notebook, padding=15)

# hidden notebook pages for club details
club_details_tab = ttk.Frame(notebook, padding=15)
manage_club_tab = ttk.Frame(notebook, padding=15)
create_edit_club_tab = ttk.Frame(notebook, padding=15)

map_tab = ttk.Frame(notebook, padding=15)
notifications_tab = ttk.Frame(notebook, padding=15)
profile_tab = ttk.Frame(notebook, padding=15)
settings_tab = ttk.Frame(notebook, padding=15)


notebook.add(discover_tab, text="Discover")

notebook.add(club_details_tab, text="Club Details", state="hidden")
notebook.add(manage_club_tab, text="Manage Club", state="hidden")
notebook.add(create_edit_club_tab, text="Create / Edit Club", state="hidden")

notebook.add(map_tab, text="Map")
notebook.add(notifications_tab, text="Notifications")
notebook.add(profile_tab, text="Profile + My Clubs")
notebook.add(notifications_tab, text="Notifications")
notebook.add(settings_tab, text="Settings")


# shared dict passes to view builders for tab switching and cross-view callbacks
app = {
    "notebook": notebook,
    "discover_tab": discover_tab,
    "club_details_tab": club_details_tab,
    "manage_club_tab": manage_club_tab,
    "create_edit_club_tab": create_edit_club_tab,
    "notifications_tab": notifications_tab,
    "settings_tab": settings_tab
}


# build secondary tabs
build_club_details_view(club_details_tab, app)
build_manage_club_view(manage_club_tab, app)
build_create_club_view(create_edit_club_tab, app)

# Build main tabs
build_discover_view(discover_tab, app)
build_map_view(map_tab, app)
build_profile_view(profile_tab, app)
build_notifications_view(notifications_tab, app)
build_settings_view(settings_tab, app)


 # note which are secondary tabs
SECONDARY_TABS = (club_details_tab, manage_club_tab, create_edit_club_tab)


# checks if tabs not actively open are "secondary" and should be hidden
def on_tab_changed(event):
    current_tab = notebook.select()
    for tab in SECONDARY_TABS:
        if str(tab) != current_tab:
            notebook.tab(tab, state="hidden")

# checks secondary tabs everytime tab switches
notebook.bind("<<NotebookTabChanged>>", on_tab_changed) 

# runs application
root.mainloop() 

