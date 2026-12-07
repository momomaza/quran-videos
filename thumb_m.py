import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FD = "fonts/"
im = Image.open("art/bush.png").convert("RGB").resize((1280, 720), Image.LANCZOS)
ov = Image.new("L", im.size, 0); d = ImageDraw.Draw(ov)
for y in range(720): d.line([(0, y), (1280, y)], fill=int(200 * max(0, (y - 380) / 340)))
im.paste((5, 10, 20), (0, 0), ov)
d = ImageDraw.Draw(im)
t = "TAKE OFF YOUR SANDALS"; f = ImageFont.truetype(FD + "Poppins-Bold.ttf", 86)
sh = Image.new("L", im.size, 0); ImageDraw.Draw(sh).text((640, 585), t, font=f, anchor="mm", fill=255)
im.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(8)))
d.text((640, 585), t, font=f, anchor="mm", fill=(250, 240, 215))
f2 = ImageFont.truetype(FD + "Poppins-Medium.ttf", 38)
d.text((640, 665), "Moses at the fire · Surah Ta-Ha 20:9–16", font=f2, anchor="mm", fill=(230, 190, 100))
fa = ImageFont.truetype(FD + "AmiriQuran.ttf", 92, layout_engine=ImageFont.Layout.RAQM)
d.text((640, 95), "فَٱخْلَعْ نَعْلَيْكَ", font=fa, anchor="mm", fill=(240, 205, 120), direction="rtl", language="ar")
im.save("thumbnail.jpg", quality=92); print("thumb ok")
