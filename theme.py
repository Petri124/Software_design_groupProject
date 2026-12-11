from tkinter import ttk
from dataclasses import dataclass

def apply_theme(root):
    style = ttk.Style(root)
    style.theme_use("clam")
    style.configure("TFrame", padding=4)
    style.configure("TLabel", font=("Arial", 10))
    style.configure("Title.TLabel", font=("Arial", 16, "bold"))
    style.configure("CardTitle.TLabel", font=("Arial", 11, "bold"))
    style.configure("TButton", font=("Arial", 10), padding=5)





@dataclass
class Theme:
    font:str
    font_size:str
    titleSize:int
    cardTitleSize:int
    textSize:int
    language:str
    timezone:str
    colormode:str

    def apply(self):
        style = ttk.Style()
        style.theme_use(self.colormode)
        style.configure("TFrame", padding=4)
        style.configure("TLabel", font=(self.font, self.textSize))
        style.configure("Title.TLabel", font=(self.font, self.titleSize, "bold"))
        style.configure("CardTitle.TLabel", font=(self.font, self.cardTitleSize, "bold"))
        style.configure("TButton", font=(self.font, self.textSize), padding=5)


Current_theme = Theme("Arial","Medium",16,11,10,"English","Toronto(EST)","clam")