"""Slides for a Quran-verse explainer: navy + gold, Islamic geometric patterns, Arabic calligraphy.
Each slide is drawn at 2112x1188 (10% larger than 1920x1080) so the camera can drift slowly.
Bottom ~16% is kept free for captions."""
import math, random, sys, os
sys.path.insert(0, os.getcwd())
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

W, H = 2112, 1188
S = 2
FD = "/usr/share/fonts/truetype/google-fonts/"
AMIRI_Q = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", "Amiri-1.000", "AmiriQuran.ttf")
AMIRI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", "Amiri-1.000", "Amiri-Regular.ttf")
NAVY0, NAVY1 = (9, 20, 34), (18, 40, 60)
GOLD, GOLD_L, CREAM = (214, 175, 85), (238, 208, 130), (243, 234, 215)


def fix(s):  # Lora lacks the ayn/hamza modifier letters
    return s.replace("ʿ", "‘").replace("ʾ", "’")


def F(name, size, var=None):
    f = ImageFont.truetype(FD + name if not name.startswith("/") else name, int(size * S),
                           layout_engine=ImageFont.Layout.RAQM)
    if var:
        try: f.set_variation_by_name(var)
        except Exception: pass
    return f


class C:
    def __init__(self, bg=True):
        self.im = Image.new("RGB", (W * S, H * S), NAVY0)
        self.d = ImageDraw.Draw(self.im, "RGBA")
        if bg: self.background()

    def B(self, x0, y0, x1, y1): return [x0 * S, y0 * S, x1 * S, y1 * S]
    def P(self, pts): return [(x * S, y * S) for x, y in pts]

    def ell(self, cx, cy, rx, ry, c, a=255): self.d.ellipse(self.B(cx - rx, cy - ry, cx + rx, cy + ry), fill=(*c, a))
    def poly(self, pts, c, a=255): self.d.polygon(self.P(pts), fill=(*c, a))
    def rect(self, x0, y0, x1, y1, c, a=255, r=0):
        if r: self.d.rounded_rectangle(self.B(x0, y0, x1, y1), r * S, fill=(*c, a))
        else: self.d.rectangle(self.B(x0, y0, x1, y1), fill=(*c, a))
    def line(self, pts, c, w, a=255): self.d.line(self.P(pts), fill=(*c, a), width=max(1, int(w * S)), joint="curve")
    def arc(self, box, a0, a1, c, w, a=255): self.d.arc(self.B(*box), a0, a1, fill=(*c, a), width=int(w * S))

    def vgrad(self, x0, y0, x1, y1, c0, c1):
        for y in range(int(y0 * S), int(y1 * S)):
            t = (y - y0 * S) / max(1, (y1 - y0) * S)
            self.d.line([(x0 * S, y), (x1 * S, y)], fill=tuple(int(c0[i] + (c1[i] - c0[i]) * t) for i in range(3)))

    def glow(self, cx, cy, r, c, a=120):
        lay = Image.new("L", self.im.size, 0)
        ImageDraw.Draw(lay).ellipse(self.B(cx - r, cy - r, cx + r, cy + r), fill=a)
        lay = lay.filter(ImageFilter.GaussianBlur(r * S * 0.45))
        self.im.paste(c, (0, 0), lay)

    def text(self, x, y, s, font, c, a=255, anchor="mm", **kw):
        self.d.text((x * S, y * S), s, font=font, fill=(*c, a), anchor=anchor, **kw)

    def arabic(self, x, y, s, size, c=GOLD_L, font=AMIRI_Q, shadow=True):
        f = F(font, size)
        if shadow:
            lay = Image.new("L", self.im.size, 0)
            ImageDraw.Draw(lay).text((x * S, (y + 6) * S), s, font=f, fill=200, anchor="mm", direction="rtl", language="ar")
            self.im.paste((0, 0, 0), (0, 0), lay.filter(ImageFilter.GaussianBlur(10 * S)))
        self.d.text((x * S, y * S), s, font=f, fill=(*c, 255), anchor="mm", direction="rtl", language="ar")

    def wrap(self, s, font, maxw):
        words, lines, cur = s.split(), [], ""
        for w in words:
            t = (cur + " " + w).strip()
            if self.d.textlength(t, font=font) <= maxw * S: cur = t
            else: lines.append(cur); cur = w
        if cur: lines.append(cur)
        return lines

    # ---------- backgrounds ----------
    def background(self, pattern_a=34):
        self.vgrad(0, 0, W, H, NAVY1, NAVY0)
        self.glow(W / 2, H * 0.42, 700, (40, 70, 95), 160)
        star_pattern(self, a=pattern_a)

    def finish(self, vignette=0.55):
        im = self.im.resize((W, H), Image.LANCZOS)
        v = Image.new("L", (W, H), 0)
        ImageDraw.Draw(v).ellipse([-W * 0.15, -H * 0.3, W * 1.15, H * 1.25], fill=255)
        v = v.filter(ImageFilter.GaussianBlur(260))
        im = Image.composite(im, Image.blend(im, Image.new("RGB", im.size, (3, 8, 15)), vignette), v)
        g = Image.effect_noise((W, H), 14).convert("RGB")
        return Image.blend(im, ImageChops.overlay(im, g), 0.05)


