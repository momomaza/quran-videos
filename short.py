"""Vertical YouTube Short (1080x1920, ~40-55 s) from the day's script.
Needs: script.py with SHORT_LINES = [(slide_key, text, pause), ...] whose slide keys already exist in art/ (run slides.py first),
plus META. Writes short.mp4 and short_thumb.jpg. Run from the day's working folder:  python3 short.py"""
import os, sys, re, math, subprocess, numpy as np, soundfile as sf
sys.path.insert(0, os.getcwd()); sys.path.insert(1, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from script import SHORT_LINES, META, SLIDES
import gestures
import tts  # reuses the Kokoro voice + pronunciation map (main block is guarded)

VOICE, SPEED, SR = "bm_george", 0.95, 24000
OW, OH, FPS = 1080, 1920, 30
FD = "/usr/share/fonts/truetype/google-fonts/"
NAVY0, NAVY1 = (9, 20, 34), (18, 40, 60)
GOLD, CREAM = (214, 175, 85), (243, 234, 215)

# ---- voice ----
out = [np.zeros(int(0.4 * SR), np.float32)]; t = 0.4; T = []
for ln in SHORT_LINES:
    slide, text, pause = ln[:3]
    a, _ = tts.k.create(tts.phon(text), voice=VOICE, speed=SPEED, lang="en-gb", is_phonemes=True)
    idx = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, idx[0] - 240):idx[-1] + 600]
    T.append(dict(slide=slide, text=text, start=t, end=t + len(a) / SR))
    out += [a, np.zeros(int(pause * SR), np.float32)]; t += len(a) / SR + pause
END = t + 2.6  # room for the end card
v = np.concatenate(out); v = np.pad(v, (0, int(END * SR) - len(v)))
rng = np.random.default_rng(3); x = np.cumsum(rng.normal(0, 1, len(v))); x -= np.convolve(x, np.ones(4000) / 4000, "same")
bed = x / np.abs(x).max() * 0.02
mix = v / np.abs(v).max() * 0.9 + bed; fo = int(1.5 * SR); mix[-fo:] *= np.linspace(1, 0, fo)
sf.write("short.wav", mix.astype(np.float32), SR)
print("short length", round(END, 1), "s")
assert END <= 59, "Short too long: trim SHORT_LINES"

# ---- background + header ----
def F(n, s): return ImageFont.truetype(FD + n, s)
bg = Image.new("RGB", (OW, OH), NAVY0); d = ImageDraw.Draw(bg)
for y in range(OH):
    u = y / OH; d.line([(0, y), (OW, y)], fill=tuple(int(NAVY1[i] + (NAVY0[i] - NAVY1[i]) * u) for i in range(3)))
glow = Image.new("L", (OW, OH), 0); ImageDraw.Draw(glow).ellipse([90, 520, 990, 1300], fill=90)
bg.paste((150, 120, 60), (0, 0), glow.filter(ImageFilter.GaussianBlur(160)))
d = ImageDraw.Draw(bg)
surah_line = META.get("short_kicker", META["title"].split("|")[-1].strip().upper())
d.text((OW / 2, 250), surah_line, font=F("Poppins-Medium.ttf", 44), fill=GOLD, anchor="mm")
hook = META.get("short_hook", META["thumb_text"])
f = F("Poppins-Bold.ttf", 66); words = hook.split(); lines = []; cur = ""
for w in words:
    tt = (cur + " " + w).strip()
    if d.textlength(tt, font=f) <= 960: cur = tt
    else: lines.append(cur); cur = w
lines.append(cur)
for i, l in enumerate(lines): d.text((OW / 2, 350 + i * 82), l, font=f, fill=CREAM, anchor="mm")
d.line([(340, 350 + len(lines) * 82), (740, 350 + len(lines) * 82)], fill=GOLD, width=3)

ART = {}
def art(k):
    if k not in ART:
        im = Image.open(f"art/{k}.png").convert("RGB")  # 2112x1188 -> crop 4% border, fit width
        w, h = im.size; im = im.crop((int(w * .04), int(h * .04), int(w * .96), int(h * .92)))
        ART[k] = im.resize((OW, int(OW * im.height / im.width)), Image.LANCZOS)
    return ART[k]
PY = 640
def panel(k, u):
    im = art(k); z = 1.0 + 0.05 * u
    w, h = int(im.width * z), int(im.height * z); im = im.resize((w, h), Image.BILINEAR)
    l, tp = (w - OW) // 2, (h - ART[k].height) // 2
    return im.crop((l, tp, l + OW, tp + ART[k].height))

