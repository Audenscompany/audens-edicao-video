"""Recortes das fotos dos 3 xis para cada formato. Uso: python recortes.py"""
from PIL import Image
SRC = {"salada": "img/src_salada41.png", "frango": "img/src_frango.png", "calabresa": "../cozinha479/fotos/F07.jpg"}
CORTES = {
    # feed 1080x1080: painéis verticais 353x690 (gerados em 2x)
    "feed": ((706, 1380), {"salada": (240, 560, 840, 1732), "frango": (220, 300, 860, 1550), "calabresa": (100, 150, 1000, 1908)}),
    # stories 1080x1920: painéis verticais 353x960 (gerados em 2x)
    "stories": ((706, 1920), {"salada": (230, 220, 850, 1905), "frango": (230, 180, 850, 1866), "calabresa": (150, 0, 950, 2174)}),
}
for fmt, (tam, boxes) in CORTES.items():
    for k, box in boxes.items():
        Image.open(SRC[k]).convert("RGB").crop(box).resize(tam, Image.LANCZOS).save(f"img/{fmt}_{k}.jpg", quality=94)
print("ok")

# v2: uma foto só (calabresa F07, a foto de maior resolução e a mais cheia)
UNICA = {"feed": ((1080, 760), (0, 520, 1250, 1400)), "stories": ((1080, 1100), (0, 360, 1300, 1684))}
for fmt, (tam, box) in UNICA.items():
    Image.open(SRC["calabresa"]).convert("RGB").crop(box).resize(tam, Image.LANCZOS).save(f"img/{fmt}_unica.jpg", quality=94)
print("unica ok")
