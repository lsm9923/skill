import calendar
import tkinter as tk
from tkinter import ttk
from datetime import date


class CalendarApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("桌面日历")
        self.root.geometry("420x360")
        self.root.resizable(False, False)

        today = date.today()
        self.year = today.year
        self.month = today.month

        self._build_ui()
        self._render_calendar()

    def _build_ui(self) -> None:
        top = ttk.Frame(self.root, padding=(12, 12, 12, 6))
        top.pack(fill=tk.X)

        ttk.Button(top, text="◀ 上个月", command=self.prev_month).pack(side=tk.LEFT)
        self.title_var = tk.StringVar()
        ttk.Label(top, textvariable=self.title_var, anchor="center", font=("Microsoft YaHei", 14, "bold")).pack(
            side=tk.LEFT, expand=True
        )
        ttk.Button(top, text="下个月 ▶", command=self.next_month).pack(side=tk.RIGHT)

        week_frame = ttk.Frame(self.root, padding=(12, 0))
        week_frame.pack(fill=tk.X)
        weekdays = ["一", "二", "三", "四", "五", "六", "日"]
        for i, day in enumerate(weekdays):
            ttk.Label(week_frame, text=day, width=5, anchor="center", foreground="#555").grid(row=0, column=i, padx=2, pady=4)

        self.days_frame = ttk.Frame(self.root, padding=(12, 4, 12, 12))
        self.days_frame.pack(fill=tk.BOTH, expand=True)

        self.day_labels = []
        for r in range(6):
            row = []
            for c in range(7):
                lbl = tk.Label(
                    self.days_frame,
                    text="",
                    width=5,
                    height=2,
                    relief=tk.FLAT,
                    bg="white",
                    fg="#111",
                    font=("Microsoft YaHei", 11),
                )
                lbl.grid(row=r, column=c, padx=2, pady=2, sticky="nsew")
                row.append(lbl)
            self.day_labels.append(row)

        for i in range(7):
            self.days_frame.columnconfigure(i, weight=1)
        for i in range(6):
            self.days_frame.rowconfigure(i, weight=1)

        ttk.Button(self.root, text="回到今天", command=self.go_today).pack(pady=(0, 10))

    def _render_calendar(self) -> None:
        self.title_var.set(f"{self.year} 年 {self.month:02d} 月")
        month_days = calendar.monthcalendar(self.year, self.month)
        while len(month_days) < 6:
            month_days.append([0] * 7)

        today = date.today()

        for r in range(6):
            for c in range(7):
                day = month_days[r][c]
                lbl = self.day_labels[r][c]
                if day == 0:
                    lbl.config(text="", bg="#f6f6f6", fg="#bbb")
                else:
                    is_today = self.year == today.year and self.month == today.month and day == today.day
                    if is_today:
                        lbl.config(text=str(day), bg="#2d7ef7", fg="white")
                    elif c >= 5:
                        lbl.config(text=str(day), bg="white", fg="#cc3f3f")
                    else:
                        lbl.config(text=str(day), bg="white", fg="#111")

    def prev_month(self) -> None:
        self.month -= 1
        if self.month == 0:
            self.month = 12
            self.year -= 1
        self._render_calendar()

    def next_month(self) -> None:
        self.month += 1
        if self.month == 13:
            self.month = 1
            self.year += 1
        self._render_calendar()

    def go_today(self) -> None:
        today = date.today()
        self.year, self.month = today.year, today.month
        self._render_calendar()


if __name__ == "__main__":
    root = tk.Tk()
    app = CalendarApp(root)
    root.mainloop()
