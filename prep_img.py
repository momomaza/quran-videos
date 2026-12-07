"""img/<key>.png (any size) -> art/<key>.png at 2112x1188: trims black side bars, crops to 16:9."""
import sys, glob, os
from PIL import Image, ImageStat
for f in glob.glob("img/*.png"):
    k = os.path.basename(f)[:-4]; im = Image.open(f).convert("RGB"); w, h = im.size
    g = im.convert("L"); l, r = 0, w
    while l < w // 10 and ImageStat.Stat(g.crop((l, 0, l + 1, h))).mean[0] < 6: l += 1
    while r > w - w // 10 and ImageStat.Stat(g.crop((r - 1, 0, r, h))).mean[0] < 6: r -= 1
    im = im.crop((l + 2 if l else 0, 0, r - 2 if r < w else w, h)); w, h = im.size
    tw = int(h * 16 / 9)
    if tw <= w: im = im.crop(((w - tw) // 2, 0, (w - tw) // 2 + tw, h))
    else: th = int(w * 9 / 16); im = im.crop((0, (h - th) // 2, w, (h - th) // 2 + th))
    im.resize((2112, 1188), Image.LANCZOS).save(f"art/{k}.png"); print(k, l, r)