def star_pattern(c, a=34, cell=176, col=GOLD):
    """Interlaced 8-point star (khatam) lattice, thin gold lines."""
    for gy in range(-1, int(H / cell) + 2):
        for gx in range(-1, int(W / cell) + 2):
            cx, cy = gx * cell + (cell / 2 if gy % 2 else 0), gy * cell
            r = cell * 0.36
            sq1 = [(cx + r * math.cos(math.radians(45 + 90 * k)), cy + r * math.sin(math.radians(45 + 90 * k))) for k in range(4)]
            sq2 = [(cx + r * math.cos(math.radians(90 * k)), cy + r * math.sin(math.radians(90 * k))) for k in range(4)]
            c.line(sq1 + [sq1[0]], col, 1.6, a); c.line(sq2 + [sq2[0]], col, 1.6, a)
            c.ell(cx, cy, 3, 3, col, a + 20)
            for k in range(8):
                ang = math.radians(22.5 + 45 * k)
                c.line([(cx + r * 1.08 * math.cos(ang), cy + r * 1.08 * math.sin(ang)),
                        (cx + cell * 0.5 * math.cos(ang), cy + cell * 0.5 * math.sin(ang))], col, 1.2, int(a * 0.7))


def ornament(c, x, y, w=420, col=GOLD):
    c.line([(x - w / 2, y), (x - 40, y)], col, 2.5); c.line([(x + 40, y), (x + w / 2, y)], col, 2.5)
    r = 18
    pts = [(x + r * math.cos(math.radians(45 * k)) * (1 if k % 2 == 0 else 0.45),
            y + r * math.sin(math.radians(45 * k)) * (1 if k % 2 == 0 else 0.45)) for k in range(8)]
    c.poly(pts, col)
    for s in (-1, 1): c.ell(x + s * (w / 2 + 10), y, 5, 5, col)


def frame_border(c, m=70, col=GOLD, a=120):
    c.d.rounded_rectangle(c.B(m, m, W - m, H - m), 18 * S, outline=(*col, a), width=int(2 * S))
    c.d.rounded_rectangle(c.B(m + 14, m + 14, W - m - 14, H - m - 14), 12 * S, outline=(*col, int(a * 0.5)), width=int(1 * S))


CY = 500  # visual centre (keeps the lower band free for captions)


# ---------- slide types ----------
def s_arabic(sp):
    c = C()
    c.glow(W / 2, CY - 60, 520, (150, 120, 60), 70)
    frame_border(c)
    size = sp.get("size", 150 if len(sp["ar"]) > 45 else 190 if len(sp["ar"]) > 25 else 230)
    c.arabic(W / 2, CY - 130, sp["ar"], size)
    ornament(c, W / 2, CY + 140, 520)
    c.text(W / 2, CY + 225, fix(sp["translit"]), F("Lora-Italic-Variable.ttf", 62), GOLD_L)
    c.text(W / 2, CY + 310, sp["en"], F("Lora-Variable.ttf", 54), CREAM)
    return c.finish()


