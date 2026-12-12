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

        self.header_frame.pack(fill="x",pady=(0,10))

        self.header_frame.grid_columnconfigure((0,2),weight=1,uniform="side")
        self.header_frame.grid_columnconfigure(1,weight=0)

        if self.on_home:
            self.home_btn=ctk.CTkButton(self.header_frame,text="Home",font=("Helvetica",12,"bold"),fg_color=FIELD,hover_color=PURPLE_DIM,text_color="white",height=30,width=90,command=self.on_home)
            self.home_btn.grid(row=0,column=0,sticky="w")
            
        self.title_btn=ctk.CTkButton(self.header_frame,text="Railfence",font=("Helvetica",16,"bold"),fg_color=PANEL,hover_color=PURPLE_DIM,text_color="white",height=30,width=90)
        self.title_btn.grid(row=0,column=1)

        self.hint_btn=ctk.CTkButton(self.header_frame,text="Hint",font=("Helvetica",12,"bold"),fg_color=PANEL,hover_color=PURPLE_DIM,text_color="white",height=30,width=90,command=self.toggle_hint)
        self.title_btn.grid(row=0,column=2,sticky="e")

        self.info_frame=ctk.CTkFrame(self.main,fg_color="transparent")
        self.info_frame.pack(fill="x",padx=(0,10))
        self.info_frame.grid_columnconfigure((0,1),weight=1,uniform="info")

        self.pwd_label=ctk.CTkLabel(self.info_frame,text=f"PASSWORD={PASSWORD}",font=("Helvetica",22,"bold"),text_color="white",anchor="w")
        self.pwd_label.grid(row=0,column=0,sticky="w",padx=10)
            
        self.key_label=ctk.CTkLabel(self.info_frame,text=f"KEY={KEY}",font=("Helvetica",22,"bold"),text_color="white",anchor="e")
        self.key_label.grid(row=0,column=1,sticky="e",padx=10)

        self.footer_frame=ctk.CTkFrame(self.main,fg_color="transparent")
        self.footer_frame.pack(side="bottom",fill="x",pady=(10,0))

        self.status=ctk.CTkLabel(self.footer_frame,text="Place each letter on the rails, then enter the final answer",font=("Helvetica",14),text_color=TEXT_MUTED)
        self.status.pack(side="left")

        self.complete_btn=ctk.CTkButton(self.footer_frame,text="COMPLETE",font=("Helvetica",14,"bold"),width=150,height=50,fg_color=FIELD,text_color="white",hover_color=PURPLE_DIM,status="disabled",command=self.complete)
        self.complete_btn.pack(side="right")

