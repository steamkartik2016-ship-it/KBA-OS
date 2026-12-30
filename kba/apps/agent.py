import os, random, subprocess, time, tkinter as tk
import kbaui as ui

cfg = ui.settings(); NOTES = os.path.expanduser("~/agent_notes.txt")
win = ui.window(cfg["agent"] + " - your agent", 440, 560)
face = tk.Canvas(win, width=120, height=110, bg=ui.BG, highlightthickness=0); face.pack()
face.create_oval(20, 8, 100, 88, fill=ui.ACCENT, outline="")
eyes = [face.create_oval(x, 36, x + 12, 52, fill="white", outline="") for x in (42, 66)]
chat = tk.Text(win, bg=ui.PANEL, fg=ui.FG, wrap="word", relief="flat", font=ui.FONT, padx=10, pady=8)
entry = tk.Entry(win, bg=ui.BTN, fg=ui.FG, insertbackground="white", relief="flat", font=("DejaVu Sans", 12))
entry.pack(side="bottom", fill="x", padx=10, pady=10, ipady=6); chat.pack(fill="both", expand=True, padx=10)
OPEN = {"browser": "firefox-esr", "files": "pcmanfm", "notes": "mousepad", "terminal": "xterm", "pictures": "ristretto"}

def say(who, text):
    chat.insert("end", f"{who}: {text}\n\n"); chat.see("end")

def blink():
    for e, x in zip(eyes, (42, 66)): face.coords(e, x, 43, x + 12, 46)
    win.after(130, lambda: [face.coords(e, x, 36, x + 12, 52) for e, x in zip(eyes, (42, 66))])
    win.after(random.randint(2000, 4500), blink)

def answer(t):
    low = t.lower().strip()
    if low.startswith("open ") and low[5:] in OPEN:
        subprocess.Popen([OPEN[low[5:]]]); return "Opening " + low[5:]
    if low.startswith("search "):
        from urllib.parse import quote
        subprocess.Popen(["firefox-esr", "https://duckduckgo.com/?q=" + quote(t[7:])]); return "Searching for it"
    if low.startswith("remember "):
        with open(NOTES, "a") as f: f.write(t[9:] + "\n")
        return "Saved."
    if low == "notes":
        return open(NOTES).read().strip() if os.path.exists(NOTES) else "No notes yet."
    if "time" in low or "date" in low: return time.strftime("It is %H:%M on %A %d %B.")
    if any(w in low.split() for w in ("hi", "hello", "hey")): return f"Hey {cfg['user']}!"
    if "joke" in low: return "Why did the computer sneeze? It had a virus."
    return "I can: open browser/files/notes/terminal/pictures, search <words>, remember <thing>, notes, time, joke."

def send(e=None):
    t = entry.get().strip()
    if t: entry.delete(0, "end"); say("You", t); say(cfg["agent"], answer(t))

entry.bind("<Return>", send); entry.focus()
say(cfg["agent"], answer("help")); blink(); win.mainloop()
