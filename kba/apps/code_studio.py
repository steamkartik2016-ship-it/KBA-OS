import os, subprocess, sys, tkinter as tk
from tkinter import filedialog, simpledialog
import kbaui as ui

MINE = os.path.expanduser("~/KBAApps")
START = '''import kbaui as ui

win = ui.window("My App")
ui.label(win, "Hello from my own app", 16)
ui.button(win, "Click me", lambda: ui.label(win, "It works!"))
win.mainloop()
'''
win = ui.window("Code Studio", 820, 580)
top = tk.Frame(win, bg=ui.BG); top.pack(fill="x")
code = tk.Text(win, bg=ui.PANEL, fg=ui.FG, insertbackground="white", font=("DejaVu Sans Mono", 11), undo=True)
out = tk.Text(win, height=8, bg="black", fg="#5adc78", font=("DejaVu Sans Mono", 10))
code.insert("1.0", START); path = [None]

def save():
    if not path[0]:
        name = simpledialog.askstring("Save", "App name:", parent=win)
        if not name: return False
        path[0] = os.path.join(MINE, os.path.basename(name) + ".py")
    with open(path[0], "w") as f: f.write(code.get("1.0", "end-1c"))
    return True

def load():
    p = filedialog.askopenfilename(initialdir=MINE)
    if p:
        path[0] = p
        with open(p) as f: code.delete("1.0", "end"); code.insert("1.0", f.read())

def new():
    path[0] = None; code.delete("1.0", "end"); code.insert("1.0", START)

def run():
    if not save(): return
    log = "/tmp/kba_run.log"
    with open(log, "w") as f:
        p = subprocess.Popen([sys.executable, "-u", path[0]], stdout=f, stderr=f)
    def show():
        out.delete("1.0", "end")
        with open(log) as f: out.insert("1.0", f.read() or "Running...")
        if p.poll() is None: win.after(500, show)
    show()

for name, cmd in [("New", new), ("Open", load), ("Save", save), ("▷ Run", run)]: ui.button(top, name, cmd, "left")
code.pack(fill="both", expand=True, padx=6); out.pack(fill="x", padx=6, pady=6)
win.mainloop()
