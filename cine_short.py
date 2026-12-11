"""Cinematic vertical Short (1080x1920) from Higgsfield b-roll clips + Kokoro narration.
Run from a folder holding script.py, voice.wav, timing.json (python3 cine_tts.py) and clips/<n>.mp4.
script.py needs: VERSE_AR, VERSE_EN, CINE = dict(kicker, hook, verse_ref, end_title, credits, shots=[(clip_no, t0, t1), ...],
verse_window=(t0, t1)). Writes cine_short.mp4 and cine_thumb.jpg."""
import os, sys, re, json, subprocess, numpy as np
sys.path.insert(0, os.getcwd())
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import script
C = script.CINE; T = json.load(open("timing.json"))
OW, OH, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
GF = os.environ.get("GFONTS", "/usr/share/fonts/truetype/google-fonts/")
AMIRI_Q = os.path.join(HERE, "fonts", "Amiri-1.000", "AmiriQuran.ttf")
GOLD, GOLD_L, CREAM = (214, 175, 85), (238, 205, 130), (248, 242, 228)
def F(n, s): return ImageFont.truetype(n if n.startswith("/") else GF + n, s)
END = C["shots"][-1][2]
XF = 0.45  # crossfade seconds

# ---------- prepare each shot: stretch the clip to fill its window, scale/crop to 1080x1920 ----------
os.makedirs("prep", exist_ok=True)
def dur(p): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))
for i, (clip, t0, t1) in enumerate(C["shots"]):
    need = t1 - t0 + XF + 0.1; src = f"clips/{clip}.mp4"; d = dur(src)
    f = max(1.0, need / d)  # slow down only (never speed up)
    vf = f"setpts={f:.4f}*PTS,scale={OW}:{OH}:force_original_aspect_ratio=increase,crop={OW}:{OH},fps={FPS},eq=saturation=1.08:contrast=1.04"
    if f > 1.05: vf = f"setpts={f:.4f}*PTS,minterpolate=fps={FPS}:mi_mode=blend,scale={OW}:{OH}:force_original_aspect_ratio=increase,crop={OW}:{OH},eq=saturation=1.08:contrast=1.04"
    out = f"prep/s{i}.mp4"
    if not os.path.exists(out):
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-an", "-vf", vf, "-t", f"{need:.2f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", out], check=True)
def frames(p):
    pr = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", p, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    last = None
    while True:
        b = pr.stdout.read(OW * OH * 3)
        if len(b) < OW * OH * 3: break
        last = np.frombuffer(b, np.uint8).reshape(OH, OW, 3); yield last
    while last is not None: yield last  # hold last frame if short

# ---------- static overlays ----------
def shadow_text(im, xy, s, font, fill, anchor="mm", blur=12, sh=200, stroke=0, **kw):
    lay = Image.new("L", im.size, 0); ImageDraw.Draw(lay).text(xy, s, font=font, fill=sh, anchor=anchor, stroke_width=stroke + 6, **kw)
    im.paste((0, 0, 0), (0, 0), lay.filter(ImageFilter.GaussianBlur(blur)))
    ImageDraw.Draw(im).text(xy, s, font=font, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=(0, 0, 0), **kw)
def wrap(s, font, maxw):
    d = ImageDraw.Draw(Image.new("L", (1, 1))); words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    return lines + [cur] if cur else lines
def grad(h, top=True, a=170):
    g = Image.new("L", (OW, h)); px = np.linspace(a, 0, h) if top else np.linspace(0, a, h)
    g.putdata(np.repeat(px.astype(np.uint8), OW).tolist()); return g
TOPG, BOTG = grad(420, True, 160), grad(760, False, 190)

kicker = Image.new("RGBA", (OW, OH), (0, 0, 0, 0))
shadow_text(kicker, (OW / 2, 170), C["kicker"], F("Poppins-Medium.ttf", 40), GOLD, blur=8)

hook = Image.new("RGBA", (OW, OH), (0, 0, 0, 0)); fh = F("Poppins-Bold.ttf", 84)
hl = wrap(C["hook"], fh, 940)
for i, l in enumerate(hl): shadow_text(hook, (OW / 2, 520 + i * 104 - 52 * (len(hl) - 1)), l, fh, CREAM, blur=16, stroke=2)

verse = Image.new("RGBA", (OW, OH), (0, 0, 0, 0)); vd = ImageDraw.Draw(verse)
fa = F(AMIRI_Q, 76); al = wrap(script.VERSE_AR, fa, 900)  # wrap() measures LTR; fine for line breaking
fe = F("Lora-Italic-Variable.ttf", 46); el = wrap(script.VERSE_EN, fe, 900)
ph = len(al) * 150 + len(el) * 62 + 150; y0 = 760 - ph / 2
panel = Image.new("L", (OW, OH), 0); ImageDraw.Draw(panel).rounded_rectangle([50, y0, OW - 50, y0 + ph], 40, fill=150)
verse.paste((5, 12, 22, 255), (0, 0), panel.filter(ImageFilter.GaussianBlur(3)))
vd.rounded_rectangle([50, y0, OW - 50, y0 + ph], 40, outline=(*GOLD, 170), width=3)
y = y0 + 95
for l in al: vd.text((OW / 2, y), l, font=fa, fill=(*GOLD_L, 255), anchor="mm", direction="rtl", language="ar"); y += 150
y -= 40
for l in el: vd.text((OW / 2, y), l, font=fe, fill=(*CREAM, 255), anchor="mm"); y += 62
vd.text((OW / 2, y + 10), C["verse_ref"], font=F("Poppins-Medium.ttf", 34), fill=(*GOLD, 255), anchor="mm")

endc = Image.new("RGBA", (OW, OH), (0, 0, 0, 0)); fe2 = F("Poppins-Bold.ttf", 78)
for i, l in enumerate(wrap(C["end_title"], fe2, 940)): shadow_text(endc, (OW / 2, 640 + i * 96), l, fe2, CREAM, blur=16, stroke=2)
fc = F("Poppins-Regular.ttf", 27)
for i, l in enumerate(C["credits"]): shadow_text(endc, (OW / 2, 1700 + i * 40), l, fc, (225, 220, 205), blur=6)

# ---------- captions: 1-4 word punchy chunks ----------
chunks = []
for l in T:
    toks = l["text"].split(); wts = [len(re.sub(r"[^\w']", "", w)) + 2.5 for w in toks]; tot = sum(wts)
    t = l["start"]; d = l["end"] - l["start"]; cur = []; cs = t
    for i, (w, wt) in enumerate(zip(toks, wts)):
        dd = d * wt / tot; cur.append(w); t += dd
        if len(cur) >= 4 or re.search(r"[,.!?:]$", w) or i == len(toks) - 1:
            chunks.append(dict(txt=" ".join(cur), s=cs, e=t)); cur = []; cs = t
for i, c in enumerate(chunks): c["e"] = min(chunks[i + 1]["s"] if i + 1 < len(chunks) else END, c["e"] + 0.25)
fcap = F("Poppins-Bold.ttf", 70); CAP = {}
def cap(txt):
    if txt not in CAP:
        im = Image.new("RGBA", (OW, 260), (0, 0, 0, 0)); lines = wrap(txt.upper(), fcap, 960)
        for i, l in enumerate(lines): shadow_text(im, (OW / 2, 130 + (i - (len(lines) - 1) / 2) * 84), l, fcap, (255, 222, 120) if i == 0 else CREAM, blur=10, stroke=5)
        CAP[txt] = im
    return CAP[txt]
VW = C["verse_window"]

def alpha(t, a, b, f=0.35): return max(0.0, min(1.0, (t - a) / f, (b - t) / f))
def comp(base, ov, a):
    if a <= 0: return base
    if a < 1: o = ov.copy(); o.putalpha(o.getchannel("A").point(lambda v: int(v * a))); ov = o
    base.alpha_composite(ov); return base

# ---------- render ----------
gens = [frames(f"prep/s{i}.mp4") for i in range(len(C["shots"]))]
enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-",
                        "-i", "mix.wav", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                        "-shortest", "-movflags", "+faststart", "cine_short.mp4"], stdin=subprocess.PIPE)