def s_title(sp):
    c = C()
    c.glow(W / 2, CY, 600, (150, 120, 60), 60)
    frame_border(c)
    c.arabic(W / 2, CY - 260, sp.get("ar_small", "بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ"), 92, c=GOLD, shadow=False)
    c.text(W / 2, CY - 120, sp["kicker"], F("Poppins-Medium.ttf", 40), GOLD, anchor="mm")
    c.text(W / 2, CY + 10, sp["title"], F("Lora-Variable.ttf", 150, "Bold"), CREAM)
    ornament(c, W / 2, CY + 130, 600)
    c.text(W / 2, CY + 210, sp["sub"], F("Lora-Italic-Variable.ttf", 54), GOLD_L)
    return c.finish()


NUM = {"1": "ONE", "2": "TWO", "3": "THREE", "4": "FOUR", "5": "FIVE", "6": "SIX", "7": "SEVEN"}


def s_section(sp):
    c = C()
    c.glow(W / 2, CY, 480, (150, 120, 60), 70)
    # big 8-point star medallion
    cx, cy, r = W / 2, CY - 150, 120
    for rot, a in ((0, 255), (45, 255)):
        pts = [(cx + r * math.cos(math.radians(rot + 90 * k)), cy + r * math.sin(math.radians(rot + 90 * k))) for k in range(4)]
        c.d.polygon(c.P(pts), outline=(*GOLD, a), width=int(4 * S))
    c.text(cx, cy + 4, sp["n"], F("Lora-Variable.ttf", 110, "Bold"), GOLD_L)
    c.text(W / 2, CY + 40, "PART " + NUM[sp["n"]], F("Poppins-Medium.ttf", 40), GOLD)
    c.text(W / 2, CY + 150, sp["title"], F("Lora-Variable.ttf", 120, "Bold"), CREAM)
    ornament(c, W / 2, CY + 260, 520)
    return c.finish()


def s_quote(sp):
    c = C(); c.background(pattern_a=22)
    c.glow(W / 2, CY, 640, (60, 90, 110), 90)
    # panel
    c.rect(260, 150, W - 260, 880, (6, 15, 26), 175, r=36)
    c.d.rounded_rectangle(c.B(260, 150, W - 260, 880), 36 * S, outline=(*GOLD, 150), width=int(2.5 * S))
    c.text(360, 270, "“", F("Lora-Variable.ttf", 260, "Bold"), GOLD, a=200, anchor="lm")
    f = F("Lora-Italic-Variable.ttf", 80 if len(sp["text"]) < 90 else 68)
    lines = c.wrap(sp["text"], f, 1380)
    lh = 110 if len(sp["text"]) < 90 else 96
    y0 = 515 - lh * (len(lines) - 1) / 2 - 20
    for i, l in enumerate(lines): c.text(W / 2, y0 + i * lh, l, f, CREAM)
    ornament(c, W / 2, 770, 360)
    ref = sp["ref"]
    c.text(W / 2, 830, ("Quran " + ref) if ref[0].isdigit() else ref, F("Poppins-Medium.ttf", 38), GOLD_L)
    return c.finish()


def s_statement(sp):
    c = C()
    c.glow(W / 2, CY, 600, (150, 120, 60), 55)
    frame_border(c, a=90)
    f = F("Lora-Variable.ttf", 92, "SemiBold")
    n = len(sp["lines"]); lh = 128
    y0 = CY + 20 - lh * (n - 1) / 2
    for i, l in enumerate(sp["lines"]):
        col = GOLD_L if i == 0 else CREAM
        c.text(W / 2, y0 + i * lh, l, f, col)
    return c.finish()


def s_count(sp):
    c = C()
    c.glow(W / 2, CY - 40, 520, (150, 120, 60), 80)
    frame_border(c)
    c.text(W / 2, CY - 70, "114", F("Lora-Variable.ttf", 330, "Bold"), GOLD_L)
    ornament(c, W / 2, CY + 120, 520)
    f = F("Lora-Variable.ttf", 50)
    c.text(W / 2, CY + 200, "113 surahs begin with it  +  once inside Surah an-Naml (27:30)", f, CREAM)
    c.text(W / 2, CY + 275, "= the number of surahs in the Quran", F("Lora-Italic-Variable.ttf", 50), GOLD_L)
    return c.finish()


