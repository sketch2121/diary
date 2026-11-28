# sol-diary.html → sol-diary-pwa/index.html (PWA 헤더·SW 등록 삽입) + 아이콘 생성 (icon.svg → Edge 렌더 → PNG)
# 실행 예: "C:\Users\solim\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe" build_pwa.py
import os, subprocess, tempfile, pathlib
here = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(here, "..", "sol-diary.html")
html = open(src, encoding="utf-8").read()
head = '''<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, viewport-fit=cover">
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
print("built index.html")

# 아이콘: icon.svg(파스텔 스마일 얼굴) → Edge headless로 1024px 렌더 → PIL로 512/192 축소
# 디자인을 바꾸려면 icon.svg만 수정하고 다시 빌드. Edge가 없으면 기존 PNG를 그대로 둠.
def make_icons():
    svg_path = os.path.join(here, "icon.svg")
    if not os.path.exists(svg_path):
        print("icon.svg 없음 → 아이콘 생성 건너뜀"); return
    edge = next((p for p in [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Edge\Application\msedge.exe"),
    ] if os.path.exists(p)), None)
    if not edge:
        print("Edge 없음 → 아이콘 생성 건너뜀 (기존 PNG 유지)"); return
    svg = open(svg_path, encoding="utf-8").read()
    tmp = tempfile.mkdtemp(prefix="soldiary-icon-")
    page = os.path.join(tmp, "icon.html")
    open(page, "w", encoding="utf-8").write(
        '<!doctype html><meta charset="utf-8"><style>html,body{margin:0;background:#fff}svg{display:block;width:1024px;height:1024px}</style>' + svg)
    png = os.path.join(tmp, "icon-1024.png")
    subprocess.run([edge, "--headless", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
                    "--force-device-scale-factor=1", "--user-data-dir=" + os.path.join(tmp, "profile"),
                    "--window-size=1024,1024", "--screenshot=" + png, pathlib.Path(page).as_uri()],
                   check=True, timeout=90, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    from PIL import Image
    im = Image.open(png).convert("RGB")
    for size in (512, 192):
        im.resize((size, size), Image.LANCZOS).save(os.path.join(here, f"icon-{size}.png"), optimize=True)
    print("icons rendered from icon.svg → icon-512.png, icon-192.png")

make_icons()
