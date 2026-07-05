# 成阵（三邪）算法测试

极简 Python 桌面工具，用于学习二维棋盘**三子连线判定（成阵）**基础算法。

点击格子点亮/熄灭，当恰好 3 格在横向、竖向或两条对角线方向连续成线时，弹窗提示「成阵（三邪）」。

## 功能说明

| 功能 | 说明 |
|------|------|
| 5×5 棋盘 | 可修改 `board/model.py` 中 `SIZE` 调整尺寸 |
| 单色点亮 | 格子仅区分「未点亮 / 已点亮」两种状态 |
| 自由点击 | 无落子顺序、无黑白交替、无回合限制 |
| 成阵判定 | 恰好 3 格连续连线时弹出「成阵（三邪）」 |
| 四方向检测 | 横向、竖向、主对角线、副对角线 |

## 目录结构

```
board/
  model.py    # 成阵判定算法（check_sanchen）
  gui.py      # Tkinter 测试画布
board_app.py  # 入口（纯 Tkinter）
gui_app.py    # 入口（CustomTkinter 外壳）
```

## 运行方式

需要 Python 3.10+。

```bash
pip install -r requirements.txt   # gui_app.py 需要 customtkinter
python board_app.py               # 独立窗口（仅 stdlib）
python gui_app.py                 # CustomTkinter 外壳
```

## 核心算法

```python
from board import check_sanchen

check_sanchen([(0, 0), (0, 1), (0, 2)])  # True — 横向
check_sanchen([(0, 2), (1, 1), (2, 0)])  # True — 副对角线
check_sanchen([(0, 0), (0, 1), (1, 1)])  # False — 未连成一线
```

算法位于 `board/model.py` 的 `check_sanchen()`，界面仅负责点击交互与弹窗反馈，便于单独调试。