def s_end(sp):
    from script import META
    c = C()
    c.glow(W / 2, CY - 60, 560, (150, 120, 60), 70)
    frame_border(c)
    c.text(W / 2, CY - 270, "NEXT · " + META["next_label"], F("Poppins-Medium.ttf", 44), GOLD)
    c.arabic(W / 2, CY - 120, META["next_ar"], 140 if len(META["next_ar"]) < 40 else 105)
    c.text(W / 2, CY + 100, fix(META["next_en"]), F("Lora-Italic-Variable.ttf", 52), CREAM)
    ornament(c, W / 2, CY + 180, 420)
    fs = F("Poppins-Regular.ttf", 30)
    c.text(W / 2, CY + 245, "Adapted from the Exposition of verse " + META["verse"] + " in The Ocean of the Quran (EQTP) · theoceanofthequran.org", fs, (200, 196, 185))
    c.text(W / 2, CY + 288, "Translation: Ali Quli Qarai · Arabic text: Tanzil Project (CC BY 3.0)", fs, (200, 196, 185))
    return c.finish()


# ---------- illustrations ----------
def sky(c, top=(10, 22, 44), bot=(44, 62, 92), stars=160, seed=1):
    c.vgrad(0, 0, W, H, top, bot)
    rnd = random.Random(seed)
    for _ in range(stars):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H * 0.6); r = rnd.uniform(0.8, 2.6)
        c.ell(x, y, r, r, (255, 246, 220), rnd.randint(90, 230))


def crescent(c, x, y, r, bg):
    c.glow(x, y, r * 3, (240, 220, 160), 70)
    c.ell(x, y, r, r, (246, 232, 190)); c.ell(x + r * 0.42, y - r * 0.18, r * 0.88, r * 0.88, bg)


def a_path():
    c = C(bg=False); sky(c, (12, 24, 46), (110, 80, 70), seed=2)
    c.glow(W * 0.62, 640, 380, (255, 200, 120), 200)
    c.ell(W * 0.62, 660, 90, 90, (255, 226, 170))
    c.poly([(0, 640), (W, 640), (W, H), (0, H)], (38, 30, 36))
    for k, (col, y) in enumerate([((58, 44, 48), 610), ((44, 34, 40), 660)]):
        pts = [(x, y + 40 * math.sin(x / 260 + k * 2) + 20 * math.sin(x / 90)) for x in range(0, W + 40, 40)]
        c.poly(pts + [(W, H), (0, H)], col)
    # winding path to the horizon
    pts_l, pts_r = [], []
    for i in range(41):
        t = i / 40; y = 680 + (H - 680) * t ** 1.4
        x = W * 0.62 + math.sin(t * 5.5) * 260 * t + (W * 0.4 - W * 0.62) * t
        w = 8 + 330 * t ** 1.5
        pts_l.append((x - w, y)); pts_r.append((x + w, y))
    c.poly(pts_l + pts_r[::-1], (214, 175, 110), 220)
    return c.finish(0.45)


