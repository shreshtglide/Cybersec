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
        self.on_complete = on_complete
        self.on_home = on_home
        self.pattern = self.make_pattern()
        self.encrypted = self.encrypt()
        self.ui()

    def make_pattern(self):
        if KEY < 2:
            return [0] * len(PASSWORD)
        stairs = list(range(KEY)) + list(range(KEY - 2, 0, -1))
        return [stairs[i % len(stairs)] for i in range(len(PASSWORD))]

    def encrypt(self):
        return "".join(PASSWORD[i] for k in range(max(KEY, 1))
                       for i in range(len(PASSWORD)) if self.pattern[i] == k)

    def clear_screen(self):
        for widget in self.app.winfo_children():
            widget.destroy()

    def ui(self):
        self.clear_screen()
        self.cells = []
        self.solved_cells = [False] * len(PASSWORD)
        self.solved = False
        self.hint_visible = False

        self.main = ctk.CTkFrame(self.app, fg_color="transparent")
        self.main.pack(expand=True, fill="both", pady=20, padx=20)

        self.header_frame = ctk.CTkFrame(self.main, fg_color="transparent")
        self.header_frame.pack(fill="x", pady=(0, 10))
        self.header_frame.grid_columnconfigure((0, 2), weight=1, uniform="side")
        self.header_frame.grid_columnconfigure(1, weight=0)

        if self.on_home:
            self.home_btn = ctk.CTkButton(self.header_frame, text="Home", font=("Helvetica", 12, "bold"), fg_color=FIELD, hover_color=PURPLE_DIM, text_color="white", height=30, width=90, command=self.on_home)
            self.home_btn.grid(row=0, column=0, sticky="w")

        self.title_btn = ctk.CTkButton(self.header_frame, text="Railfence", font=("Helvetica", 16, "bold"), fg_color=PANEL, hover_color=PURPLE_DIM, text_color="white", height=30, width=90)
        self.title_btn.grid(row=0, column=1)

        self.hint_btn = ctk.CTkButton(self.header_frame, text="Hint", font=("Helvetica", 12, "bold"), fg_color=PANEL, hover_color=PURPLE_DIM, text_color="white", height=30, width=90, command=self.toggle_hint)
        self.hint_btn.grid(row=0, column=2, sticky="e")

        self.info_frame = ctk.CTkFrame(self.main, fg_color="transparent")
        self.info_frame.pack(fill="x", padx=(0, 10))
        self.info_frame.grid_columnconfigure((0, 1), weight=1, uniform="info")

        self.pwd_label = ctk.CTkLabel(self.info_frame, text=f"PASSWORD={PASSWORD}", font=("Helvetica", 22, "bold"), text_color="white", anchor="w")
        self.pwd_label.grid(row=0, column=0, sticky="w", padx=10)

        self.key_label = ctk.CTkLabel(self.info_frame, text=f"KEY={KEY}", font=("Helvetica", 22, "bold"), text_color="white", anchor="e")
        self.key_label.grid(row=0, column=1, sticky="e", padx=10)

        self.footer_frame = ctk.CTkFrame(self.main, fg_color="transparent")
        self.footer_frame.pack(side="bottom", fill="x", pady=(10, 0))

        self.status = ctk.CTkLabel(self.footer_frame, text="Place each letter on the rails, then enter the final answer", font=("Helvetica", 14), text_color=TEXT_MUTED)
        self.status.pack(side="left")

        self.complete_btn = ctk.CTkButton(self.footer_frame, text="COMPLETE", font=("Helvetica", 14, "bold"), width=150, height=50, fg_color=FIELD, text_color="white", hover_color=PURPLE_DIM, state="disabled", command=self.complete)
        self.complete_btn.pack(side="right")

        self.answer_frame = ctk.CTkFrame(self.main, fg_color="transparent")
        self.answer_frame.pack(side="bottom", pady=(10, 0))
        self.answer_label = ctk.CTkLabel(self.answer_frame, text="FINAL ANSWER: ", font=("Helvetica", 14, "bold"), text_color="white")
        self.answer_label.pack(side="left", padx=(0, 10))

        self.answer_entry = ctk.CTkEntry(self.answer_frame, width=300, height=50, corner_radius=10, border_color=PURPLE_DIM, border_width=2, justify="center", font=("Courier", 18, "bold"), placeholder_text="Encrypted Password", text_color="white")
        self.answer_entry.pack(side="left")
        self.answer_entry.bind("<KeyRelease>", self.on_ans_type)
        self.answer_entry.bind("<Return>", lambda e: self.verify())

        self.verify_btn = ctk.CTkButton(self.answer_frame, text="VERIFY", font=("Helvetica", 12, "bold"), fg_color=PURPLE_DIM, text_color="white", hover_color=PURPLE, height=40, width=100, command=self.verify)
        self.verify_btn.pack(side="left", padx=(10, 0))

        self.hint_frame = ctk.CTkFrame(self.main, fg_color=PANEL, corner_radius=15, border_width=2, border_color=PURPLE_DIM)

        self.hint_text = ctk.CTkLabel(self.hint_frame, text=f"Write the password diagonally across {KEY} rails, going down "
                "then up. Then read each rail from left to right, top rail "
                "first, and join them to get the encrypted password.\nEg: TRIAL (key 2)"
                "\nRail 1: T . I . L"
                "\nRail 2: . R . A ."
                "\nEncrypted = TILRA", font=("Courier", 13), text_color=TEXT_MUTED, wraplength=600, justify="left")
        self.hint_text.pack(anchor="w", padx=15, pady=10)
        self.hint_frame.bind("<Configure>", lambda e: self.hint_text.configure(wraplength=max(200, e.width - 40)))

        self.rail_frame = ctk.CTkFrame(self.main, fg_color=PANEL, corner_radius=10)
        self.rail_frame.pack(expand=True, pady=(0, 5), fill="both")

        self.grid_frame = ctk.CTkFrame(self.rail_frame, fg_color="transparent")
        self.grid_frame.pack(expand=True, padx=10, pady=10)

        for i in range(len(PASSWORD)):
            cell = ctk.CTkEntry(self.grid_frame, width=50, height=50, corner_radius=10, border_color=PURPLE_DIM, border_width=2, justify="center", font=("Helvetica", 18, "bold"))
            cell.grid(row=self.pattern[i], column=i, padx=6, pady=10)
            cell.bind("<KeyRelease>", lambda e, k=i: self.on_cell(k))
            self.cells.append(cell)

        self.cells[0].focus_set()

    def toggle_hint(self):
        self.hint_visible = not self.hint_visible
        if self.hint_visible:
            self.hint_frame.pack(fill="x", pady=(0, 10), before=self.rail_frame)
        else:
            self.hint_frame.pack_forget()

    def on_cell(self, i):
        if self.solved_cells[i]:
            return

        cell = self.cells[i]
        letters = [c for c in cell.get().upper() if c in ALPHABET]
        cell.delete(0, "end")

        if not letters:
            cell.configure(border_color=PURPLE_DIM)
            return

        letter = letters[-1]
        cell.insert(0, letter)

        if letter != PASSWORD[i]:
            cell.configure(border_color=BAD, text_color=BAD)
            self.status.configure(text=f"Letter {i+1} placed incorrectly", text_color=BAD)
            return

        self.solved_cells[i] = True
        cell.configure(border_color=GOOD, text_color=GOOD, state="disabled")
        self.status.configure(text=f"Letter {i+1} placed correctly", text_color=GOOD)

        if all(self.solved_cells):
            self.status.configure(text="Placed all letters. Now enter the final answer", text_color=GOOD)
            self.answer_entry.focus_set()
            return

        # jump to the next unsolved cell, wrapping around to the start
        for step in range(1, len(self.cells)):
            j = (i + step) % len(self.cells)
            if not self.solved_cells[j]:
                self.cells[j].focus_set()
                break

    def on_ans_type(self, event=None):
        if self.solved:
            return
        current = self.answer_entry.get()
        text = "".join(c for c in current.upper() if c in ALPHABET)
        if text != current:
            self.answer_entry.delete(0, "end")
            self.answer_entry.insert(0, text)
        if event and event.keysym not in ("Return", "KP_Enter"):
            self.answer_entry.configure(border_color=PURPLE_DIM)

    def verify(self):
        if self.solved:
            return
        if not all(self.solved_cells):
            self.status.configure(text="Enter all letters in the rails", text_color=BAD)
            return

        guess = self.answer_entry.get().strip().upper()
        if not guess:
            self.status.configure(text="Enter answer first", text_color=BAD)
            return

        if guess == self.encrypted:
            self.solved = True
            self.answer_entry.configure(border_color=GOOD, text_color=GOOD, state="disabled")
            self.verify_btn.configure(state="disabled")
            self.status.configure(text="Congratulations! Cipher cracked, Password encrypted", text_color=GOOD)
            self.complete_btn.configure(state="normal", fg_color=PURPLE)
        else:
            self.answer_entry.configure(border_color=BAD)
            self.status.configure(text="Not quite, incorrect. Check the rail order in the hint", text_color=BAD)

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
