"""Converte as fotos HEIC escolhidas direto do Drive (em memória) para JPG 1080x1920 em comum/fotos. Nada do original fica no disco."""
import io, os, sys, urllib.request
import pillow_heif
from PIL import Image, ImageOps
pillow_heif.register_heif_opener()
F = {"2995": "1tW57mnFNtvKkZ_HPZ5C37g2gklTtpU2x", "2998": "1z0GczOVQYKyCZfI-jxpzIuyff-_D5E-g", "3003": "1sI2KL8E5q309L11TqDZeiTjL9EE4-eT-",
     "3013": "1tgK7-5Cc0TH0H0VjXGp7woUpBDlHRenJ", "3024": "1EQZUepwx1AbcfgCq3Ma_E4ISzNPm3R19", "3028": "1RgQMLtTkB6S68g9fj0Zv0McEeR0HWc-m",
     "3031": "1ZSP7K2hy2IpycoAAzI97-4NfbjrWkudr"}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fotos")
for n, i in F.items():
    raw = urllib.request.urlopen(f"https://drive.usercontent.google.com/download?export=download&confirm=t&id={i}", timeout=120).read()
    im = ImageOps.exif_transpose(Image.open(io.BytesIO(raw))).convert("RGB")
    w, h = im.size
    tw = int(h * 9 / 16)
    if tw <= w:
        im = im.crop(((w - tw) // 2, 0, (w - tw) // 2 + tw, h))
    im.resize((1080, 1920), Image.LANCZOS).save(os.path.join(out, f"IMG_{n}.jpg"), quality=93)
    print(n, w, h, flush=True)
