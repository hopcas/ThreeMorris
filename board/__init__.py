"""成阵（三邪）算法测试 — 二维棋盘与判定逻辑。"""

from board.gui import BoardPanel
from board.model import (
    LINE_LENGTH,
    OFF,
    ON,
    SIZE,
    STATE_LABELS,
    check_sanchen,
    create_empty_board,
    find_sanchen_line,
    get_lit_cells,
    toggle_cell,
)

__all__ = [
    "OFF",
    "ON",
    "SIZE",
    "LINE_LENGTH",
    "STATE_LABELS",
    "create_empty_board",
    "toggle_cell",
    "get_lit_cells",
    "check_sanchen",
    "find_sanchen_line",
    "BoardPanel",
]
