import os, sys
sys.path.insert(0, os.getcwd()); sys.path.insert(1, os.path.dirname(os.path.abspath(__file__)))
from script import META
from slides import C, F, W, H, GOLD, GOLD_L, CREAM, ornament
c = C(); c.glow(W / 2, 480, 700, (170, 130, 60), 110)
c.arabic(W / 2, 400, META["thumb_ar"], META.get("thumb_ar_size", 250))
ornament(c, W / 2, 690, 700)
c.text(W / 2, 830, META["thumb_text"], F("Poppins-Bold.ttf", 92), CREAM)
c.rect(70, 70, 70 + 70 + 34 * len(META["badge"]), 170, (214, 175, 85), r=20)
c.text(70 + (70 + 34 * len(META["badge"])) / 2, 122, META["badge"], F("Poppins-Bold.ttf", 64), (12, 22, 36))
c.finish(0.35).resize((1280, 720)).save("thumbnail.jpg", quality=92)
