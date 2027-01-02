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

        self.row=ctk.CTkFrame(self.main,fg_color="transparent")
        self.row.grid(row=4,column=0)
        self.formula=ctk.CTkLabel(self.row,text="(Split password group)%{KEY}  =",fg_color="white")
        self.formula.pack(side="left",padx=10)

        self.answer=ctk.CTkEntry(self.row,width=80,height=40,justify="center",border_color=PURPLE_DIM,fg_color=FIELD)
        self.answer.pack(side="left")

        self.answer.bind("<Return>",lambda e:self.apply())

        self.apply=ctk.CTkButton(self.row,text="Apply To The Table",font=("Helvetica",20,"bold"),command=self.apply,state="disabled",fg_color=PURPLE_DIM,hover_color=PURPLE,height=35)

        self.apply.grid(row=5,column=0,pady=10)

        self.status=ctk.CTkLabel(self.main,text="Start by splitting the password",font=("Helvetica",15),fg_color=TEXT_MUTED,wrap_length=450)
        self.status.grid(row=6,column=0)

        self.hint=ctk.CTkLabel(self.main,text="",font=("Helvetica",15),fg_color=TEXT_MUTED,wrap_length=450)
        self.hint.grid(row=7,column=0,pady=10)
    
        self.hint.btn=ctk.CTkButton(self.main,text="Hint",font=("Helvetica",25,"bold"),command=self.toggle_hint,fg_color=PURPLE_DIM,hover_color=PURPLE,height=35,width=100)
        self.hint.btn.grid(row=8,column=0,sticky="w")

        self.complete_btn = ctk.CTkButton(self.main, text="COMPLETE", font=("Helvetica", 14, "bold"), width=150, height=50, fg_color=FIELD, text_color="white", hover_color=PURPLE_DIM, state="disabled", command=self.complete)
        self.complete_btn.grid(row=8,column=1)

        self.table=ctk.CTkFrame(self.main,fg_color=PANEL,corner_radius=10)
        self.table.grid(row=1,column=1,rowspan=7,padx=(15,0),pady=10)
        self.hash=ctk.CTkLabel(self.table,text="Hashing Table",font=("Helvetica",20),fg_color=TEXT_MUTED)
        self.hash.grid(row=0,column=0,columnspan=2,pady=5)

        self.slots=[]
        for i in range(KEY):
            self.str1=ctk.CTkLabel(self.table,str(i),font=("Helvetica",15),fg_color=TEXT_MUTED)
            self.str1.grid(row=i+1,column=0)
            self.slot=ctk.CTkLabel(self.table,text="",fg_color=FIELD,corner_radius=6)
            self.slot.grid(row=i+1,column=1,padx=(0,10),pady=2)
            self.slots.append(self.slot)

        self.hint_visible=False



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
    s.run()import string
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

        self.row=ctk.CTkFrame(self.main,fg_color="transparent")
        self.row.grid(row=4,column=0)
        self.formula=ctk.CTkLabel(self.row,text="(Split password group)%{KEY}  =",fg_color="white")
        self.formula.pack(side="left",padx=10)

        self.answer=ctk.CTkEntry(self.row,width=80,height=40,justify="center",border_color=PURPLE_DIM,fg_color=FIELD)
        self.answer.pack(side="left")

        self.answer.bind("<Return>",lambda e:self.apply())

        self.apply=ctk.CTkButton(self.row,text="Apply To The Table",font=("Helvetica",20,"bold"),command=self.apply,state="disabled",fg_color=PURPLE_DIM,hover_color=PURPLE,height=35)

        self.apply.grid(row=5,column=0,pady=10)

        self.status=ctk.CTkLabel(self.main,text="Start by splitting the password",font=("Helvetica",15),fg_color=TEXT_MUTED,wrap_length=450)
        self.status.grid(row=6,column=0)

        self.hint=ctk.CTkLabel(self.main,text="",font=("Helvetica",15),fg_color=TEXT_MUTED,wrap_length=450)
        self.hint.grid(row=7,column=0,pady=10)
    
        self.hint.btn=ctk.CTkButton(self.main,text="Hint",font=("Helvetica",25,"bold"),command=self.toggle_hint,fg_color=PURPLE_DIM,hover_color=PURPLE,height=35,width=100)
        self.hint.btn.grid(row=8,column=0,sticky="w")

        self.complete_btn = ctk.CTkButton(self.main, text="COMPLETE", font=("Helvetica", 14, "bold"), width=150, height=50, fg_color=FIELD, text_color="white", hover_color=PURPLE_DIM, state="disabled", command=self.complete)
        self.complete_btn.grid(row=8,column=1)

        self.table=ctk.CTkFrame(self.main,fg_color=PANEL,corner_radius=10)
        self.table.grid(row=1,column=1,rowspan=7,padx=(15,0),pady=10)
        self.hash=ctk.CTkLabel(self.table,text="Hashing Table",font=("Helvetica",20),fg_color=TEXT_MUTED)
        self.hash.grid(row=0,column=0,columnspan=2,pady=5)

        self.slots=[]
        for i in range(KEY):
            self.str1=ctk.CTkLabel(self.table,str(i),font=("Helvetica",15),fg_color=TEXT_MUTED)
            self.str1.grid(row=i+1,column=0)
            self.slot=ctk.CTkLabel(self.table,text="",fg_color=FIELD,corner_radius=6)
            self.slot.grid(row=i+1,column=1,padx=(0,10),pady=2)
            self.slots.append(self.slot)

        self.hint_visible=False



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
