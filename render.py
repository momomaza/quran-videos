import os, sys
sys.path.insert(0, os.getcwd())
import json, math, re, subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont
OW, OH, FPS = 1920, 1080, 30
T = json.load(open("timing.json")); END = T[-1]["end"] + 3.0
sys.path.insert(1, os.path.dirname(os.path.abspath(__file__)))
import gestures
from script import LINES, SLIDES
GIDS = gestures.plan(LINES, SLIDES)
FIG_H, FIG_AT = 300, (1722, 1066)
def figs(im, t): return gestures.layer(im, T, GIDS, t, FIG_H, FIG_AT)
segs = []
for i, l in enumerate(T):
    if segs and segs[-1]["img"] == l["slide"]: segs[-1]["last"] = i
    else: segs.append(dict(img=l["slide"], first=i, last=i))
for j, s in enumerate(segs):
    s["t0"] = 0.0 if j == 0 else (T[s["first"] - 1]["end"] + T[s["first"]]["start"]) / 2
for j, s in enumerate(segs): s["t1"] = segs[j + 1]["t0"] if j + 1 < len(segs) else END
ART = {}
VID = {}
def art(k):
    if k not in ART: ART[k] = Image.open(f"art/{k}.png").convert("RGB")
    return ART[k]
def vid(k):
    if k not in VID:
        import glob
        fs = sorted(glob.glob(f"art/{k}_frames/*.jpg"))
        VID[k] = [Image.open(f).convert("RGB").resize((AW, AH), Image.BILINEAR) for f in fs] if fs else None
    return VID[k]
AW, AH = 2112, 1188
XF = 0.7
def cam(j, u):
    z0, z1 = (1.0, 1.06) if j % 2 == 0 else (1.06, 1.0)
    fx = [0.5, 0.45, 0.55][j % 3]; fy = 0.42
    e = 0.5 - 0.5 * math.cos(math.pi * u); z = z0 + (z1 - z0) * e
    cw, ch = AW / z / 1.1 * 1.1, AH / z
    cw = ch * OW / OH
    x0 = (AW - cw) * fx; y0 = (AH - ch) * fy
    return (x0, y0, x0 + cw, y0 + ch)
def frame_art(j, t):
    s = segs[j]; u = (t - s["t0"]) / max(0.01, s["t1"] - s["t0"])
    v = vid(s["img"])
    if v:
        n = len(v); i = int((t - s["t0"]) * 24) % (2 * n - 2) if n > 1 else 0
        src = v[i if i < n else 2 * n - 2 - i]
    else:
        src = art(s["img"])
    return src.resize((OW, OH), Image.BILINEAR, box=cam(j, u))
# ---- captions: phrase chunks, <= 46 chars, split at punctuation
chunks = []
for l in T:
    toks = l["text"].split()
    wts = [len(re.sub(r"[^\w']", "", w)) + 2.5 for w in toks]; tot = sum(wts)
    t = l["start"]; d = l["end"] - l["start"]; words = []
    for w, wt in zip(toks, wts): dd = d * wt / tot; words.append((w, t, t + dd)); t += dd
    cur = []
    for i, w in enumerate(words):
        cur.append(w); txt = " ".join(x[0] for x in cur)
        nxt = words[i + 1][0] if i + 1 < len(words) else None
        if nxt is None or len(txt + " " + nxt) > 46 or (re.search(r"[,.!?:]$", w[0]) and len(txt) > 18):
            chunks.append(dict(txt=txt, s=cur[0][1], e=cur[-1][2])); cur = []
for i, c in enumerate(chunks):
    nxt = chunks[i + 1]["s"] if i + 1 < len(chunks) else END
    c["e2"] = min(nxt, c["e"] + 0.5)
CF = ImageFont.truetype("" + os.environ.get("FD","/usr/share/fonts/truetype/google-fonts/") + "Poppins-Medium.ttf", 46)
CAP = {}
def cap_img(txt):
    if txt in CAP: return CAP[txt]
    d = ImageDraw.Draw(Image.new("L", (1, 1))); b = d.textbbox((0, 0), txt, font=CF)
    w, h = b[2] - b[0] + 56, 76
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    dd.rounded_rectangle([0, 0, w - 1, h - 1], 16, fill=(4, 10, 18, 170))
    dd.text((w / 2, h / 2 + 2), txt, font=CF, anchor="mm", fill=(250, 246, 236, 255))
    CAP[txt] = im; return im
def draw_caps(im, t):
    for c in chunks:
        if c["s"] - 0.05 <= t < c["e2"]:
            ci = cap_img(c["txt"]); a = min(1, (t - c["s"] + 0.05) / 0.12, (c["e2"] - t) / 0.12)
            if a < 1: ci = ci.copy(); ci.putalpha(ci.getchannel("A").point(lambda v: int(v * a)))
            im.paste(ci, (int(OW / 2 - ci.width / 2), 958), ci)
    return im
def srt():
    fmt = lambda t: "%02d:%02d:%02d,%03d" % (t // 3600, t % 3600 // 60, int(t % 60), int((t % 1) * 1000))
    with open("captions.srt", "w") as f:
        for i, c in enumerate(chunks): f.write(f"{i+1}\n{fmt(c['s'])} --> {fmt(c['e2'])}\n{c['txt']}\n\n")
def render_seg(j, path):
    s = segs[j]; f0 = int(round(s["t0"] * FPS)); f1 = int(round(s["t1"] * FPS))
    tmp = path.replace(".mp4", ".part.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                          "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
    for fr in range(f0, f1):
        t = fr / FPS; im = frame_art(j, t)
        if j > 0 and t - s["t0"] < XF:
            a = (t - s["t0"]) / XF; a = a * a * (3 - 2 * a)
            im = Image.blend(frame_art(j - 1, t), im, a)
        im = figs(im, t)
        if j == 0 and t < 1.2: im = Image.blend(Image.new("RGB", im.size, (0, 0, 0)), im, t / 1.2)
        if t > END - 2.0: im = Image.blend(im, Image.new("RGB", im.size, (0, 0, 0)), min(1, (t - END + 2.0) / 2.0))
        p.stdin.write(draw_caps(im, t).tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, path)
if __name__ == "__main__":
    os.makedirs("segs", exist_ok=True); srt()
    if sys.argv[1:2] == ["stills"]:
        for t in map(float, sys.argv[2:]):
            j = max(i for i, s in enumerate(segs) if s["t0"] <= t)
            draw_caps(figs(frame_art(j, t), t), t).save(f"segs/still_{t:06.1f}.jpg", quality=90)
        sys.exit()
    ids = [int(x) for x in sys.argv[1:]] or list(range(len(segs)))
    for j in ids: render_seg(j, f"segs/seg{j:02d}.mp4"); print("seg", j, flush=True)
