import string
import tkinter as tk
import customtkinter as ctk

ctk.set_appearance_mode("dark")

PURPLE, PURPLE_DIM, BG, PANEL, FIELD, TEXT_MUTED, GOOD, BAD = (
    "#B57BFF",
    "#7A4FCC",
    "#120B1E",
    "#1D1330",
    "#2A1D45",
    "#9A8FB5",
    "#6EE7A8",
    "#FF6B8A",
)

PASSWORD = "CYBERSEC"
KEY = 2
ALPHABET = string.ascii_uppercase


class RailfenceCipher:

    def __init__(self, master=None, on_complete=None, on_home=None):
        self.app = master if master else ctk.CTk()
        self.app.geometry("900x560")
        self.app.minsize(700, 460)
        self.app.title("Railfence Cipher Game")
        self.app.configure(fg_color=BG)
        self.on_compelete=on_complete
        self.on_home=on_home
        self.ui()
    
    def ui(self):
        self.clear_screen()
        self.cells=[]
        self.main=ctk.CTkFrame(self.app,fg_color="transparent")
        self.main.pack(expand=True,fill="both",pady=20,padx=20)

        self.header_frame=ctk.CTkFrame(self.main,fg_color="transparent")

        self.header.pack(fill="x",pady=(0,10))

        
