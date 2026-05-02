# Snake Game

A classic Snake game running in the browser, served by a lightweight Python HTTP server. No external dependencies — only the Python standard library is required.

---

## Requirements

- Python 3.6+

---

## How to Start

```bash
python server.py
```

Then open your browser and navigate to:

```
http://localhost:8000
```

---

## Controls

| Key | Action |
|-----|--------|
| Arrow keys / WASD | Move the snake |
| Space | Pause / Resume |
| R | Restart |

---

## Rules

- The snake wraps through walls — exiting one side brings it out the other.
- **Game over** when the snake runs into itself.
- Two food pellets are always on the board. Eating one spawns a replacement (+1 score each).
- A golden star **super food** appears randomly. Eating it grows the snake by **2** segments and adds **2** to your score. It disappears on its own if not eaten in time.

---

## Stop the Server

Press `Ctrl+C` in the terminal.

---

---

# 貪吃蛇遊戲

一款經典貪吃蛇遊戲，在瀏覽器中執行，由輕量級 Python HTTP 伺服器提供服務。無需安裝任何第三方套件，僅使用 Python 標準函式庫。

---

## 環境需求

- Python 3.6 以上版本

---

## 啟動方式

```bash
python server.py
```

啟動後，開啟瀏覽器前往：

```
http://localhost:8000
```

---

## 操作說明

| 按鍵 | 功能 |
|------|------|
| 方向鍵 / WASD | 控制蛇的移動方向 |
| 空白鍵 | 暫停 / 繼續 |
| R | 重新開始 |

---

## 遊戲規則

- 蛇可穿越邊界，從一側離開後會從另一側出現。
- **撞到自身即為遊戲結束**。
- 場上始終保持兩個食物，吃掉一個會立即補充，每個加 1 分。
- 金色星形**超級食物**會隨機出現，吃掉後蛇身增長 **2** 格，得分加 **2**。超級食物有時限，逾時未被吃掉會自動消失。

---

## 停止伺服器

在終端機中按下 `Ctrl+C` 即可停止伺服器。
