import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Carleton Club Finder")
root.geometry("1000x600")

#explore clubs
Rt_frame = ttk.Frame(root, padding=15)
Rt_frame.grid(row=0, column=2)

#my clubs
cen_frame = ttk.Frame(root, padding=15)
cen_frame.grid(row=0, column=1)

#profile
Lt_frame = ttk.Frame(root, padding=15)
Lt_frame.grid(row=0, column=0)



root.columnconfigure(0, weight=1)
root.columnconfigure(1, weight=1)
root.columnconfigure(2, weight=1)
root.rowconfigure(0, weight=1)

#========profile==========
profile_frame = ttk.Frame(Lt_frame, padding=15, borderwidth=5, relief='solid')
profile_frame.grid(row=0, column=0, sticky="nw")

Profile_title = ttk.Label(profile_frame, text="Profile", padding = 20)
Profile_title.grid(row=0, column=0, sticky="new")

Profile_picture = ttk.Frame(profile_frame, width=100, height=100, borderwidth=5, relief='solid')
Profile_picture.grid(row=1, column=0, sticky="ew")

Profile_name = ttk.Label(profile_frame, text="Name here", padding = 10)
Profile_name.grid(row=2, column=0, sticky="ew")

Profile_ID = ttk.Label(profile_frame, text="student Id", padding = 10)
Profile_ID.grid(row=3, column=0, sticky="ew")

profile_bio = ttk.Label(profile_frame, text="Bio here", padding = 10)
profile_bio.grid(row=4, column=0, sticky="ew")

memberships_title = ttk.Label(profile_frame, text="Memberships", padding=5)
memberships_title.grid(row=5, column=0, sticky="ew")
memberships = ttk.Treeview(profile_frame, height=2)
memberships.grid(row=6, column=0)

#========my clubs========
clublist_title = ttk.Label(cen_frame, text="My Clubs", padding=5)
clublist_title.grid(row=0, column=0, sticky="ew")
clublist = ttk.Treeview(cen_frame)
clublist.grid(row=1, column=0)

#=========Explore page=========
explore_title = ttk.Label(Rt_frame, text="Explore Clubs", padding=5)
explore_title.grid(row=0, column=0, sticky="ew")
explore = ttk.Treeview(Rt_frame)
explore.grid(row=1, column=0)
root.mainloop()