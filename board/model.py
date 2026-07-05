"""格子状态与成阵（三邪）判定算法。"""

OFF = 0
ON = 1

SIZE = 5
LINE_LENGTH = 3

STATE_LABELS = {
    OFF: "未点亮",
    ON: "已点亮",
}

# 四个检测方向：水平、垂直、主对角、副对角
DIRECTIONS = [(0, 1), (1, 0), (1, 1), (1, -1)]


def create_empty_board(size: int = SIZE) -> list[list[int]]:
    """创建 size×size 的全未点亮二维数组。"""
    return [[OFF] * size for _ in range(size)]


def toggle_cell(board: list[list[int]], row: int, col: int) -> bool:
    """切换 (row, col) 的点亮状态，返回是否成功。"""
    if not (0 <= row < len(board) and 0 <= col < len(board)):
        return False
    board[row][col] = ON if board[row][col] == OFF else OFF
    return True


def get_lit_cells(board: list[list[int]]) -> list[tuple[int, int]]:
    """返回所有已点亮格子的 (row, col) 坐标列表。"""
    return [
        (row, col)
        for row, line in enumerate(board)
        for col, state in enumerate(line)
        if state == ON
    ]


def check_sanchen(cells: list[tuple[int, int]]) -> bool:
    """判定恰好 3 个格子是否成阵（三邪）。

    满足横向、竖向、主对角线、副对角线任一方向的连续 3 格连线时返回 True。
    仅处理 len(cells) == 3 的场景。
    """
    if len(cells) != LINE_LENGTH:
        return False

    cells = sorted(cells)
    (r0, c0), (r1, c1), (r2, c2) = cells

    # 横向：同行，列号连续
    if r0 == r1 == r2 and c1 == c0 + 1 and c2 == c1 + 1:
        return True
    # 竖向：同列，行号连续
    if c0 == c1 == c2 and r1 == r0 + 1 and r2 == r1 + 1:
        return True
    # 主对角线（左上→右下）：行、列同步递增
    if r1 == r0 + 1 and r2 == r1 + 1 and c1 == c0 + 1 and c2 == c1 + 1:
        return True
    # 副对角线（右上→左下）：行递增、列递减
    if r1 == r0 + 1 and r2 == r1 + 1 and c1 == c0 - 1 and c2 == c1 - 1:
        return True

    return False


def find_sanchen_line(cells: list[tuple[int, int]]) -> list[tuple[int, int]] | None:
    """若 cells 成阵则返回这 3 个坐标，否则返回 None。"""
    if check_sanchen(cells):
        return sorted(cells)
    return None
