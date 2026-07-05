"""成阵（三邪）算法测试程序入口。"""

import tkinter as tk

import customtkinter as ctk

from board.gui import BoardPanel

APP_NAME = "成阵（三邪）算法测试"

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")


class SanchenTestApp(ctk.CTk):
    def __init__(self) -> None:
        super().__init__()
        self.title(APP_NAME)
        self.geometry("620x720")
        self.minsize(580, 680)

        board_host = tk.Frame(self, bg="#f5f0e6")
        board_host.pack(fill="both", expand=True, padx=16, pady=16)
        self.board_panel = BoardPanel(board_host, cell_size=88)
        self.board_panel.pack(expand=True)


if __name__ == "__main__":
    app = SanchenTestApp()
    app.mainloop()
