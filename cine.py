"""Cinematic renderer for the new-style videos (long 16:9 episodes and 9:16 Shorts).

Two stages, so the heavy render can run wherever the images are:
  python3 cine.py prep long            -> build/long/{voice.wav, plan.json, ov_*.png, cap_*.png}
  python3 cine.py prep short 12-20     -> build/short_12-20/...
  python3 cine.py render build/long IMG_DIR OUT.mp4 [workers] [part i/n]
Run `prep` from the folder holding episode.py (needs Kokoro models + fonts next to this file).
`render` needs only numpy, Pillow and ffmpeg plus the build folder and the background images (IMG_DIR/<key>.png).
"""
import os, sys, re, json, math, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
GF = os.environ.get("GFONTS", "/usr/share/fonts/truetype/google-fonts/")
AMIRI_Q = os.path.join(HERE, "fonts", "Amiri-1.000", "AmiriQuran.ttf")
GOLD, GOLD_L, CREAM, INK = (214, 175, 85), (238, 205, 130), (248, 242, 228), (6, 12, 22)
FPS = 25
XF = 0.6  # crossfade between scenes (s)


def F(name, size):
    p = name if name.startswith("/") else (os.path.join(GF, name) if os.path.exists(os.path.join(GF, name)) else os.path.join(HERE, "fonts", name))
    return ImageFont.truetype(p, size)


def strip(s): return s.replace("*", "")


# ------------------------------------------------------------------ drawing helpers
def shadow_text(im, xy, s, font, fill, anchor="mm", blur=10, sh=190, stroke=0, **kw):
    lay = Image.new("L", im.size, 0)
    ImageDraw.Draw(lay).text(xy, s, font=font, fill=sh, anchor=anchor, stroke_width=stroke + 5, **kw)
    im.paste((0, 0, 0), (0, 0), lay.filter(ImageFilter.GaussianBlur(blur)))
    ImageDraw.Draw(im).text(xy, s, font=font, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=(0, 0, 0), **kw)


def wrap(s, font, maxw, **kw):
    d = ImageDraw.Draw(Image.new("L", (1, 1))); out, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font, **kw) <= maxw: cur = t
        else:
            if cur: out.append(cur)
            cur = w
    return out + ([cur] if cur else [])


def ornament(d, x, y, w, col=GOLD):
    d.line([(x - w / 2, y), (x - 22, y)], fill=col, width=3); d.line([(x + 22, y), (x + w / 2, y)], fill=col, width=3)
    d.polygon([(x, y - 11), (x + 11, y), (x, y + 11), (x - 11, y)], fill=col)


