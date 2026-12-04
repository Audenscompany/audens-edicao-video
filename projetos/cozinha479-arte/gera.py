"""Gera as artes do Leve 3 Pague 2 em feed (1080x1080) e stories (1080x1920) a partir do mesmo modelo.
Uso: python gera.py   (depois o Chrome headless tira o PNG de cada uma)"""
import subprocess, os
FMT = {
  "feed":    dict(w=1080, h=1080, fotos_h=740, base_top=762, tit=178, tit_lh=.96, chip=36, serif=36, nome=33, sub=14, rot=52, n=18,
                  tit_html='LEVE 3 <em>PAGUE 2</em>', dois=False),
  "stories": dict(w=1080, h=1920, fotos_h=920, base_top=950, tit=300, tit_lh=.9, chip=48, serif=46, nome=42, sub=17, rot=58, n=20,
                  tit_html='LEVE 3<br><em>PAGUE 2</em>', dois=True),
}
MODELO = open("modelo.html", encoding="utf-8").read()
chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
for nome, f in FMT.items():
    html = MODELO
    for k, v in f.items():
        html = html.replace("{{%s}}" % k, str(v))
    html = html.replace("{{fmt}}", nome)
    open(f"{nome}.html", "w", encoding="utf-8").write(html)
    out = os.path.abspath(f"render_{nome}_v1.png")
    url = "file:///" + os.path.abspath(f"{nome}.html").replace("\\", "/")
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    f"--window-size={f['w']},{f['h']}", "--virtual-time-budget=3000", f"--screenshot={out}", url],
                   stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL)
    print(nome, os.path.exists(out))
