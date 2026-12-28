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

PASSWORD = "Static"
KEY = 10
SIZE=2



class Hashing:

    def __init__(self, master=None, on_complete=None, on_home=None):
        self.app = master if master else ctk.CTk()
        self.app.geometry("900x560")
        self.app.minsize(700, 500)
        self.app.title("Hashing Game")
        self.app.configure(fg_color=BG)
        self.on_complete = on_complete
        self.on_home = on_home
        self.groups=[PASSWORD[i:i+SIZE]for i in range(0,len(PASSWORD),SIZE)]
        self.table=[None]*KEY
        self.step=-1
        self.ui()

def ui(self):
    self.clear_screen()
    self.main = ctk.CTkFrame(self.app, fg_color="transparent")
    self.main.pack(expand=True, fill="both", pady=15, padx=20)

    self.main.grid_columnconfigure(0,weight=1)
    self.main.grid_rowconfigure(6,weight=1)
    
    self.hashing = ctk.CTkLabel(self.main, text="HASHING", font=("Helvetica", 28, "bold"), text_color="white", anchor="w",corner_radius=2,fg_color=PANEL,width=200,height=45)
    self.hashing.grid(row=0, column=0, columspan=2 )

    if self.on_home:
        self.home_btn = ctk.CTkButton(self.main, text="Home", font=("Helvetica", 12, "bold"), fg_color=FIELD, hover_color=PURPLE_DIM, text_color="white", height=30, width=90, command=self.on_home)
        self.home_btn.grid(row=0, column=0, sticky="w")

    self.password= ctk.CTkLabel(self.main, text=f"PASSWORD:{PASSWORD}  KEY: {KEY}", font=("Helvetica", 20, "bold"), text_color="white", anchor="w",corner_radius=2,fg_color=PANEL,width=200,height=45)
    self.password.grid(row=1, column=0,pady=15,padx=10 )

    self.split_btn = ctk.CTkButton(self.main, text="SPLIT PASSWORD", font=("Helvetica", 16, "bold"), fg_color=PANEL, hover_color=PURPLE_DIM, text_color="white", height=30, width=150)
    self.split_btn.grid(row=2, column=0)
    self.parts=ctk.CTkLabel(self.main,text="",font=('Helvetica',20),fg_color=PURPLE)
    self.parts.grid(row=3,column=0,pady=10)


def toggle_hint(self):
    self.hint_visible = not self.hint_visible
    self.update_hint()
    

def complete(self):
    if self.on_complete:
        self.clear_screen()
        self.on_complete(self.app)
    else:
        self.app.destroy()

def run(self):
    self.app.mainloop()


if __name__ == "__main__":
    s = Hashing()
    s.run()
