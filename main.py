import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Carleton Clubs")
root.geometry("1000x600")
root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)

#notebook and tabs
notebook = ttk.Notebook(root, padding=10)
notebook.grid(row=0, column=0, sticky="nsew")

discover_tab = ttk.Frame(notebook, padding=15)
map_tab = ttk.Frame(notebook, padding=15)
notifications_tab = ttk.Frame(notebook, padding=15)
profile_tab = ttk.Frame(notebook, padding=15)
settings_tab = ttk.Frame(notebook, padding=15)


notebook.add(discover_tab, text="Discover")
notebook.add(map_tab, text="Map")
notebook.add(notifications_tab, text="Notifications")
notebook.add(profile_tab, text="Profile + My Clubs")
notebook.add(settings_tab, text="Settings")


#TAB 1
#discover clubs
discover_tab.columnconfigure(0, weight=1)
discover_tab.rowconfigure(0, weight=1)

disacover_frame = ttk.Frame(discover_tab, padding=10)
disacover_frame.grid(row=0, column=0, sticky="nsew")
disacover_frame.columnconfigure(0, weight=1)
disacover_frame.rowconfigure(1, weight=1)

#TAB 2
#profile
profile_tab.columnconfigure(0, weight=1)
profile_tab.columnconfigure(1, weight=2)
profile_tab.rowconfigure(0, weight=1)

profile_frame = ttk.Frame(profile_tab, padding=10)
profile_frame.grid(row=0, column=0, sticky="nsew")

#my clubs
my_clubs_frame = ttk.Frame(profile_tab, padding=10)
my_clubs_frame.grid(row=0, column=1, sticky="nsew")
my_clubs_frame.columnconfigure(0, weight=1)
my_clubs_frame.rowconfigure(1, weight=1)





#=========Explore(Discover) page=========
discover_title = ttk.Label(disacover_frame, text="Discover", padding=5)
discover_title.grid(row=0, column=0, sticky="ew")
discover = ttk.Treeview(disacover_frame)
discover.grid(row=1, column=0, sticky="nsew")



#========profile==========
profile_card = ttk.Frame(profile_frame, padding=15, borderwidth=5, relief='solid')
profile_card.grid(row=0, column=0, sticky="nw")

Profile_title = ttk.Label(profile_card, text="Profile", padding = 20)
Profile_title.grid(row=0, column=0, sticky="new")

Profile_picture = ttk.Frame(profile_card, width=100, height=100, borderwidth=5, relief='solid')
Profile_picture.grid(row=1, column=0, sticky="ew")

info_frame = ttk.Frame(profile_card, padding=15)
info_frame.grid(row=2, column=0, sticky="nw")

Profile_name = ttk.Label(info_frame, text="Name here", padding = 10)
Profile_name.grid(row=2, column=0, sticky="ew")
edit_name_field = ttk.Entry(info_frame)
edit_name_field.grid(row=2, column=0, sticky="ew")
edit_name_field.grid_remove()
edit_name_button = ttk.Button(info_frame,text="Edit")
edit_name_button.grid(row=2, column=1, sticky="ew")

Profile_ID = ttk.Label(info_frame, text="student Id", padding = 10)
Profile_ID.grid(row=3, column=0, sticky="ew")
edit_ID_field = ttk.Entry(info_frame)
edit_ID_field.grid(row=3, column=0, sticky="ew")
edit_ID_field.grid_remove()
edit_ID_button = ttk.Button(info_frame,text="Edit")
edit_ID_button.grid(row=3, column=1, sticky="ew")

Profile_bio = ttk.Label(info_frame, text="Bio here", padding = 10)
Profile_bio.grid(row=4, column=0, sticky="ew")
edit_bio_field = ttk.Entry(info_frame)
edit_bio_field.grid(row=4, column=0, sticky="ew")
edit_bio_field.grid_remove()
edit_bio_button = ttk.Button(info_frame,text="Edit")
edit_bio_button.grid(row=4, column=1, sticky="ew")

memberships_title = ttk.Label(info_frame, text="Memberships", padding=5)
memberships_title.grid(row=5, column=0, sticky="ew")

memberships = ttk.Treeview(profile_frame, columns=("name","host"), height=2, show="headings")
memberships.heading("name", text="Name", anchor="w")
memberships.heading("host", text="Host", anchor="w")
memberships.column("name", width=100)
memberships.column("host", width=100)
memberships.grid(row=6, column=0)

#========my clubs========
clublist_title = ttk.Label(my_clubs_frame, text="My Clubs", padding=5)
clublist_title.grid(row=0, column=0, sticky="ew")
clublist = ttk.Treeview(my_clubs_frame)
clublist.grid(row=1, column=0)



#=========Functions===========
def edit_item(item,item_entry, button_val):
    if button_val.text == "Edit":
        item.grid_remove()
        item_entry.grid()
        item_entry.set(item.text)
        button_val.text="Save"
    else:
        newitem = item_entry.get()
        item.text = newitem
        item.grid()
        item_entry.grid_remove()
        button_val.text = "Edit"



#========actions========

edit_name_button.config(command=lambda b=edit_name_button: edit_item(Profile_name,edit_name_field, b))
edit_ID_button.config(command=lambda b=edit_ID_button: edit_item(Profile_ID,edit_ID_field, b))
edit_bio_button.config(command=lambda b=edit_bio_button: edit_item(Profile_bio,edit_bio_field, b))

root.mainloop()