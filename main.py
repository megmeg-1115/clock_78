import tkinter as tk
from tkinter import ttk
import math
import datetime

class ClockApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Digital × Analog Clock")
        self.root.geometry("440x560")
        self.root.resizable(False, False)

        # テーマ定義
        self.themes = {
            "pastel": {
                "bg": "#fef6ff",
                "card": "#ffffff",
                "face": "#ffffff",
                "outline": "#f3c9ff",
                "ring": "#f9e4ff",
                "shadow": "#e7d5ea",
                "hour_hand": "#ff7aa2",
                "min_hand": "#6e9ae6",
                "sec_hand": "#f06292",
                "digital": "#444444",
                "label": "#555555"
            },
            "mint": {
                "bg": "#e5fff5",
                "card": "#ffffff",
                "face": "#ffffff",
                "outline": "#b1f2d4",
                "ring": "#d1fff0",
                "shadow": "#c3ebdd",
                "hour_hand": "#00897b",
                "min_hand": "#00695c",
                "sec_hand": "#ff7043",
                "digital": "#004d40",
                "label": "#00695c"
            },
            "dark": {
                "bg": "#2c2c2c",
                "card": "#3b3b3b",
                "face": "#3d3d3d",
                "outline": "#5a5a5a",
                "ring": "#4a4a4a",
                "shadow": "#212121",
                "hour_hand": "#ffffff",
                "min_hand": "#ffd54f",
                "sec_hand": "#ff7043",
                "digital": "#ffffff",
                "label": "#e0e0e0"
            }
        }
        self.current_theme = "pastel"

        # 上部バー
        self.top_frame = tk.Frame(self.root, bd=0)
        self.top_frame.pack(fill="x", pady=6)

        self.theme_label = tk.Label(self.top_frame, text="Theme:")
        self.theme_label.pack(side="left", padx=(12, 4))

        self.theme_box = ttk.Combobox(self.top_frame, values=list(self.themes.keys()), state="readonly", width=10)
        self.theme_box.set(self.current_theme)
        self.theme_box.pack(side="left")
        self.theme_box.bind("<<ComboboxSelected>>", self.change_theme)

        # 時計キャンバス（カードの上に載せる感じ）
        self.canvas_bg = tk.Canvas(self.root, width=410, height=320, highlightthickness=0, bd=0)
        self.canvas_bg.pack(pady=(0, 6))

        # デジタル表示カード
        self.digital_frame = tk.Frame(self.root, bd=0)
        self.digital_frame.pack(pady=(0, 6))
        self.digital_label = tk.Label(self.digital_frame, text="", font=("Helvetica", 20, "bold"), bd=0)
        self.digital_label.pack(ipadx=16, ipady=4)

        # タイマー部カード
        self.timer_frame = tk.Frame(self.root, bd=0)
        self.timer_frame.pack(fill="x", padx=14, pady=8)

        self.timer_card = tk.Frame(self.timer_frame, bd=0)
        self.timer_card.pack(fill="x")

        self.timer_title = tk.Label(self.timer_card, text="Timer", font=("Helvetica", 12, "bold"))
        self.timer_title.grid(row=0, column=0, padx=10, pady=(8, 2), sticky="w")

        self.min_label = tk.Label(self.timer_card, text="分")
        self.min_label.grid(row=1, column=0, padx=(10, 5), pady=3, sticky="w")
        self.min_entry = tk.Entry(self.timer_card, width=6)
        self.min_entry.grid(row=1, column=1, padx=5, pady=3, sticky="w")

        self.sec_label = tk.Label(self.timer_card, text="秒")
        self.sec_label.grid(row=2, column=0, padx=(10, 5), pady=3, sticky="w")
        self.sec_entry = tk.Entry(self.timer_card, width=6)
        self.sec_entry.grid(row=2, column=1, padx=5, pady=3, sticky="w")

        self.start_btn = tk.Button(self.timer_card, text="スタート", width=8, command=self.start_timer)
        self.start_btn.grid(row=1, column=2, padx=10)

        self.stop_btn = tk.Button(self.timer_card, text="ストップ", width=8, command=self.stop_timer)
        self.stop_btn.grid(row=2, column=2, padx=10)

        self.timer_label = tk.Label(self.timer_card, text="00:00", font=("Helvetica", 18, "bold"))
        self.timer_label.grid(row=1, column=3, rowspan=2, padx=12)

        # タイマー状態
        self.timer_running = False
        self.timer_seconds = 0

        # 初期描画
        self.apply_theme()
        self.draw_clock_face()
        self.update_clock()

    def change_theme(self, event=None):
        self.current_theme = self.theme_box.get()
        self.apply_theme()
        self.draw_clock_face()

    def apply_theme(self):
        t = self.themes[self.current_theme]
        # 全体背景
        self.root.configure(bg=t["bg"])
        self.top_frame.configure(bg=t["bg"])
        self.theme_label.configure(bg=t["bg"], fg=t["label"])

        # キャンバス背景
        self.canvas_bg.configure(bg=t["bg"])

        # デジタルカード風
        self.digital_frame.configure(bg=t["bg"])
        self.digital_label.configure(bg=t["card"], fg=t["digital"])

        # タイマーカード
        self.timer_frame.configure(bg=t["bg"])
        self.timer_card.configure(bg=t["card"])
        self.timer_title.configure(bg=t["card"], fg=t["label"])
        self.min_label.configure(bg=t["card"], fg=t["label"])
        self.sec_label.configure(bg=t["card"], fg=t["label"])
        self.min_entry.configure(bg="white")
        self.sec_entry.configure(bg="white")
        self.start_btn.configure(bg=t["bg"], activebackground=t["bg"])
        self.stop_btn.configure(bg=t["bg"], activebackground=t["bg"])
        self.timer_label.configure(bg=t["card"], fg=t["digital"])

    def draw_clock_face(self):
        self.canvas_bg.delete("all")
        t = self.themes[self.current_theme]
        cx, cy = 205, 155
        r = 125

        # 影
        self.canvas_bg.create_oval(cx - r + 6, cy - r + 10, cx + r + 6, cy + r + 10,
                                   fill=t["shadow"], outline=t["shadow"])

        # 外枠（カードっぽく二重）
        self.canvas_bg.create_oval(cx - r, cy - r, cx + r, cy + r,
                                   fill=t["face"], outline=t["outline"], width=4)
        self.canvas_bg.create_oval(cx - r + 10, cy - r + 10, cx + r - 10, cy + r - 10,
                                   outline=t["ring"], width=2)

        # 目盛り
        for i in range(60):
            angle = math.radians(i * 6)
            if i % 5 == 0:
                # 太い目盛り
                x1 = cx + (r - 22) * math.sin(angle)
                y1 = cy - (r - 22) * math.cos(angle)
                x2 = cx + (r - 8) * math.sin(angle)
                y2 = cy - (r - 8) * math.cos(angle)
                self.canvas_bg.create_line(x1, y1, x2, y2, width=3, fill=t["outline"])
            else:
                x1 = cx + (r - 18) * math.sin(angle)
                y1 = cy - (r - 18) * math.cos(angle)
                x2 = cx + (r - 12) * math.sin(angle)
                y2 = cy - (r - 12) * math.cos(angle)
                self.canvas_bg.create_line(x1, y1, x2, y2, width=1, fill=t["ring"])

    def update_clock(self):
        now = datetime.datetime.now()
        h = now.hour % 12
        m = now.minute
        s = now.second

        # 盤面を毎秒描き直し
        self.draw_clock_face()

        t = self.themes[self.current_theme]
        cx, cy = 205, 155

        # 角度計算
        sec_angle = math.radians(s * 6)
        min_angle = math.radians(m * 6 + s * 0.1)
        hour_angle = math.radians(h * 30 + m * 0.5)

        # 長さ
        hour_len = 62
        min_len = 90
        sec_len = 105

        # 時針
        hx = cx + hour_len * math.sin(hour_angle)
        hy = cy - hour_len * math.cos(hour_angle)
        self.canvas_bg.create_line(cx, cy, hx, hy, width=5, fill=t["hour_hand"], capstyle=tk.ROUND)

        # 分針
        mx = cx + min_len * math.sin(min_angle)
        my = cy - min_len * math.cos(min_angle)
        self.canvas_bg.create_line(cx, cy, mx, my, width=4, fill=t["min_hand"], capstyle=tk.ROUND)

        # 秒針
        sx = cx + sec_len * math.sin(sec_angle)
        sy = cy - sec_len * math.cos(sec_angle)
        self.canvas_bg.create_line(cx, cy, sx, sy, width=2, fill=t["sec_hand"])

        # 中心
        self.canvas_bg.create_oval(cx - 6, cy - 6, cx + 6, cy + 6, fill=t["sec_hand"], outline="")

        # デジタル
        self.digital_label.config(text=now.strftime("%Y-%m-%d  %H:%M:%S"))

        # 次の更新
        self.root.after(1000, self.update_clock)

    def start_timer(self):
        if self.timer_running:
            return
        try:
            mins = int(self.min_entry.get()) if self.min_entry.get() else 0
            secs = int(self.sec_entry.get()) if self.sec_entry.get() else 0
        except ValueError:
            mins = 0
            secs = 0
        self.timer_seconds = mins * 60 + secs
        if self.timer_seconds <= 0:
            return
        self.timer_running = True
        self.countdown()

    def countdown(self):
        if not self.timer_running:
            return
        mins = self.timer_seconds // 60
        secs = self.timer_seconds % 60
        self.timer_label.config(text=f"{mins:02d}:{secs:02d}")
        if self.timer_seconds == 0:
            self.timer_running = False
            self.timer_label.config(text="終了!")
            return
        self.timer_seconds -= 1
        self.root.after(1000, self.countdown)

    def stop_timer(self):
        self.timer_running = False

if __name__ == "__main__":
    root = tk.Tk()
    app = ClockApp(root)
    root.mainloop()
