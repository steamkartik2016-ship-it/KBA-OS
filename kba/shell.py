import os, random, subprocess, sys, time, tkinter as tk
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageTk
import kbaui as ui

HERE = os.path.dirname(os.path.abspath(__file__))
MINE = os.path.expanduser("~/KBAApps"); DOWN = os.path.expanduser("~/Downloads")
for d in (MINE, DOWN): os.makedirs(d, exist_ok=True)
FONTS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
THEMES = {"aurora": ((7, 10, 28), [(40, 220, 170), (120, 90, 255), (30, 120, 255)]),
          "lava": ((18, 4, 6), [(255, 90, 20), (190, 20, 50), (255, 180, 40)]),
          "ocean": ((2, 14, 30), [(0, 180, 220), (20, 80, 200), (0, 230, 180)]),
          "candy": ((24, 8, 30), [(255, 90, 180), (130, 90, 255), (90, 200, 255)])}

def wallpaper(w, h, name):
    base, colors = THEMES.get(name, THEMES["aurora"]); r = random.Random(11)
    small = Image.new("RGB", (w // 8, h // 8), base); d = ImageDraw.Draw(small)
    for i in range(7):
        x, y, s = r.randrange(w // 8), r.randrange(h // 8), r.randrange(h // 40, h // 20)
        d.ellipse((x - s * 2, y - s // 2, x + s * 2, y + s // 2), fill=colors[i % 3])
    img = small.filter(ImageFilter.GaussianBlur(14)).resize((w, h), Image.BICUBIC); d = ImageDraw.Draw(img)
    for _ in range(w * h // 5000):
        x, y, v = r.randrange(w), r.randrange(h), r.randrange(90, 240); d.point((x, y), fill=(v, v, v))
    return img

def tile(letter, color, size=64):
    s = size * 4
    c = tuple(int(color[i:i + 2], 16) for i in (1, 3, 5))
    grad = Image.new("RGB", (s, s))
    d = ImageDraw.Draw(grad)
    for y in range(s): d.line((0, y, s, y), fill=tuple(int(v + (255 - v) * .35 * (1 - y / s) - v * .35 * y / s) for v in c))
    mask = Image.new("L", (s, s)); ImageDraw.Draw(mask).rounded_rectangle((0, 0, s - 1, s - 1), s // 4, fill=255)
    grad.putalpha(mask)
    ImageDraw.Draw(grad).text((s / 2, s / 2), letter, font=ImageFont.truetype(FONTS, s // 2), fill="white", anchor="mm")
    return ImageTk.PhotoImage(grad.resize((size, size), Image.LANCZOS))

def run(cmd):
    subprocess.Popen(cmd, env=dict(os.environ, PYTHONPATH=HERE))

def app(name): return lambda: run([sys.executable, f"{HERE}/apps/{name}.py"])

APPS = [("Agent", "#8b5cf6", app("agent")), ("Code Studio", "#10b981", app("code_studio")),
        ("Browser", "#f97316", lambda: run(["firefox-esr"])), ("Files", "#3b82f6", lambda: run(["pcmanfm"])),
        ("Run EXE", "#ef4444", app("run_exe")), ("Terminal", "#475569", lambda: run(["xterm", "-bg", "black", "-fg", "white"])),
        ("Notes", "#eab308", lambda: run(["mousepad"])), ("Pictures", "#ec4899", lambda: run(["ristretto"])),
        ("Settings", "#64748b", app("settings"))]

root = tk.Tk(); root.title("KBA Desktop")
W, H = root.winfo_screenwidth(), root.winfo_screenheight()
root.geometry(f"{W}x{H}+0+0")
try: root.attributes("-type", "desktop")
except tk.TclError: pass
desk = tk.Canvas(root, highlightthickness=0); desk.pack(fill="both", expand=True)

def user_files():
    py = [os.path.join(MINE, f) for f in os.listdir(MINE) if f.endswith(".py")]
    exe = [os.path.join(d, f) for d in (MINE, DOWN) for f in os.listdir(d) if f.lower().endswith(".exe")]
    return sorted(py + exe)

def clickable(tag, x, y, image, name, action):
    pic = desk.create_image(x, y, image=image, tags=tag)
    text = desk.create_text(x, y + 46, text=name[:13], fill="white", font=("DejaVu Sans", 9), tags=tag)
    def hover(dy):
        desk.coords(pic, x, y + dy)
    desk.tag_bind(tag, "<Enter>", lambda e: hover(-8))
    desk.tag_bind(tag, "<Leave>", lambda e: hover(0))
    desk.tag_bind(tag, "<Button-1>", lambda e: action())

seen = None
def draw():
    global seen
    cfg = ui.settings(); files = user_files(); state = (cfg, files)
    if state == seen: return
    seen = state; desk.delete("all"); keep = []
    desk.bg = ImageTk.PhotoImage(wallpaper(W, H, cfg["wallpaper"])); desk.create_image(0, 0, image=desk.bg, anchor="nw")
    desk.create_text(W // 2, H // 4, text="", fill="white", font=("DejaVu Sans", 64, "bold"), tags="clock")
    desk.create_text(W // 2, H // 4 + 66, text=f"Welcome back, {cfg['user']}", fill="#ddddee", font=("DejaVu Sans", 14))
    for i, path in enumerate(files):
        name = os.path.basename(path); cmd = [sys.executable, path] if path.endswith(".py") else ["wine", path]
        keep.append(tile(name[0].upper(), cfg["accent"]))
        clickable(f"f{i}", 60 + i // 5 * 100, 60 + i % 5 * 105, keep[-1], name.rsplit(".", 1)[0], lambda c=cmd: run(c))
    step = min(92, (W - 40) // len(APPS)); left = W // 2 - step * len(APPS) // 2
    desk.create_rectangle(left - 10, H - 110, left + step * len(APPS) + 10, H - 10, fill="#15151f", outline="#3a3a55", stipple="gray75")
    for i, (name, color, action) in enumerate(APPS):
        keep.append(tile(name[0], color, 56))
        clickable(f"a{i}", left + step * i + step // 2, H - 70, keep[-1], name, action)
    desk.create_text(W - 70, 24, text="⏻ Power", fill="white", font=("DejaVu Sans", 11), tags="power")
    desk.keep = keep

menu = tk.Menu(root, tearoff=0, bg=ui.BTN, fg=ui.FG)
menu.add_command(label="Restart", command=lambda: run(["sudo", "reboot"]))
menu.add_command(label="Shut down", command=lambda: run(["sudo", "poweroff"]))
desk.tag_bind("power", "<Button-1>", lambda e: menu.tk_popup(e.x_root, e.y_root))

def watch():
    draw(); desk.itemconfig("clock", text=time.strftime("%H:%M")); root.after(1000, watch)
watch(); root.mainloop()
