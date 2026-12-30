import os, subprocess
from tkinter import filedialog
import kbaui as ui

win = ui.window("Run EXE", 420, 240)
ui.label(win, "Run a Windows program", 14)
ui.label(win, "Many work, some do not. Only open files you trust.")
def pick():
    p = filedialog.askopenfilename(initialdir=os.path.expanduser("~"), filetypes=[("Windows programs", "*.exe *.EXE")])
    if p: subprocess.Popen(["wine", p], cwd=os.path.dirname(p))
ui.button(win, "Choose .exe", pick); win.mainloop()
