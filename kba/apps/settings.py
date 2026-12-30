import tkinter as tk
import kbaui as ui

cfg = ui.settings(); win = ui.window("Settings", 420, 460); boxes = {}
for key, title in [("user", "Your name"), ("agent", "Agent name")]:
    ui.label(win, title)
    e = tk.Entry(win, bg=ui.BTN, fg=ui.FG, insertbackground="white", relief="flat", justify="center")
    e.insert(0, cfg[key]); e.pack(ipady=4); boxes[key] = e
for key, title, choices in [("wallpaper", "Wallpaper", ["aurora", "lava", "ocean", "candy"]),
                            ("accent", "Accent color", ["#786eff", "#10b981", "#ef4444", "#f97316", "#ec4899"])]:
    ui.label(win, title); v = tk.StringVar(value=cfg[key]); boxes[key] = v
    row = tk.Frame(win, bg=ui.BG); row.pack()
    for c in choices:
        tk.Radiobutton(row, text="  " if key == "accent" else c, value=c, variable=v, indicatoron=False, padx=10, pady=6,
                       bg=c if key == "accent" else ui.BTN, selectcolor=c if key == "accent" else ui.ACCENT,
                       fg="white", bd=3).pack(side="left", padx=3)
done = ui.label(win, "")
def save():
    ui.save_settings({k: b.get() for k, b in boxes.items()}); done.config(text="Saved")
ui.button(win, "Save", save); win.mainloop()
