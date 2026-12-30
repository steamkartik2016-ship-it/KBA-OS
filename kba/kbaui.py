"""KBA UI kit. Use it in your own apps:  import kbaui as ui"""
import json, os, tkinter as tk
CONFIG = os.path.expanduser("~/.kba.json")

def settings():
    data = {"accent": "#786eff", "wallpaper": "aurora", "agent": "Nova", "user": "friend"}
    try:
        with open(CONFIG) as f: data.update(json.load(f))
    except (OSError, ValueError): pass
    return data

def save_settings(data):
    with open(CONFIG, "w") as f: json.dump(data, f)
BG, PANEL, BTN, FG, ACCENT = "#0c0c12", "#15151f", "#222230", "#eeeeee", settings()["accent"]
FONT = ("DejaVu Sans", 10)

def window(title, w=500, h=360):
    root = tk.Tk(); root.title(title); root.geometry(f"{w}x{h}"); root.configure(bg=BG)
    tk.Frame(root, bg=ACCENT, height=3).pack(fill="x")
    return root

def label(parent, text, size=10):
    l = tk.Label(parent, text=text, bg=parent["bg"], fg=FG, font=(FONT[0], size)); l.pack(pady=4); return l

def button(parent, text, command, side="top"):
    b = tk.Button(parent, text=text, command=command, bg=BTN, fg=FG, activebackground=ACCENT, activeforeground=FG,
                  relief="flat", font=FONT, padx=12, pady=6, highlightthickness=0)
    b.bind("<Enter>", lambda e: b.config(bg="#303038")); b.bind("<Leave>", lambda e: b.config(bg=BTN))
    b.pack(side=side, padx=4, pady=4); return b