def a_letter():
    c = C(); c.glow(W / 2, 520, 560, (150, 120, 60), 70)
    x0, x1, y0, y1 = 620, 1490, 150, 860
    c.rect(x0 + 30, y0 + 40, x1 + 30, y1 + 40, (0, 0, 0), 90, r=10)
    c.vgrad(x0, y0, x1, y1, (240, 226, 196), (222, 200, 160))
    for (yy, flip) in ((y0, 1), (y1, -1)):  # rolled ends
        c.rect(x0 - 40, yy - 34, x1 + 40, yy + 34, (196, 160, 110), r=34)
        c.rect(x0 - 40, yy - 12 * flip - 6, x1 + 40, yy - 12 * flip + 6, (226, 196, 150), 200)
        c.ell(x0 - 40, yy, 22, 34, (150, 112, 70)); c.ell(x1 + 40, yy, 22, 34, (150, 112, 70))
    c.arabic(W / 2, y0 + 190, "بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ", 86, c=(90, 60, 30), shadow=False)
    rnd = random.Random(3)
    for i in range(7):  # lines of writing
        yy = y0 + 330 + i * 56; xs = x1 - 90
        while xs > x0 + 110:
            w = rnd.uniform(40, 150); c.line([(xs, yy), (xs - w, yy)], (120, 90, 60), 6, 160); xs -= w + rnd.uniform(18, 34)
    # wax seal
    c.ell(x1 - 150, y1 - 120, 74, 74, (140, 30, 36)); c.ell(x1 - 150, y1 - 120, 56, 56, (166, 42, 48))
    c.text(x1 - 150, y1 - 118, "✶", F("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 60), (110, 22, 28))
    return c.finish()


def waves(c, y, amp, col, phase=0, a=255):
    pts = [(x, y + amp * math.sin(x / 120 + phase) + amp * 0.4 * math.sin(x / 47 + phase * 2)) for x in range(-20, W + 40, 20)]
    c.poly(pts + [(W + 40, H), (-20, H)], col, a)


def a_ark():
    c = C(bg=False); sky(c, (8, 16, 30), (34, 52, 76), stars=60, seed=4)
    crescent(c, 1600, 230, 70, (14, 26, 44))
    # clouds
    for (x, y, r) in [(300, 200, 160), (520, 160, 120), (900, 230, 180), (1200, 180, 130)]:
        c.ell(x, y, r * 1.6, r * 0.5, (30, 44, 64), 220)
    rnd = random.Random(5)
    for _ in range(260):  # rain
        x, y = rnd.uniform(0, W), rnd.uniform(0, H); c.line([(x, y), (x - 14, y + 46)], (150, 170, 200), 1.6, 90)
    waves(c, 720, 26, (20, 44, 70))
    # the ark
    cx, cy = W * 0.46, 640
    hull = [(cx - 430, cy - 40), (cx + 430, cy - 40), (cx + 330, cy + 120), (cx - 330, cy + 120)]
    c.poly(hull, (92, 58, 34))
    for k in range(4): c.line([(cx - 400 + k * 6, cy - 10 + k * 34), (cx + 400 - k * 25, cy - 10 + k * 34)], (70, 42, 24), 5)
    c.rect(cx - 250, cy - 210, cx + 250, cy - 40, (120, 78, 46))
    c.poly([(cx - 290, cy - 210), (cx + 290, cy - 210), (cx + 200, cy - 300), (cx - 200, cy - 300)], (80, 50, 30))
    for k in range(5): c.rect(cx - 210 + k * 95, cy - 160, cx - 160 + k * 95, cy - 110, (255, 214, 140))
    c.glow(cx, cy - 130, 260, (255, 200, 120), 60)
    waves(c, 760, 32, (14, 34, 56), phase=1.4)
    waves(c, 840, 28, (10, 26, 44), phase=2.7)
    return c.finish(0.5)


def a_dates():
    c = C(); c.glow(W / 2, 560, 520, (180, 130, 70), 90)
    cx, cy = W / 2, 620
    c.ell(cx + 20, cy + 150, 470, 70, (0, 0, 0), 110)
    c.d.chord(c.B(cx - 420, cy - 240, cx + 420, cy + 180), 0, 180, fill=(40, 96, 110))
    c.ell(cx, cy - 30, 420, 60, (52, 120, 136))
    c.ell(cx, cy - 30, 396, 50, (34, 74, 86))
    rnd = random.Random(6)
    for k in range(26):
        x = cx + rnd.uniform(-330, 330); y = cy - 50 - rnd.uniform(0, 110) * (1 - abs(x - cx) / 420)
        a = rnd.uniform(-0.6, 0.6); col = rnd.choice([(96, 40, 22), (120, 52, 26), (80, 32, 18)])
        c.ell(x, y, 46, 24, col)
        c.ell(x - 12, y - 8, 18, 6, (200, 130, 90), 120)
    # cup of water
    c.rect(cx + 470, cy - 160, cx + 620, cy + 110, (190, 220, 235), 120, r=16)
    c.rect(cx + 480, cy - 80, cx + 610, cy + 100, (120, 180, 220), 140, r=12)
    c.line([(cx + 495, cy - 150), (cx + 495, cy + 90)], (255, 255, 255), 6, 120)
    return c.finish()


def a_mosque():
    c = C(bg=False); sky(c, (20, 30, 60), (196, 120, 90), stars=80, seed=7)
    crescent(c, 1700, 210, 58, (28, 38, 70))
    c.glow(W / 2, 760, 520, (255, 170, 110), 120)
    col = (16, 18, 30)
    cx, base = W / 2, 900
    c.rect(cx - 520, base - 260, cx + 520, base + 300, col)
    c.ell(cx, base - 300, 260, 250, col); c.rect(cx - 260, base - 300, cx + 260, base - 250, col)
    c.poly([(cx - 14, base - 560), (cx + 14, base - 560), (cx + 6, base - 520), (cx - 6, base - 520)], col)
    c.ell(cx, base - 580, 16, 16, col)
    for s in (-1, 1):
        c.ell(cx + s * 360, base - 280, 110, 100, col)
        mx = cx + s * 680
        c.rect(mx - 42, base - 620, mx + 42, base + 300, col)
        c.rect(mx - 64, base - 440, mx + 64, base - 410, col)
        c.poly([(mx - 46, base - 620), (mx + 46, base - 620), (mx, base - 760)], col)
    for k in range(-3, 4):  # lit arches
        x = cx + k * 120
        c.rect(x - 34, base - 150, x + 34, base - 30, (255, 196, 120), 230)
        c.ell(x, base - 150, 34, 36, (255, 196, 120), 230)
    c.rect(0, base + 120, W, H, col)
    return c.finish(0.45)


def a_seal():
    c = C(); c.glow(W / 2, 520, 560, (150, 120, 60), 70)
    c.poly([(560, 360), (1560, 300), (1620, 900), (600, 950)], (238, 226, 200))
    c.poly([(560, 360), (1560, 300), (1562, 330), (562, 392)], (220, 205, 175))
    cx, cy = 1080, 620
    c.ell(cx + 10, cy + 18, 190, 182, (0, 0, 0), 80)
    rnd = random.Random(8)
    pts = [(cx + (178 + rnd.uniform(-14, 14)) * math.cos(a), cy + (172 + rnd.uniform(-14, 14)) * math.sin(a))
           for a in [k / 28 * 2 * math.pi for k in range(28)]]
    c.poly(pts, (150, 112, 42))
    c.ell(cx, cy, 140, 140, (196, 152, 62)); c.ell(cx, cy, 120, 120, (176, 134, 52))
    c.d.ellipse(c.B(cx - 128, cy - 128, cx + 128, cy + 128), outline=(222, 184, 96, 255), width=int(4 * S))
    c.arabic(cx, cy - 6, "لِلَّه", 120, c=(250, 222, 150), font=AMIRI_Q, shadow=False)
    c.text(cx, cy + 250, "for Allah", F("Lora-Italic-Variable.ttf", 56), (90, 70, 40))
    return c.finish()


def a_lamp():
    c = C(); c.glow(W / 2, 520, 420, (255, 190, 100), 200)
    cx, cy = W / 2, 520
    c.line([(cx, 0), (cx, cy - 250)], GOLD, 5)
    for k in range(3): c.line([(cx, cy - 250), (cx - 120 + k * 120, cy - 170)], GOLD, 4)
    c.poly([(cx - 150, cy - 170), (cx + 150, cy - 170), (cx + 110, cy - 140), (cx - 110, cy - 140)], (170, 132, 60))
    body = [(cx - 110, cy - 140), (cx + 110, cy - 140), (cx + 175, cy + 30), (cx + 120, cy + 170), (cx - 120, cy + 170), (cx - 175, cy + 30)]
    c.poly(body, (255, 214, 140), 235)
    c.ell(cx, cy + 20, 70, 90, (255, 248, 220))
    for k in range(-2, 3):
        x = cx + k * 62
        c.line([(x * 0.85 + cx * 0.15, cy - 140), (x * 1.3 - cx * 0.3, cy + 30), (x, cy + 170)], (170, 132, 60), 6)
    c.poly([(cx - 120, cy + 170), (cx + 120, cy + 170), (cx + 50, cy + 250), (cx - 50, cy + 250)], (170, 132, 60))
    c.ell(cx, cy + 270, 20, 20, (170, 132, 60))
    return c.finish()


def a_rain():
    c = C(bg=False); sky(c, (30, 44, 66), (90, 110, 120), stars=0, seed=9)
    for (x, y, r) in [(200, 180, 220), (600, 120, 260), (1050, 170, 240), (1500, 130, 260), (1900, 190, 220)]:
        c.ell(x, y, r * 1.5, r * 0.55, (70, 84, 104), 230)
    rnd = random.Random(10)
    for _ in range(520):
        x, y = rnd.uniform(0, W), rnd.uniform(220, 900); c.line([(x, y), (x - 10, y + 40)], (190, 210, 230), 2, 140)
    c.glow(W * 0.75, 640, 400, (255, 220, 150), 70)
    c.poly([(0, 760), (W, 700), (W, H), (0, H)], (60, 96, 52))
    for i in range(16):  # rows of crops in perspective
        t = i / 16; y = 760 + (H - 760) * t ** 1.3
        c.line([(0, y), (W, y - 60 * (1 - t))], (90, 136, 70), 4 + 8 * t, 200)
    for _ in range(300):
        x = rnd.uniform(0, W); y = rnd.uniform(780, H); h = 10 + (y - 760) * 0.12
        c.line([(x, y), (x + rnd.uniform(-4, 4), y - h)], (150, 190, 90), 2 + (y - 760) / 160, 220)
    return c.finish(0.45)


def a_musk():
    c = C(); c.glow(W / 2, 560, 480, (180, 130, 90), 100)
    cx, cy = W / 2, 700
    c.ell(cx + 10, cy + 230, 230, 40, (0, 0, 0), 120)
    c.ell(cx, cy + 40, 200, 210, (120, 60, 90), 235)
    c.ell(cx - 60, cy - 40, 60, 90, (230, 190, 220), 80)
    c.rect(cx - 50, cy - 260, cx + 50, cy - 150, (120, 60, 90), 235)
    c.rect(cx - 80, cy - 160, cx + 80, cy - 130, GOLD)
    c.ell(cx, cy - 330, 70, 90, GOLD); c.ell(cx, cy - 430, 22, 34, GOLD_L)
    for k in range(6):
        a = math.radians(k * 60)
        c.line([(cx + 150 * math.cos(a), cy + 40 + 150 * math.sin(a)), (cx + 185 * math.cos(a), cy + 40 + 185 * math.sin(a))], GOLD, 6)
    for k, x0 in enumerate([cx - 140, cx + 40, cx + 200]):  # scent wisps
        pts = [(x0 + 40 * math.sin(i * 0.6 + k), cy - 470 - i * 24) for i in range(9)]
        c.line(pts, (240, 220, 200), 5, 110)
    return c.finish()


def a_dawn():
    c = C(bg=False); sky(c, (24, 34, 70), (240, 160, 100), stars=40, seed=11)
    c.glow(W / 2, 760, 600, (255, 210, 140), 220)
    c.ell(W / 2, 780, 130, 130, (255, 232, 180))
    for k, (col, y, amp, f) in enumerate([((150, 90, 70), 760, 60, 340), ((110, 66, 58), 820, 70, 260), ((70, 44, 46), 900, 50, 200)]):
        pts = [(x, y + amp * math.sin(x / f + k * 1.7)) for x in range(-20, W + 40, 20)]
        c.poly(pts + [(W + 40, H), (-20, H)], col)
    return c.finish(0.4)


def a_cosmos():
    c = C(bg=False); c.vgrad(0, 0, W, H, (6, 10, 24), (18, 22, 48))
    rnd = random.Random(12)
    # milky band
    for _ in range(2200):
        t = rnd.random(); x = t * W; y = 200 + t * 600 + rnd.gauss(0, 90)
        r = rnd.uniform(0.6, 2.2); c.ell(x, y, r, r, (255, 240, 220), rnd.randint(40, 200))
    for _ in range(300):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H); r = rnd.uniform(0.8, 2.8)
        c.ell(x, y, r, r, (255, 246, 230), rnd.randint(80, 240))
    c.glow(W * 0.5, 520, 360, (120, 90, 160), 120); c.glow(W * 0.62, 470, 240, (200, 140, 120), 90)
    # planets
    for (x, y, r, col) in [(420, 760, 120, (196, 150, 100)), (1650, 330, 70, (110, 150, 200)), (1300, 820, 44, (180, 110, 90))]:
        c.glow(x, y, r * 2, col, 60); c.ell(x, y, r, r, col)
        c.ell(x - r * 0.25, y - r * 0.25, r * 0.75, r * 0.75, tuple(min(255, v + 25) for v in col), 120)
        c.ell(x + r * 0.35, y + r * 0.2, r * 0.8, r * 0.8, (0, 0, 0), 90)
    c.d.ellipse(c.B(420 - 210, 760 - 40, 420 + 210, 760 + 40), outline=(230, 200, 150, 200), width=int(5 * S))
    c.ell(420, 760 - 20, 120, 60, (196, 150, 100))
    return c.finish(0.4)


def a_tree():
    c = C(bg=False); sky(c, (60, 110, 160), (220, 210, 170), stars=0, seed=13)
    c.glow(W * 0.8, 260, 300, (255, 230, 170), 160); c.ell(W * 0.8, 260, 70, 70, (255, 240, 200))
    c.poly([(0, 820), (W, 780), (W, H), (0, H)], (88, 130, 60))
    for k, (y, col) in enumerate([(840, (100, 146, 66)), (920, (78, 118, 52))]):
        pts = [(x, y + 18 * math.sin(x / 200 + k)) for x in range(-20, W + 40, 40)]
        c.poly(pts + [(W + 40, H), (-20, H)], col)
    cx = W * 0.42
    c.poly([(cx - 40, 900), (cx + 40, 900), (cx + 22, 520), (cx - 22, 520)], (96, 64, 40))
    for (dx, dy) in [(-120, -60), (110, -80)]:
        c.line([(cx, 600), (cx + dx, 520 + dy)], (96, 64, 40), 24)
    rnd = random.Random(14)
    for _ in range(90):
        x = cx + rnd.gauss(0, 230); y = 420 + rnd.gauss(0, 120); r = rnd.uniform(50, 110)
        c.ell(x, y, r, r * 0.85, rnd.choice([(58, 120, 56), (70, 140, 62), (50, 104, 50), (86, 156, 70)]))
    for _ in range(40):
        x = cx + rnd.gauss(0, 220); y = 430 + rnd.gauss(0, 110)
        c.ell(x, y, 16, 16, rnd.choice([(220, 70, 50), (240, 150, 40), (200, 50, 60)]))
        c.ell(x - 5, y - 5, 5, 5, (255, 220, 200), 160)
    c.ell(cx, 905, 260, 30, (40, 70, 30), 120)
    return c.finish(0.35)


ART = dict(path=a_path, letter=a_letter, ark=a_ark, dates=a_dates, mosque=a_mosque, seal=a_seal,
           lamp=a_lamp, rain=a_rain, musk=a_musk, dawn=a_dawn, cosmos=a_cosmos, tree=a_tree)
TYPES = dict(arabic=s_arabic, title=s_title, section=s_section, quote=s_quote, statement=s_statement,
             count=s_count, end=s_end, art=lambda sp: ART[sp["art"]]())

if __name__ == "__main__":
    import os
    from script import SLIDES
    os.makedirs("art", exist_ok=True)
    keys = sys.argv[1:] or list(SLIDES)
    for k in keys:
        TYPES[SLIDES[k]["type"]](SLIDES[k]).save(f"art/{k}.png"); print("drew", k, flush=True)
