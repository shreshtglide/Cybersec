import customtkinter as ctk
import tkinter as tk
import string
ctk.set_appearance_mode("dark")

PURPLE, PURPLE_DIM, BG, PANEL, FIELD, TEXT_MUTED,GOOD,BAD = "#B57BFF", "#7A4FCC", "#120B1E", "#1D1330", "#2A1D45", "#9A8FB5","#6EE7A8","#FF6B8A"

PASSWORD="CYBER"
KEY="3"
ALPHABET=string.ascii_uppercase

class Substitution:

    def __init__(self, master=None,on_complete=None):
        self.app = master if master else ctk.CTk()
        self.app.geometry("900x560")
        self.app.minsize(700, 460)
        self.app.title("Substition Cipher Game")
        self.app.configure(fg_color=BG)
        self.ui()
        self.entries=[]
        self.hint_visible=False
        self.on_complete=on_complete
        self.shift=KEY%26
        self.cipher=ALPHABET[self.shift:]+ALPHABET[:self.shift]
        self.table=str.maketrans(ALPHABET,self.cipher)
        self.answer=self.password.translate(self.table)
        self.solved=[False]*len(PASSWORD)
    def ui(self):
        self.clear_screen()
        self.main=ctk.CTkFrame(self.app,fg_color="transparent")
        self.main.pack(expand=True,fill="both")
        self.frame1=ctk.CTkFrame(self.main,fg_color="transparent")
        self.frame1.pack(fill="x",pady=(0,15))
        
        self.title_btn = ctk.CTkButton(self.main, text="SUBSTITUTION", font=("Helvetica", 16, "bold"), fg_color=PANEL, text_color="white", hover=False, height=40, width=200)
        self.title_btn.pack(side="left", expand=True, anchor="center")
        
        self.hint_btn = ctk.CTkButton(self.main, text="Hint", font=("Helvetica", 12, "bold"), fg_color=PANEL, text_color="white", hover=True, height=25, width=100,command=self.toggle_hint)
        self.title_btn.place(relx=1,rely=0, anchor="ne")

        self.info_frame=ctk.CTkFrame(self.main,fg_color="transparent")
        self.info_frame.pack(side="left", expand=True, anchor="center")
        self.info_frame.grid_columnconfigure((0,1),weight=1,uniform="self.info_frame")

        self.pwd_label=ctk.CTkLabel(self.info_frame,text=f"PASSWORD={PASSWORD}",font=("Helvetica",25),text_color="white",anchor="w")
        self.pwd_label.grid(row=0,column=0, sticky="w")
        
        self.key_label=ctk.CTkLabel(self.info_frame,text=f"KEY={KEY}",font=("Helvetica",25),text_color="white",anchor="w")
        self.key_label.grid(row=0,column=1, sticky="w")

        self.hint_frame=ctk.CTkFrame(self.main,fg_color=PANEL,corner_radius=15,border_width=2,border_color=PURPLE_DIM)

        self.hint_text=ctk.CTkLabel(self.hint_frame,text="Each letter moves {KEY} places forward (after Z it wraps to A).",font=("Helvetica",14),font_color=TEXT_MUTED)
        self.hint_text.pack(anchor="w",padx=15,pady=(10,5))


        self.text=ctk.CTkLabel(self.hint_frame,text=f"Plain   {' '.join(ALPHABET)}\nCipher  {' '.join(self.cipher)}",font=("Helvetica",14),font_color=TEXT_MUTED)
        self.text.pack(anchor="w",padx=15,pady=(10,5))

        self.row_frame=ctk.CTkFrame(self.main,fg_color="transparent")
        self.row_frame.pack(expand=True,fill="both")

        for i,letter in enumerate(PASSWORD):
            self.row=ctk.CTkFrame(self.row_frame,fg_color=PANEL,corner_radius=10)
            self.row.pack(fill="x",pady=5,ipady=5)
            self.row.columnconfigure((0,2),weight=3,uniform="row")
            self.row.columnconfigure(1,weight=1,uniform="row")

            self.left=ctk.CTkFrame(self.row,fg_color="transparent")
            self.left.grid(row=0,column=0,sticky="w",padx=20)

            self.l1=ctk.CTkLabel(self.left,text=f"Letter{i+1}: Before Encryption",font=("Helvetica",14),text_color="white")
            self.l1.pack(side="left")
            
            self.l2=ctk.CTkLabel(self.left,text=letter,font=("Helvetica",20,"bold"),text_color="white",width=45,height=35,corner_radius=5,fg_color=FIELD,text_color=PURPLE)
            self.l2.pack(side="left",pady=(10,0))

            self.midlabel=ctk.CTkLabel(self.row,text="→",font=("Helvetica",25,"bold"),text_color=PURPLE)
            self.midlabel.grid(row=0,column=1)

            self.rightframe=ctk.CTkFrame(self.row,fg_color="transparent")
            self.rightframe.grid(row=0,column=2,sticky="e",padx=20)

            self.a1=ctk.CTkLabel(self.rightframe,text="After Encryption",font=("Helvetica",14),text_color="white")
            self.a1.pack(side="left")

            self.entry=ctk.CTkEntry(self.rightframe,width=50,height=40,corner_radius=10,border_color=PURPLE_DIM,border_width=2,justify="center")
            self.entry.pack(side="left",pady=(10,0))

            self.entry.bind("<KeyRelease>",lambda e,k=i: self.check_letter(k))

            self.entries.append()

        self.footer=ctk.CTkFrame(self.main,fg_color="transparent") 
        self.footer.pack(fill="x",pady=(10,0))

        self.c1=ctk.CTkLabel(self.footer,text="Encrypt each letter using the key",font=("Helvetica",14),text_color=TEXT_MUTED)
        self.c1.pack(side="left")

        self.c2=ctk.CTkButton(self.footer,text="COMPLETE",width=150,height=50,text_color="white",fg_color=FIELD,hover_color=PURPLE_DIM,command=self.complete,state="disabled",font=("Helvetica",14,"bold"))
        self.c2.pack(side="right")

        self.entries[0].focus_set()

    def toggle_hint(self):
        self.hint_visible=not self.hint_visible 
        if self.hint_visible:
            self.info_frame.pack(fill="x",pady=(0,10),before=self.row_frame)
            

        else:
            self.info_frame.pack_forget()

    def check_letter(self,i):
        entry=self.entries[i]
        letter=[c for c in entry.get().upper() if c in ALPHABET]
        entry.delete(0,"end")
        if not letter:
            entry.configure(border_color=PURPLE_DIM)
            return
        l=letter[-1]
        entry.insert(0,l)
        if l==self.answer[i]:
            self.solved[i]=True
            entry.configure(border_color=GOOD,text_color=GOOD,state="disabled")
            self.c1.configure(text="Correct",text_color=GOOD)

            for j in range(i+1,len(self.entries)):
                if not self.solved[j]:
                    self.entries[j].focus_set()
                    break

            if all(self.solved):
                self.c1.configure(text="Cipher Cracked, Password encrypted.",text_color=GOOD)

                self.c2.configure(state="normal",fg_color=PURPLE)

        else:
            entry.configure(border_color=BAD)
            self.c1.configure(text="Not quite. Check the cipher alphabets in the hint",text_color=BAD)

    def complete(self):
        if self.on_complete:
            self.clear_screen()
            self.on_complete(self.app)
        else:
            self.app.destroy()
    
    def run(self):
        self.app.mainloop()
            
            
if __name__ == "__main__":
    s = Substitution()
    s.run()

        


            