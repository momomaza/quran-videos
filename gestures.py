"""3D figurine gestures (G001-G060), cut from the user's 60-pose reference sheet.
Each narration line gets one gesture, chosen in this order:
  1. an explicit ID as the 4th item of the line in script.py, e.g. ("q1", "Think about this...", 0.5, "G007")
  2. a trigger phrase in the line's meaning (TRIGGERS below)
  3. a calm default for the slide type, rotated so the same pose is not repeated back to back.
No figure is shown on "arabic" slides (the verse itself stays clean)."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
GDIR = os.path.join(HERE, "gestures")
LIB = {g["id"]: g["label"] for g in json.load(open(os.path.join(GDIR, "gestures.json")))}

TRIGGERS = [  # (regex on lower-cased narration, gesture id) - first match wins
    (r"^(part \w+\.|let'?s begin|let us begin|first,)", "G031"),
    (r"\b(welcome|assalamu)", "G001"),
    (r"\bdon'?t worry|do not (fear|grieve|despair)|fear not|no need to fear", "G035"),
    (r"\bthank|grateful|gratitude", "G017"),
    (r"\b(sorry|forgive|forgiveness|repent|regret)", "G019"),
    (r"\b(pray|prayer|supplicat|du'?a|beg|plead|please)\b", "G018"),
    (r"\b(remember|recall|never forget|keep in mind)", "G040"),
    (r"\b(important|crucial|essential|above all|most of all)", "G003"),
    (r"\b(key (point|lesson)|lessons?\b)", "G054"),
    (r"\b(in short|simply put|in a word)", "G049"),
    (r"\b(in other words|that is to say|meaning)\b", "G047"),
    (r"\b(to summari[sz]e|in summary|to sum up)", "G044"),
    (r"\b(finally|in conclusion|so when you|so the next time)", "G045"),
    (r"^(however|but|yet)\b|on the other hand|\bin contrast", "G048"),
    (r"\b(think about|imagine|consider|ponder|reflect|picture this)", "G007"),
    (r"\bwhat do you think|ask yourself|have you ever", "G046"),
    (r"\bwhy\b", "G039"),
    (r"\b(perhaps|maybe|might have)\b", "G009"),
    (r"\b(look closely|look closer|notice|pay attention)", "G056"),
    (r"\b(as you can see|you can see|see how)", "G013"),
    (r"\b(look at|look here|watch)\b", "G022"),
    (r"\b(scholars?|commentators?|some say|in the view of|opinion)", "G026"),
    (r"\b(honest|truth|sincer|well-wisher)", "G027"),
    (r"\b(plan|plot|scheme|conspir)", "G032"),
    (r"\b(patien|calm|breathe|steadfast)", "G033"),
    (r"\b(mercy|merciful|love|compassion|tender|care)\b", "G036"),
    (r"\b(oh no|disaster|tragedy|grief|griev|weep|wept|tears|sorrow)", "G058"),
    (r"\b(jealous|envy|envious|anger|angry|resent|frustrat)", "G059"),
    (r"\b(lie|lied|lying|deceiv|deceit|sin\b|sins\b|evil|wrong|betray)", "G057"),
    (r"\b(victory|triumph|rescued|saved|success)", "G060"),
    (r"\b(great|wonderful|amazing|beautiful|glorious)\b", "G020"),
    (r"\b(listen|hear)\b", "G051"),
    (r"\b(idea|realise|realize|insight)\b", "G028"),
    (r"\b(next time|until tomorrow|see you|goodbye)", "G029"),
]
DEFAULT = {  # calm, explanatory poses by slide type
    "title": ["G001"], "section": ["G031", "G002"], "quote": ["G013", "G022", "G012"],
    "statement": ["G003", "G006", "G040"], "art": ["G002", "G047", "G027", "G006", "G038"],
    "end": ["G029"], "count": ["G013"],
}
NONE_TYPES = {"arabic"}


def plan(lines, slides):
    """lines: list of (slide, text, pause[, gid]) -> list of gesture id or None per line."""
    out, prev, rot = [], None, {}
    for ln in lines:
        slide, text = ln[0], ln[1]
        typ = slides[slide]["type"]
        if typ in NONE_TYPES and not (len(ln) > 3 and ln[3]):
            out.append(None); continue
        g = ln[3] if len(ln) > 3 and ln[3] else None
        if not g:
            t = text.lower().strip()
            for pat, gid in TRIGGERS:
                if re.search(pat, t): g = gid; break
        if not g:
            opts = DEFAULT.get(typ, DEFAULT["art"]); i = rot.get(typ, 0)
            g = opts[i % len(opts)]
            if g == prev and len(opts) > 1: i += 1; g = opts[i % len(opts)]
            rot[typ] = i + 1
        out.append(g); prev = g
    return out


_CACHE = {}
def figure(gid, height):
    """Gesture as RGBA scaled to height (width capped at 1.15x height), with a soft drop shadow underneath."""
    from PIL import Image, ImageDraw, ImageFilter
    key = (gid, height)
    if key in _CACHE: return _CACHE[key]
    im = Image.open(os.path.join(GDIR, gid + ".png")).convert("RGBA")
    s = min(height / im.height, height * 1.15 / im.width)
    im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)
    pad = 30; W, H = im.width + 2 * pad, im.height + pad + 24
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sh = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sh).ellipse([pad + im.width * 0.12, H - 44, pad + im.width * 0.88, H - 12], fill=150)
    out.paste((0, 0, 0, 255), (0, 0), sh.filter(ImageFilter.GaussianBlur(9)))
    out.alpha_composite(im, (pad, pad))
    _CACHE[key] = out
    return out


def layer(base, T, gids, t, height, anchor):
    """Draw the gesture for time t onto base (RGB). anchor=(x_center, y_bottom). Crossfades 0.25 s, gentle bob."""
    import math
    from PIL import Image
    idx = None
    for i, l in enumerate(T):
        if l["start"] - 0.25 <= t: idx = i
    if idx is None: idx = 0
    g = gids[idx]
    since = t - (T[idx]["start"] - 0.25)
    pg = gids[idx - 1] if idx > 0 else None
    if pg == g: since = 99  # same pose continues: no transition
    def put(im, gid, a, pop):
        if not gid or a <= 0: return im
        f = figure(gid, int(height * pop))
        bob = 5 * math.sin(2 * math.pi * t / 3.2)
        x = int(anchor[0] - f.width / 2); y = int(anchor[1] - f.height + bob)
        if a < 1:
            f = f.copy(); f.putalpha(f.getchannel("A").point(lambda v: int(v * a)))
        x = min(max(0, x), im.width - f.width)
        im.paste(f, (x, y), f); return im
    if since < 0.25:
        u = since / 0.25; u = u * u * (3 - 2 * u)
        base = put(base, pg, 1 - u, 1.0)
        return put(base, g, u, 0.94 + 0.06 * u)
    return put(base, g, 1.0, 1.0)
