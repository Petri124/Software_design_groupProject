import tkinter as tk
from tkinter import ttk, messagebox
from theme import Theme, Current_theme
from models import StudentProfile, Current_User

def build_settings_view(parent, app):
    parent.columnconfigure(0, weight=1)
    parent.rowconfigure(0, weight=1)
    parent.rowconfigure(1, weight=8)

    page_title = ttk.Label(parent, text="Settings")
    page_title.grid(row=0, column=0, sticky="nsew")
    content_frame = ttk.Frame(parent, padding=10)
    content_frame.grid(row=1, column=0, sticky="nsew")

    settings_title_label = ttk.Label(content_frame, text="Accessibility and region")
    settings_title_label.grid(row=0, column=0)
    style_settings_frame = ttk.Frame(content_frame, padding=5)
    style_settings_frame.grid(row=1,column=0)

    password_change_label = ttk.Label(content_frame, text="change password")
    password_change_label.grid(row=0,column=1)
    password_change_frame = ttk.Frame(content_frame, padding=5)
    password_change_frame.grid(row=1,column=1)

    #======style frame=======
    fontLabel = ttk.Label(style_settings_frame, text="Font")
    fontLabel.grid(row=0,column=0, sticky="nw")
    font_options = ["Arial"]
    font_change = ttk.Combobox(style_settings_frame, values=font_options, state="readonly",width=90)
    font_change.set(Current_theme.font)
    font_change.grid(row=1, column=0,padx=20, pady=10,sticky="nw")

    textLabel = ttk.Label(style_settings_frame, text="Text Size")
    textLabel.grid(row=2, column=0, sticky="nw")
    textSize_options = ["Small","Medium","Large"]
    textSize_change = ttk.Combobox(style_settings_frame, values=textSize_options, state="readonly", width=90)
    textSize_change.set(Current_theme.font_size)
    textSize_change.grid(row=3,column=0,padx=20, sticky="nw", pady=10)

    themeLabel = ttk.Label(style_settings_frame, text="Theme")
    themeLabel.grid(row=4, column=0, sticky="nw")
    theme_options = ["clam","alt","default","classic"]
    theme_change = ttk.Combobox(style_settings_frame, values=theme_options, state="readonly", width=90)
    theme_change.set(Current_theme.colormode)
    theme_change.grid(row=5,column=0,padx=20, sticky="nw", pady=10)

    languageLabel = ttk.Label(style_settings_frame, text="Language")
    languageLabel.grid(row=6, column=0, sticky="nw")
    language_options = ["English","French"]
    language_change = ttk.Combobox(style_settings_frame, values=language_options, state="readonly", width=90)
    language_change.set(Current_theme.language)
    language_change.grid(row=7,column=0,padx=20, sticky="nw", pady=10)

    timezoneLabel = ttk.Label(style_settings_frame, text="Timezone")
    timezoneLabel.grid(row=8, column=0, sticky="nw")
    timezone_options = ["Toronto(EST)","Newfoundland(NST)","Halifax(AST)","Winnipeg(CDT)","Edmonton(MDT)","Vancouver(PDT)"]
    timezone_change = ttk.Combobox(style_settings_frame, values=timezone_options,state="readonly", width=90)
    timezone_change.set(Current_theme.timezone)
    timezone_change.grid(row=9,column=0,padx=20, sticky="nw", pady=10)

    save_changes = tk.Button(style_settings_frame, text="Save changes")
    save_changes.grid(row=10,column=0,padx=20, pady=10, sticky="nw")

    #======change password=========
    curr_pass_label= ttk.Label(password_change_frame, text="Current password")
    curr_pass_label.grid(row=0, column=0, sticky="nw")
    curr_pass = ttk.Entry(password_change_frame, width=30)
    curr_pass.grid(row=1,column=0,padx=20, pady=10)


    new_pass_label = ttk.Label(password_change_frame, text="New password")
    new_pass_label.grid(row=2, column=0, sticky="nw")
    new_pass = ttk.Entry(password_change_frame, width=30)
    new_pass.grid(row=3, column=0, padx=20, pady=10)

    confnew_pass_label = ttk.Label(password_change_frame, text="Confirm password")
    confnew_pass_label.grid(row=4, column=0, sticky="nw")
    confnew_pass = ttk.Entry(password_change_frame, width=30)
    confnew_pass.grid(row=5, column=0, padx=20, pady=10)

    status = tk.Label(password_change_frame, text="Status")
    status.grid(row=6, column=0, padx=20, pady=10, sticky="nw")
    status.grid_remove()

    update_button = tk.Button(password_change_frame, text="Update password")
    update_button.grid(row=7, column=0, padx=20, pady=10, sticky="nw")
    forgot_pass = tk.Button(password_change_frame, text="Forgot password")
    forgot_pass.grid(row=8, column=0, padx=20, pady=10, sticky="nw")
    log_out = tk.Button(password_change_frame, text="Log out")
    log_out.grid(row=9, column=0, padx=20, pady=10, sticky="nw")

    # =======Functions========
    def toggle_forgot_pass():
        messagebox.showinfo(
            "password hint",
            f"hint: {Current_User.pass_hint}"
        )

    def toggle_change_pass():
        new_password = new_pass.get()
        current_password = curr_pass.get()
        if current_password != Current_User.password:
            messagebox.showerror(
                "Error",
                "password incorrect, please enter correct password before attempting to change it"
            )
        else:
            if new_password == confnew_pass.get():
                Current_User.change_password(new_password)
                curr_pass.delete(0, "end")
                new_pass.delete(0, "end")
                confnew_pass.delete(0, "end")
                status.config(text="Password changed")
                status.grid()
                parent.after(3000, status.grid_remove)
            else:
                messagebox.showerror(
                    "Error",
                    "Password did not match"
                )

    def toggle_save_changes():
        Current_theme.font = font_change.get()
        if textSize_change.get() == "Large":
            Current_theme.titleSize = 24
            Current_theme.cardTitleSize = 16
            Current_theme.textSize = 14
        if textSize_change.get() == "Medium":
            Current_theme.titleSize = 16
            Current_theme.cardTitleSize = 11
            Current_theme.textSize = 10
        if textSize_change.get() == "Small":
            Current_theme.titleSize = 12
            Current_theme.cardTitleSize = 9
            Current_theme.textSize = 6
        Current_theme.colormode = theme_change.get()
        Current_theme.language = language_change.get()
        Current_theme.timezone = timezone_change.get()

        Current_theme.apply()

    forgot_pass.config(command=toggle_forgot_pass)
    update_button.config(command=toggle_change_pass)
    save_changes.config(command=toggle_save_changes)