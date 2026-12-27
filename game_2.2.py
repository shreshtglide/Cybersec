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
        self.pattern=self.make_pattern()
        self.answer=self.encrypt()
        self.ui()

    def make_pattern(self):
        if KEY<2:
            return[0]*PASSWORD
        self.stairs=list(range(KEY))+list(range(KEY-2,0,-1))
        return[self.stairs[i%len(self.stairs)]for i in range(len(PASSWORD))]

    def encrypt(self):
        return"".join(PASSWORD[i]for k in range(KEY)  for i in range(len(PASSWORD))if self.pattern[i]==k)

    def clear_screen(self):
        for widget in self.app.winfo_children():
            widget.destroy()

    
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

        self.answer_frame=ctk.CTkFrame(self.main,fg_color="transparent")
        self.answer_frame.pack(side="bottom",pady=(10,0))
        self.answer_label=ctk.CTkLabel(self.answer_frame,text="FINAL ANSWER: ",font=("Helvetica",14,"bold"),text_color="white")
        self.answer_label.pack(side="left",padx=(0,10))

        self.answer=ctk.CTkEntry(self.answer_frame,width=300,height=50,corner_radius=10,border_color=PURPLE_DIM,border_width=2,justify="center",font=("Courier",18,"bold"),placeholder_text="Encrypted Password",text_color="white")
        self.answer.pack(side="left")

        self.answer.bind("<KeyRelease>",self.on_ans_type())
        self.answer.bind("<Return>",lambda e:self.verify())

        self.verify_btn=ctk.CTkButton(self.answer_frame,text="VERIFY",font=("Helvetica",12,"bold"),fg_color=PURPLE_DIM,text_color="white",hover_color=PURPLE,height=40,width=100,command=self.verify)
        self.verify_btn.pack(side="left",padx=(10,0))

        self.hint_frame=ctk.CTkFrame(self.main,fg_color=PANEL,corner_radius=15,border_width=2,border_color=PURPLE_DIM)


        self.hint_text=ctk.CTkLabel(self.hint_frame,text=f"Write the password diagonally across {KEY} rails, going down "
                "then up. Then read each rail from left to right, top rail "
                "first, and join them to get the encrypted password. \nEg: TRIAL"
                "\nRail 1: T . . . I . . . A . . .\nRail 2: . R    A    L .\nEncrypted = TILRA",font=("Helvetica",14),text_color=TEXT_MUTED,wraplength=600,justify="left")

        self.hint_text.pack(anchor="w",padx=15,pady=(10,0))

        self.hint_frame.bind("<Configure>",lambda e: self.hint_text.configure(wraplength=max(200,e.width-40)))


        self.rail_frame=ctk.CTkFrame(self.main,fg_color=PANEL,corner_radius=10)
        self.rail_frame.pack(expand=True,pady=(0,5),fill="both")

        self.grid_frame=ctk.CTkFrame(self.rail_frame,fg_color="transparent")
        self.grid_frame.pack(expand=True,padx=10,pady=10)

        for i in range(len(PASSWORD)):
            self.cell=ctk.CTkEntry(self.grid_frame,width=50,height=50,corner_radius=10,border_color=PURPLE_DIM,border_width=2,justify="center",font=("Helvetica",18,"bold"))

            self.cell.grid(row=self.pattern[i],column=i,padx=6,pady= 10)
            self.cell.bind("<KeyRelease>",lambda e,k=i:self.on_cell(k))

            self.cells.append(self.cell)

        self.cells[0].focus_set()


        self.hint_visible = False

    def toggle_hint(self):
        self.hint_visible = not self.hint_visible
        if self.hint_visible:
            self.hint_frame.pack(fill="x", pady=(0, 10), before=self.rail_frame)
        else:
            self.hint_frame.pack_forget()   

    def on_cell(self,i):
        self.cell=self.cells[i]
        self.letters=[c for c in  self.cell.get().upper() if c in ALPHABET]

        self.cell.delete(0,"end")

        if not self.letters:
            self.cell.configure(border_color=PURPLE_DIM)
            return

        self.letter=self.letters[-1]

        self.cell.insert(0,self.letter)

        if self.letter==PASSWORD[i]:
            self.solved[i]=True

            self.cell.configure(border_color=GOOD,text_color=GOOD,state="disabled")

            self.status.configure(text=f"Letter {i+1} placed correctly",text_color=GOOD)

            for j in range(i+1,len(self.cells)):
                if not self.solved[j]:
                    self.cells[j].focus_set()
                    break

            if all(self.solved):
                self.status.configure(text="Placed all letters. Now enter the final answer",text_color=GOOD)

                self.answer.focus_set()

        else:
            self.cell.configure(border_color=BAD,text_color=BAD)
            
            self.status.configure(text=f"Letter {i+1} placed incorrectly",text_color=BAD)

    def on_ans_type(self,_event=None):
        if self.solved:
            return
        self.text="".join(c for c in  self.answer.get().upper() if c in ALPHABET)
        self.answer.delete(0,"end")
        self.answer.insert(0,self.text)
        self.answer.configure(border_color=PURPLE_DIM)

    def verify(self):
        if self.solved:
            return
        if not all(self.solved):
            self.status.configure(text="Enter all letters in the rails",text_color=BAD)
            return

        self.temp=self.answer.get()
        if not self.temp.strip():
            self.status.configure(text="Enter answer first",text_color=BAD)

        if self.temp.strip().upper()==self.answer:
            self.solved=True
            self.answer.configure(border_color=GOOD,text_color=GOOD,state="disabled")

            self.verify.configure(state="disabled")
            
            self.status.configure(text="Congratulations! Cipher cracked, Password encrypted",text_color=GOOD)
            self.complete.configure(state="normal",fg_color=PURPLE)

        else:
            self.answer.configure(border_color=BAD)
            self.status.configure(text="Not quite, incorrect. Check the rail order in the hint",text_color=BAD)

    def complete(self):
        if self.on_complete:
            self.clear_screen()
            self.on_complete(self.app)
        else:
            self.app.destroy()
    
    def run(self):
        self.app.mainloop()
    
    
if __name__ == "__main__":
    s = RailfenceCipher()
    s.run()
    