N = int(END * FPS); cur = {}
for n in range(N):
    t = n / FPS; act = [i for i, (_, a, b) in enumerate(C["shots"]) if a - 1e-6 <= t < b + XF]
    for i in act:
        if i not in cur: cur[i] = None
    fr = {}
    for i in list(cur):
        if i in act: fr[i] = next(gens[i])
        else: del cur[i]
    i0 = act[0]; img = fr[i0].astype(np.float32)
    if len(act) > 1:
        i1 = act[1]; w = (t - C["shots"][i1][1]) / XF if t >= C["shots"][i1][1] else 0
        img = img * (1 - w) + fr[i1].astype(np.float32) * w if w > 0 else img
        if w >= 1: pass
    if t < 0.4: img *= t / 0.4
    if t > END - 0.8: img *= max(0, (END - t) / 0.8)
    im = Image.fromarray(img.clip(0, 255).astype(np.uint8)).convert("RGBA")
    im.paste((0, 0, 0), (0, 0), TOPG); im.paste((0, 0, 0), (0, OH - 760), BOTG)
    im = comp(im, kicker, 1.0)
    im = comp(im, hook, alpha(t, 0.2, C["hook_until"]))
    im = comp(im, verse, alpha(t, VW[0], VW[1], 0.4))
    im = comp(im, endc, alpha(t, C["end_from"], END + 1, 0.5))
    for c in chunks:
        if c["s"] <= t < c["e"] and not (C["end_from"] <= t): im.alpha_composite(cap(c["txt"]), (0, 1310 if not (VW[0] <= t < VW[1]) else 1440)); break
    enc.stdin.write(im.convert("RGB").tobytes())
    if len(act) > 1 and t >= C["shots"][act[1]][1] + XF: pass
enc.stdin.close(); enc.wait()
# thumbnail from the hook frame
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "1.8", "-i", "cine_short.mp4", "-frames:v", "1", "-q:v", "2", "cine_thumb.jpg"], check=True)
print("wrote cine_short.mp4", round(END, 1), "s")
