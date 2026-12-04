"""v2 (uma foto só). Gera as artes do Leve 3 Pague 2 em feed (1080x1080) e stories (1080x1920) a partir do mesmo modelo.
Uso: python gera.py   (depois o Chrome headless tira o PNG de cada uma)"""
import subprocess, os
FMT = {
  "feed":    dict(w=1080, h=1080, foto_h=760, base_top=735, sab=22, tit=178, tit_lh=.96, gap=14, chip=36, nome=34,
                  tit_html='LEVE 3 <em>PAGUE 2</em>'),
  "stories": dict(w=1080, h=1920, foto_h=1100, base_top=1020, sab=28, tit=270, tit_lh=.9, gap=20, chip=46, nome=44,
                  tit_html='LEVE 3<br><em>PAGUE 2</em>'),
}
MODELO = open("modelo_v2.html", encoding="utf-8").read()
chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
for nome, f in FMT.items():
    html = MODELO
    for k, v in f.items():
        html = html.replace("{{%s}}" % k, str(v))
    html = html.replace("{{fmt}}", nome)
    open(f"{nome}.html", "w", encoding="utf-8").write(html)
    out = os.path.abspath(f"render_{nome}_v2.png")
    url = "file:///" + os.path.abspath(f"{nome}.html").replace("\\", "/")
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    f"--window-size={f['w']},{f['h']}", "--virtual-time-budget=3000", f"--screenshot={out}", url],
                   stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL)
    print(nome, os.path.exists(out))