def overlay(ov, W, H, meta):
    """Full-frame RGBA overlay for one scene. Returns (image, dim) where dim darkens the background."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); t = ov["t"]; v = H > W
    s = W / 1920 if not v else 1080 / 1920 * 1.55  # type scale
    cx = W / 2
    if t == "hook":
        f = F("Poppins-Bold.ttf", int(104 * s * (1.4 if v else 1))); lines = []
        for part in ov["text"].split("\n"): lines += wrap(part, f, W * 0.86)
        lh = f.size * 1.18; y0 = (H * (0.42 if not v else 0.40)) - lh * (len(lines) - 1) / 2
        for i, l in enumerate(lines): shadow_text(im, (cx, y0 + i * lh), l, f, CREAM if i else GOLD_L, blur=18, stroke=2)
        return im, 0.26
    if t == "title":
        shadow_text(im, (cx, H * 0.36), ov["kicker"], F("Poppins-Medium.ttf", int(40 * s)), GOLD, blur=8)
        ft = F("Lora-Variable.ttf", int(132 * s)); ft.set_variation_by_name("Bold")
        tl = wrap(ov["title"], ft, W * 0.88); lh = ft.size * 1.1
        for i, l in enumerate(tl): shadow_text(im, (cx, H * 0.47 + i * lh), l, ft, CREAM, blur=16)
        yb = H * 0.47 + (len(tl) - 1) * lh
        ornament(d, cx, yb + 95 * s, 560 * s)
        shadow_text(im, (cx, yb + 165 * s), ov["sub"], F("Lora-Italic-Variable.ttf", int(52 * s)), GOLD_L, blur=8)
        return im, 0.34
    if t == "chapter":
        shadow_text(im, (cx, H * 0.40), "PART " + ["ONE", "TWO", "THREE", "FOUR", "FIVE", "SIX"][int(ov["n"]) - 1],
                    F("Poppins-Medium.ttf", int(42 * s)), GOLD, blur=8)
        ft = F("Lora-Variable.ttf", int(116 * s)); ft.set_variation_by_name("Bold")
        tl = wrap(ov["title"], ft, W * 0.88)
        for i, l in enumerate(tl): shadow_text(im, (cx, H * 0.51 + i * ft.size * 1.1), l, ft, CREAM, blur=16)
        ornament(d, cx, H * 0.51 + (len(tl) - 1) * ft.size * 1.1 + 100 * s, 420 * s)
        return im, 0.38
    if t == "card":
        f = F("Lora-Variable.ttf", int(84 * s)); f.set_variation_by_name("SemiBold"); lines = []
        for i, l in enumerate(ov["lines"]):
            for w in wrap(l, f, W * 0.86): lines.append((w, i))
        lh = f.size * 1.32; y0 = H * (0.42 if not v else 0.40) - lh * (len(lines) - 1) / 2
        for j, (l, i) in enumerate(lines): shadow_text(im, (cx, y0 + j * lh), l, f, GOLD_L if i == 0 else CREAM, blur=14)
        return im, 0.41
    if t == "verse":
        pw = W * (0.84 if not v else 0.90)
        fa = F(AMIRI_Q, int((78 if not v else 70) * s * (1 if len(ov["ar"]) < 70 else 0.86)))
        al = wrap(ov["ar"], fa, pw - 80 * s, direction="rtl", language="ar")
        fe = F("Lora-Italic-Variable.ttf", int((44 if not v else 40) * s)); el = wrap(ov["en"], fe, pw - 90 * s)
        ah, eh = fa.size * 1.75, fe.size * 1.35
        ph = len(al) * ah + len(el) * eh + 150 * s; y0 = H * (0.42 if not v else 0.40) - ph / 2; x0 = cx - pw / 2
        pan = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(pan).rounded_rectangle([x0, y0, x0 + pw, y0 + ph], 30 * s, fill=(*INK, 200))
        im.alpha_composite(pan); d = ImageDraw.Draw(im)
        d.rounded_rectangle([x0, y0, x0 + pw, y0 + ph], 30 * s, outline=(*GOLD, 190), width=max(2, int(3 * s)))
        y = y0 + 40 * s + ah / 2
        for l in al: d.text((cx, y), l, font=fa, fill=(*GOLD_L, 255), anchor="mm", direction="rtl", language="ar"); y += ah
        y += 26 * s - ah / 2 + eh / 2
        for l in el: d.text((cx, y), l, font=fe, fill=(*CREAM, 255), anchor="mm"); y += eh
        d.text((cx, y + 22 * s), ov["ref"] + " · Qarai", font=F("Poppins-Medium.ttf", int(32 * s)), fill=(*GOLD, 255), anchor="mm")
        return im, 0.38
    if t == "end":
        shadow_text(im, (cx, H * 0.33), "NEXT", F("Poppins-Medium.ttf", int(42 * s)), GOLD, blur=8)
        f = F("Lora-Variable.ttf", int(64 * s)); f.set_variation_by_name("SemiBold")
        for i, l in enumerate(wrap(meta["next_text"].replace("Next: ", ""), f, W * 0.8)):
            shadow_text(im, (cx, H * 0.42 + i * f.size * 1.25), l, f, CREAM, blur=12)
        fc = F("Poppins-Regular.ttf", int(26 * s))
        for i, l in enumerate(meta["credits"]): shadow_text(im, (cx, H * 0.70 + i * 40 * s), l, fc, (225, 220, 205), blur=6)
        return im, 0.41
    raise ValueError(t)


def caption_img(txt, W, vertical):
    """One caption chunk. *word* = gold."""
    s = W / 1920 if not vertical else 1.0
    f = F("Poppins-Bold.ttf", int((50 if not vertical else 68) * s))
    toks = txt.split(); maxw = W * (0.80 if not vertical else 0.86)
    if vertical: toks = [t.upper() for t in toks]
    d = ImageDraw.Draw(Image.new("L", (1, 1))); lines, cur = [], []
    for tk in toks:
        trial = " ".join(x.replace("*", "") for x in cur + [tk])
        if d.textlength(trial, font=f) <= maxw: cur.append(tk)
        else: lines.append(cur); cur = [tk]
    if cur: lines.append(cur)
    lh = f.size * 1.25; h = int(lh * len(lines) + 60)
    im = Image.new("RGBA", (W, h), (0, 0, 0, 0))
    for li, words in enumerate(lines):
        plain = " ".join(w.replace("*", "") for w in words); x = W / 2 - d.textlength(plain, font=f) / 2; y = 30 + li * lh + lh / 2
        for w in words:
            word = w.replace("*", "") + " "; col = GOLD_L if "*" in w else CREAM
            shadow_text(im, (x, y), word, f, col, anchor="lm", blur=8, stroke=3 if vertical else 2)
            x += d.textlength(word, font=f)
    return im


def mark_words(text):
    """'a *b c* d' -> ['a', '*b*', '*c*', 'd'] so every highlighted word carries its own markers."""
    out, on = [], False
    for w in text.split():
        st = w.startswith("*"); en = w.rstrip(".,!?:;’'").endswith("*") and len(w.replace("*", "")) > 0
        if st: on = True
        core = w.replace("*", "")
        out.append("*" + core + "*" if on else core)
        if en: on = False
    return out


def chunks(text, t0, t1, maxw):
    toks = mark_words(text); wts = [len(re.sub(r"[^\w']", "", w)) + 2.5 for w in toks]; tot = sum(wts); out, cur, t, cs = [], [], t0, t0
    for i, (w, wt) in enumerate(zip(toks, wts)):
        t += (t1 - t0) * wt / tot; cur.append(w)
        nxt = toks[i + 1] if i + 1 < len(toks) else ""
        if (len(cur) >= maxw or (re.search(r"[.!?:]\*?$", w) and len(cur) >= 2) or (re.search(r"[,;]\*?$", w) and len(cur) >= 3)
                or (len(cur) >= maxw - 2 and len(nxt) <= 3) or i == len(toks) - 1):
            out.append(dict(txt=" ".join(cur), s=cs, e=t)); cur, cs = [], t
    return out


# ------------------------------------------------------------------ prep (TTS + overlays)
def load_audio(p, SR=24000):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", p, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)


def write_wav(p, a, SR=24000):
    import wave
    with wave.open(p, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(a, -1, 1) * 32767).astype("<i2").tobytes())


def ext_lines(lines, out_wav, adir):
    """Narration recorded elsewhere (e.g. ElevenLabs via Higgsfield): adir/line_00.mp3, line_01.mp3 ..."""
    SR = 24000; out = [np.zeros(int(0.3 * SR), np.float32)]; t = 0.3; T = []
    for i, (text, pause) in enumerate(lines):
        p = next(os.path.join(adir, f"line_{i:02d}{e}") for e in (".wav", ".mp3", ".m4a") if os.path.exists(os.path.join(adir, f"line_{i:02d}{e}")))
        a = load_audio(p, SR); idx = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, idx[0] - 240):idx[-1] + 600]
        T.append(dict(start=t, end=t + len(a) / SR)); out += [a, np.zeros(int(pause * SR), np.float32)]; t += len(a) / SR + pause
    write_wav(out_wav, np.concatenate(out), SR); return T, t


def tts_lines(lines, out_wav, voice="bm_george", speed=0.95):
    sys.path.insert(0, HERE); import soundfile as sf
    from kokoro_onnx import Kokoro
    k = Kokoro(os.path.join(HERE, "models", "kokoro-v1.0.onnx"), os.path.join(HERE, "models", "voices-v1.0.bin"))
    SR = 24000; out = [np.zeros(int(0.4 * SR), np.float32)]; t = 0.4; T = []
    fix = {"wārid": "waarid", "biḍāʿah": "bidaa-ah", "zāhidīn": "zaahideen", "al-ʿAzīz": "al-Azeez", "Ḥukm": "Hukm", "ḥukm": "hukm",
           "ʿilm": "ilm", "Ashudd": "Ashudd", "Bakhs": "Bakhs", "Zamakhshari": "Zamakh-shari", "Qurtubi": "Kurtubi", "Suyuti": "Suyooti",
           "Tabatabai": "Taba-taba-ee", "Yusuf": "Yoosuf", "Allamah": "Allaamah"}
    for text, pause in lines:
        say = strip(text)
        for a, b in fix.items(): say = say.replace(a, b)
        a, _ = k.create(say, voice=voice, speed=speed, lang="en-gb")
        idx = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, idx[0] - 240):idx[-1] + 600]
        T.append(dict(start=t, end=t + len(a) / SR)); out += [a, np.zeros(int(pause * SR), np.float32)]; t += len(a) / SR + pause
    sf.write(out_wav, np.concatenate(out), SR); return T, t


def prep(kind, key=None):
    sys.path.insert(0, os.getcwd()); import episode as E
    vertical = kind == "short"; W, H = (1080, 1920) if vertical else (1920, 1080)
    bd = os.path.join("build", "long" if not vertical else "short_" + key); os.makedirs(bd, exist_ok=True)
    meta = dict(E.META); meta["credits"] = ["Adapted from the Exposition in The Ocean of the Quran (EQTP) · theoceanofthequran.org",
                                            "Translation: Ali Quli Qarai · Arabic text: Tanzil Project (CC BY 3.0)",
                                            "Illustrative imagery generated with AI (Higgsfield) · no prophets or people depicted"]
    if not vertical:
        scenes = [dict(bg=s["bg"], move=s["move"], ov=s.get("ov"), lines=s["lines"]) for s in E.SCENES]
    else:
        S = E.SHORTS[key]; scenes = []
        for i, (bg, text, pause, ov) in enumerate(S["lines"]):
            o = dict(t="hook", text=S["hook"]) if i == 0 else (dict(t="verse", ar=S["ar"], en=S["en"], ref=S["ref"]) if ov == "verse" else None)
            mv = ["in", "up", "out", "left", "in", "right"][i % 6]
            if scenes and scenes[-1]["bg"] == bg and o is None: scenes[-1]["lines"].append((text, pause)); continue
            scenes.append(dict(bg=bg, move=mv, ov=o, lines=[(text, pause)], hook_only=i == 0))
    flat = [ln for s in scenes for ln in s["lines"]]
    cache = os.path.join(bd, "tts.json"); key_ = json.dumps(flat)
    if os.path.exists(cache) and json.load(open(cache))["key"] == key_ and os.path.exists(os.path.join(bd, "voice.wav")):
        c = json.load(open(cache)); T, total = c["T"], c["total"]
    else:
        adir = os.environ.get("AUDIO_DIR")
        T, total = ext_lines(flat, os.path.join(bd, "voice.wav"), adir) if adir else tts_lines(flat, os.path.join(bd, "voice.wav"))
        json.dump(dict(key=key_, T=T, total=total), open(cache, "w"))
    plan = dict(W=W, H=H, vertical=vertical, total=total + 0.2, scenes=[], caps=[])
    k = 0; capn = 0
    for si, s in enumerate(scenes):
        st = T[k]["start"] - 0.35 if si else 0.0
        lt = T[k:k + len(s["lines"])]; k += len(s["lines"])
        sc = dict(bg=s["bg"], move=s["move"], start=st)
        if s.get("ov"):
            ovim, dim = overlay(s["ov"], W, H, meta); p = f"ov_{si:02d}.png"; ovim.save(os.path.join(bd, p)); sc["ov"] = p; sc["dim"] = dim
            sc["ov_type"] = s["ov"]["t"]
            if vertical and si == 0: sc["ov_until"] = min(lt[-1]["end"], 3.2)
        plan["scenes"].append(sc)
        for (text, _), tt in zip(s["lines"], lt):
            if s.get("ov") and s["ov"]["t"] in ("end",): continue
            for c in chunks(text, tt["start"], tt["end"], 4 if vertical else 8):
                im = caption_img(c["txt"], W, vertical); p = f"cap_{capn:03d}.png"; im.save(os.path.join(bd, p)); capn += 1
                plan["caps"].append(dict(p=p, s=c["s"], e=c["e"], h=im.size[1]))
    for i, sc in enumerate(plan["scenes"]): sc["end"] = plan["scenes"][i + 1]["start"] if i + 1 < len(plan["scenes"]) else plan["total"]
    json.dump(plan, open(os.path.join(bd, "plan.json"), "w"), indent=1)
    print("prep", bd, "scenes", len(scenes), "caps", capn, "length", round(plan["total"], 1), "s")


# ------------------------------------------------------------------ render
def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)


class BG:
    def __init__(self, imgdir, W, H):
        self.dir, self.W, self.H, self.cache = imgdir, W, H, {}

    def get(self, key):
        if key not in self.cache:
            p = next(os.path.join(self.dir, key + e) for e in (".png", ".jpg", ".jpeg") if os.path.exists(os.path.join(self.dir, key + e)))
            im = Image.open(p).convert("RGB"); sc = max(self.W * 1.22 / im.width, self.H * 1.22 / im.height)
            im = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)
            if len(self.cache) > 4: self.cache.pop(next(iter(self.cache)))
            self.cache[key] = im
        return self.cache[key]

    def frame(self, key, move, u):
        fd = os.path.join(self.dir, key + "_frames")
        if os.path.isdir(fd):
            if key not in self.cache: self.cache[key] = sorted(os.listdir(fd))
            fs = self.cache[key]; f = fs[min(len(fs) - 1, int(max(0, u) * (len(fs) - 1)))]
            im = Image.open(os.path.join(fd, f)).convert("RGB")
            return im if im.size == (self.W, self.H) else im.resize((self.W, self.H), Image.BICUBIC)
        im = self.get(key); iw, ih = im.size; W, H = self.W, self.H; e = ease(u)
        base = max(W / iw, H / ih) * 1.0  # scale at which output just covers
        z0, z1 = {"in": (1.0, 1.13), "out": (1.13, 1.0)}.get(move, (1.10, 1.10))
        z = z0 + (z1 - z0) * e; cw, ch = (W / base) / z, (H / base) / z
        cx, cy = iw / 2, ih / 2; mx, my = (iw - cw) / 2, (ih - ch) / 2
        if move == "left": cx = iw / 2 + mx * 0.8 * (1 - 2 * e)
        if move == "right": cx = iw / 2 - mx * 0.8 * (1 - 2 * e)
        if move == "up": cy = ih / 2 + my * 0.8 * (1 - 2 * e)
        if move == "down": cy = ih / 2 - my * 0.8 * (1 - 2 * e)
        box = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
        return im.transform((W, H), Image.EXTENT, box, Image.BICUBIC)


def render(bd, imgdir, out, part=None, stills=None):
    plan = json.load(open(os.path.join(bd, "plan.json"))); W, H = plan["W"], plan["H"]; V = plan["vertical"]
    bg = BG(imgdir, W, H); OV = {}; CAP = {}
    vg = np.zeros((H, W), np.float32); yy, xx = np.mgrid[0:H, 0:W]
    r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2); vg = np.clip((r - 0.70) / 0.75, 0, 1) * 0.40
    grad = np.zeros((H, W), np.float32); grad[int(H * 0.72):] = np.linspace(0, 0.50, H - int(H * 0.72))[:, None]
    if V: grad[:int(H * 0.25)] = np.linspace(0.45, 0, int(H * 0.25))[:, None]
    shade = (1 - np.clip(vg + grad, 0, 0.8))[..., None]
    N = int(plan["total"] * FPS); a, b = 0, N
    if part: i, n = part; a, b = N * i // n, N * (i + 1) // n
    frames = [int(t * FPS) for t in stills] if stills else range(a, b)
    enc = None if stills else subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    sc = plan["scenes"]
    def scene_img(s, t):
        u = (t - s["start"]) / max(0.1, s["end"] + XF - s["start"])
        f = np.asarray(bg.frame(s["bg"], s["move"], u), np.float32)
        if s.get("ov"):
            until = s.get("ov_until", s["end"]); al = min(1, (t - s["start"]) / 0.6, max(0, (until - t) / 0.5) if "ov_until" in s else 1)
            if al > 0:
                f = f * (1 - s["dim"] * al)
                if s["ov"] not in OV:
                    o = np.asarray(Image.open(os.path.join(bd, s["ov"])), np.float32); OV.clear(); OV[s["ov"]] = (o[..., :3], o[..., 3:] / 255)
                rgb, aa = OV[s["ov"]]; f = f * (1 - aa * al) + rgb * aa * al
        return f
    for n_ in frames:
        t = n_ / FPS
        idx = max(i for i, s in enumerate(sc) if s["start"] <= t + 1e-6)
        f = scene_img(sc[idx], t)
        if idx > 0 and t < sc[idx]["start"] + XF:  # crossfade from previous scene
            w = ease((t - sc[idx]["start"]) / XF); f = scene_img(sc[idx - 1], t) * (1 - w) + f * w
        f = f * shade
        if t < 0.5: f *= t / 0.5
        if t > plan["total"] - 1.0: f *= max(0, (plan["total"] - t) / 1.0)
        for c in plan["caps"]:
            if c["s"] <= t < c["e"]:
                if c["p"] not in CAP:
                    o = np.asarray(Image.open(os.path.join(bd, c["p"])), np.float32); CAP.clear(); CAP[c["p"]] = (o[..., :3], o[..., 3:] / 255)
                rgb, aa = CAP[c["p"]]; h = rgb.shape[0]; y = int(H * (0.885 if not V else 0.70) - h / 2)
                f[y:y + h] = f[y:y + h] * (1 - aa) + rgb * aa; break
        if stills: Image.fromarray(np.clip(f, 0, 255).astype(np.uint8)).save(f"{out}_{t:06.1f}.jpg", quality=88); continue
        enc.stdin.write(np.clip(f, 0, 255).astype(np.uint8).tobytes())
    if stills: return
    enc.stdin.close(); assert enc.wait() == 0
    print("rendered", out, a, b)


def thumb(imgdir, key, text, badge, out, vertical=False, ar=None):
    """YouTube thumbnail: one strong image, 2-4 words of large type, a thin gold frame."""
    W, H = (1080, 1920) if vertical else (1280, 720)
    im = BG(imgdir, W, H).frame(key, "in", 0.35).convert("RGBA")
    a = np.asarray(im, np.float32); yy = np.linspace(0, 1, H)[:, None, None]
    a[..., :3] *= (1 - 0.62 * np.clip((yy - 0.35) / 0.65, 0, 1)) * 1.06; im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im); m = 22; d.rectangle([m, m, W - m, H - m], outline=(*GOLD, 220), width=4)
    f = F("Poppins-Bold.ttf", 118 if not vertical else 150); lines = wrap(text, f, W * 0.88)
    y0 = H * (0.80 if not vertical else 0.70) - f.size * 1.05 * (len(lines) - 1)
    for i, l in enumerate(lines): shadow_text(im, (W / 2, y0 + i * f.size * 1.05), l, f, GOLD_L if i == len(lines) - 1 else CREAM, blur=14, stroke=3)
    fb = F("Poppins-Bold.ttf", 34); bw = d.textlength(badge, font=fb) + 44
    d.rounded_rectangle([46, 46, 46 + bw, 104], 14, fill=(*GOLD, 255)); d.text((46 + bw / 2, 76), badge, font=fb, fill=INK, anchor="mm")
    if ar: shadow_text(im, (W / 2, H * 0.30), ar, F(AMIRI_Q, 96), GOLD_L, blur=12, direction="rtl", language="ar")
    im.convert("RGB").save(out, quality=92); print("thumb", out)


def finish(bd, parts, out):
    with open("parts.txt", "w") as fh:
        for p in parts: fh.write(f"file '{os.path.abspath(p)}'\n")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "parts.txt", "-i", os.path.join(bd, "voice.wav"),
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
    print("wrote", out)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "prep": prep(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
    elif cmd == "render":
        part = tuple(map(int, sys.argv[5].split("/"))) if len(sys.argv) > 5 else None
        render(sys.argv[2], sys.argv[3], sys.argv[4], part)
    elif cmd == "stills": render(sys.argv[2], sys.argv[3], sys.argv[4], stills=list(map(float, sys.argv[5:])))
    elif cmd == "thumb": thumb(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6], len(sys.argv) > 7 and sys.argv[7] == "v")
    elif cmd == "finish": finish(sys.argv[2], sys.argv[4:], sys.argv[3])