# ---- captions: short chunks, big text ----
chunks = []
for l in T:
    toks = l["text"].split(); wts = [len(re.sub(r"[^\w']", "", w)) + 2.5 for w in toks]; tot = sum(wts)
    tt = l["start"]; dd = l["end"] - l["start"]; cur = []
    for i, (w, wt) in enumerate(zip(toks, wts)):
        cur.append((w, tt, tt + dd * wt / tot)); tt += dd * wt / tot
        txt = " ".join(c[0] for c in cur); nxt = toks[i + 1] if i + 1 < len(toks) else None
        if nxt is None or len(txt + " " + nxt) > 22 or (re.search(r"[,.!?:]$", w) and len(txt) > 10):
            chunks.append(dict(txt=txt, s=cur[0][1], e=cur[-1][2])); cur = []
for i, c in enumerate(chunks): c["e2"] = min(chunks[i + 1]["s"] if i + 1 < len(chunks) else END, c["e"] + 0.4)
CF = F("Poppins-Bold.ttf", 68)
def draw_cap(im, t):
    for c in chunks:
        if c["s"] - 0.03 <= t < c["e2"]:
            dd = ImageDraw.Draw(im, "RGBA"); b = dd.textbbox((0, 0), c["txt"], font=CF); w = b[2] - b[0] + 60
            dd.rounded_rectangle([OW / 2 - w / 2, 1360, OW / 2 + w / 2, 1470], 22, fill=(4, 10, 18, 190))
            dd.text((OW / 2, 1417), c["txt"], font=CF, fill=(250, 246, 236), anchor="mm")
    return im

endcard = bg.copy(); de = ImageDraw.Draw(endcard)
de.text((OW / 2, 900), "Full explanation", font=F("Poppins-Bold.ttf", 80), fill=CREAM, anchor="mm")
de.text((OW / 2, 1000), "on the channel", font=F("Poppins-Bold.ttf", 80), fill=CREAM, anchor="mm")
de.text((OW / 2, 1120), "One verse a day", font=F("Poppins-Medium.ttf", 48), fill=GOLD, anchor="mm")
de.text((OW / 2, 1700), "Adapted from The Ocean of the Quran (EQTP) · Translation: Ali Quli Qarai", font=F("Poppins-Regular.ttf", 26), fill=(200, 196, 185), anchor="mm")
de.text((OW / 2, 1740), "Arabic text: Tanzil Project (CC BY 3.0)", font=F("Poppins-Regular.ttf", 26), fill=(200, 196, 185), anchor="mm")

GIDS = gestures.plan(SHORT_LINES, SLIDES)
segs = []
for i, l in enumerate(T):
    if segs and segs[-1]["k"] == l["slide"]: continue
    segs.append(dict(k=l["slide"], t0=0.0 if not segs else (T[i - 1]["end"] + l["start"]) / 2))
for j, s in enumerate(segs): s["t1"] = segs[j + 1]["t0"] if j + 1 < len(segs) else T[-1]["end"] + 0.6
def frame(t):
    if t >= segs[-1]["t1"]:
        a = min(1, (t - segs[-1]["t1"]) / 0.4); last = frame(segs[-1]["t1"] - 0.001)
        return Image.blend(last, endcard, a)
    j = max(i for i, s in enumerate(segs) if s["t0"] <= t); s = segs[j]
    u = (t - s["t0"]) / max(.01, s["t1"] - s["t0"])
    im = bg.copy(); p = panel(s["k"], u); im.paste(p, (0, PY))
    if j > 0 and t - s["t0"] < 0.5:
        pa = panel(segs[j - 1]["k"], 1.0); prev = bg.copy(); prev.paste(pa, (0, PY))
        a = (t - s["t0"]) / 0.5; im = Image.blend(prev, im, a * a * (3 - 2 * a))
    return draw_cap(gestures.layer(im, T, GIDS, t, 360, (540, 1888)), t)

if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]:
        for tt in map(float, sys.argv[2:]): frame(tt).save(f"short_still_{tt:04.1f}.jpg", quality=88)
        sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS),
                          "-i", "-", "-i", "short.wav", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", "short.mp4"], stdin=subprocess.PIPE)
    for fr in range(int(END * FPS)):
        t = fr / FPS; im = frame(t)
        if t < 0.4: im = Image.blend(Image.new("RGB", im.size), im, t / 0.4)
        p.stdin.write(im.tobytes())
    p.stdin.close(); assert p.wait() == 0
    frame(segs[0]["t0"] + 1.0).save("short_thumb.jpg", quality=90)
    print("wrote short.mp4")
