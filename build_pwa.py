# sol-diary.html → sol-diary-pwa/index.html (PWA 헤더·SW 등록 삽입) + 아이콘 생성
import re, os
from PIL import Image, ImageDraw, ImageFont
here = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(here, "..", "sol-diary.html")
html = open(src, encoding="utf-8").read()
head = '''<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#F2F1EC" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#141419" media="(prefers-color-scheme: dark)">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="Sol's Diary">
<link rel="manifest" href="manifest.json">
<link rel="apple-touch-icon" href="icon-192.png">
<link rel="icon" href="icon-192.png">
'''
sw = '''
<script>
if("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js").catch(()=>{});
</script>
'''
out = "<!doctype html>\n<html lang=\"ko\">\n<head>\n" + head + html.replace("</style>", "</style>\n</head>\n<body>", 1) + sw + "\n</body>\n</html>\n"
open(os.path.join(here, "index.html"), "w", encoding="utf-8").write(out)

# 아이콘: 리넨 바탕 + 잉크색 원 + 손글씨 S
def icon(size):
    im = Image.new("RGB", (size, size), "#F2F1EC")
    d = ImageDraw.Draw(im)
    m = int(size*0.12)
    d.rounded_rectangle([m, m, size-m, size-m], radius=int(size*0.2), fill="#3E4A86")
    font = None
    for f in ["C:/Windows/Fonts/Gabriola.ttf", "C:/Windows/Fonts/segoesc.ttf", "C:/Windows/Fonts/arial.ttf"]:
        if os.path.exists(f):
            font = ImageFont.truetype(f, int(size*0.72)); break
    txt = "S"
    bb = d.textbbox((0,0), txt, font=font)
    w, h = bb[2]-bb[0], bb[3]-bb[1]
    d.text(((size-w)/2-bb[0], (size-h)/2-bb[1]-size*0.03), txt, font=font, fill="#F2F1EC")
    im.save(os.path.join(here, f"icon-{size}.png"))
icon(192); icon(512)
print("built index.html + icons")
