"""Tkinter 界面：成阵（三邪）算法测试画布。"""

import tkinter as tk
from tkinter import font as tkfont
from tkinter import messagebox

from board.model import (
    LINE_LENGTH,
    OFF,
    ON,
    SIZE,
    check_sanchen,
    create_empty_board,
    get_lit_cells,
    toggle_cell,
)

COLOR_TITLE = "#3d2f0a"
COLOR_SUBTITLE = "#8a7340"
COLOR_FRAME = "#6b4f1d"
COLOR_CELL = "#dcb35c"
COLOR_CELL_LIT = "#2a6fdb"
COLOR_CELL_LIT_BORDER = "#1a4a9e"
COLOR_LEGEND = "#5c4a1f"
COLOR_HINT = "#a89870"
COLOR_SANCHEN = "#d23f31"
COLOR_PAGE_BG = "#f5f0e6"

CELL_SIZE = 96
CELL_GAP = 4
PIECE_MARGIN = 0.11

SANCHEN_MESSAGE = "成阵（三邪）"


class BoardPanel(tk.Frame):
    """极简测试面板：点击点亮/熄灭格子，恰好 3 格成阵时弹窗。"""

    def __init__(self, master: tk.Misc, *, cell_size: int = CELL_SIZE) -> None:
        super().__init__(master, bg=COLOR_PAGE_BG)
        self.cell_size = cell_size
        self.size = SIZE
        self.board = create_empty_board(self.size)
        self.sanchen_line: list[tuple[int, int]] | None = None

        self._title_font = tkfont.Font(family="Microsoft YaHei UI", size=16, weight="bold")
        self._subtitle_font = tkfont.Font(family="Microsoft YaHei UI", size=10)
        self._body_font = tkfont.Font(family="Microsoft YaHei UI", size=10)
        self._hint_font = tkfont.Font(family="Microsoft YaHei UI", size=9)
        self._status_font = tkfont.Font(family="Microsoft YaHei UI", size=12, weight="bold")

        self._cell_canvases: list[list[tk.Canvas]] = []
        self._build_ui()
        self._render_board()
        self._refresh_status()

    def _build_ui(self) -> None:
        pad = 16
        container = tk.Frame(self, bg=COLOR_PAGE_BG, padx=pad, pady=pad)
        container.pack()

        header = tk.Frame(container, bg=COLOR_PAGE_BG)
        header.pack(pady=(0, 18))
        tk.Label(
            header,
            text="成阵（三邪）算法测试",
            font=self._title_font,
            fg=COLOR_TITLE,
            bg=COLOR_PAGE_BG,
        ).pack()
        tk.Label(
            header,
            text="自由点击点亮格子，恰好 3 格连续连线时触发判定",
            font=self._subtitle_font,
            fg=COLOR_SUBTITLE,
            bg=COLOR_PAGE_BG,
        ).pack(pady=(6, 0))

        board_outer = tk.Frame(container, bg=COLOR_FRAME, padx=6, pady=6)
        board_outer.pack()

        board_grid = tk.Frame(board_outer, bg=COLOR_FRAME)
        board_grid.pack()

        for row in range(self.size):
            row_canvases: list[tk.Canvas] = []
            for col in range(self.size):
                canvas = tk.Canvas(
                    board_grid,
                    width=self.cell_size,
                    height=self.cell_size,
                    bg=COLOR_CELL,
                    highlightthickness=0,
                    cursor="hand2",
                )
                canvas.grid(row=row, column=col, padx=CELL_GAP // 2, pady=CELL_GAP // 2)
                canvas.bind(
                    "<Button-1>",
                    lambda _e, r=row, c=col: self._on_cell_click(r, c),
                )
                row_canvases.append(canvas)
            self._cell_canvases.append(row_canvases)

        legend = tk.Frame(container, bg=COLOR_PAGE_BG)
        legend.pack(pady=(18, 0))
        self._add_legend_item(legend, OFF, "未点亮")
        self._add_legend_item(legend, ON, "已点亮")

        self.status_var = tk.StringVar(value="请点击格子进行测试")
        self.status_label = tk.Label(
            container,
            textvariable=self.status_var,
            font=self._status_font,
            fg=COLOR_TITLE,
            bg="#ffffff",
            padx=14,
            pady=8,
            relief=tk.FLAT,
        )
        self.status_label.pack(pady=(14, 0))

        tk.Label(
            container,
            text="横向 · 竖向 · 主对角 · 副对角 · 仅判定恰好 3 格",
            font=self._hint_font,
            fg=COLOR_HINT,
            bg=COLOR_PAGE_BG,
        ).pack(pady=(16, 0))

    def _add_legend_item(self, parent: tk.Frame, state: int, label: str) -> None:
        item = tk.Frame(parent, bg=COLOR_PAGE_BG)
        item.pack(side=tk.LEFT, padx=16)

        demo = tk.Canvas(item, width=28, height=28, bg=COLOR_PAGE_BG, highlightthickness=0)
        demo.pack(side=tk.LEFT, padx=(0, 6))
        self._draw_cell_state(demo, state, size=28)

        tk.Label(
            item,
            text=label,
            font=self._body_font,
            fg=COLOR_LEGEND,
            bg=COLOR_PAGE_BG,
        ).pack(side=tk.LEFT)

    def _on_cell_click(self, row: int, col: int) -> None:
        toggle_cell(self.board, row, col)
        lit = get_lit_cells(self.board)
        self.sanchen_line = None

        if len(lit) == LINE_LENGTH and check_sanchen(lit):
            self.sanchen_line = sorted(lit)
            messagebox.showinfo("成阵", SANCHEN_MESSAGE)

        self._render_board()
        self._highlight_sanchen_line()
        self._refresh_status(lit_count=len(lit))

    def _refresh_status(self, *, lit_count: int | None = None) -> None:
        if lit_count is None:
            lit_count = len(get_lit_cells(self.board))

        if self.sanchen_line:
            coords = " · ".join(f"({r + 1},{c + 1})" for r, c in self.sanchen_line)
            text = f"{SANCHEN_MESSAGE}  —  {coords}"
            color = COLOR_SANCHEN
        elif lit_count == LINE_LENGTH:
            text = f"已点亮 {lit_count} 格，未连成一线"
            color = COLOR_TITLE
        elif lit_count < LINE_LENGTH:
            text = f"已点亮 {lit_count} 格，还需 {LINE_LENGTH - lit_count} 格"
            color = COLOR_TITLE
        else:
            text = f"已点亮 {lit_count} 格（仅判定恰好 {LINE_LENGTH} 格）"
            color = COLOR_TITLE

        self.status_var.set(text)
        self.status_label.configure(fg=color)

    def _render_board(self) -> None:
        for row in range(self.size):
            for col in range(self.size):
                self._render_cell(row, col)

    def _render_cell(self, row: int, col: int) -> None:
        canvas = self._cell_canvases[row][col]
        canvas.configure(bg=COLOR_CELL)
        self._draw_cell_state(canvas, self.board[row][col], size=self.cell_size)

    def _highlight_sanchen_line(self) -> None:
        if not self.sanchen_line:
            return
        for row, col in self.sanchen_line:
            canvas = self._cell_canvases[row][col]
            margin = int(self.cell_size * 0.04)
            canvas.create_oval(
                margin,
                margin,
                self.cell_size - margin,
                self.cell_size - margin,
                outline=COLOR_SANCHEN,
                width=4,
            )

    def _draw_cell_state(
        self,
        canvas: tk.Canvas,
        state: int,
        size: int,
        bg: str | None = None,
    ) -> None:
        canvas.delete("all")
        fill = bg or canvas.cget("bg")
        canvas.create_rectangle(0, 0, size, size, fill=fill, outline="")

        if state == OFF:
            if size <= 30:
                canvas.create_rectangle(
                    2,
                    2,
                    size - 2,
                    size - 2,
                    fill=COLOR_CELL,
                    outline="#8b6914",
                    width=2,
                )
            return

        margin = int(size * PIECE_MARGIN)
        x1, y1 = margin, margin
        x2, y2 = size - margin, size - margin
        canvas.create_oval(
            x1,
            y1,
            x2,
            y2,
            fill=COLOR_CELL_LIT,
            outline=COLOR_CELL_LIT_BORDER,
            width=2,
        )


class BoardApp(tk.Tk):
    """独立窗口版测试画布。"""

    def __init__(self) -> None:
        super().__init__()
        self.title("成阵（三邪）算法测试")
        self.resizable(False, False)
        self.configure(bg=COLOR_PAGE_BG)
        BoardPanel(self).pack()


def run() -> None:
    app = BoardApp()
    app.mainloop()


if __name__ == "__main__":
    run()
