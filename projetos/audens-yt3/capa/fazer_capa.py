"""Capa do YouTube da aula 3.0, no molde da capa da 2ª aula: Lucas à direita, quadro dourado à esquerda,
seta branca e faixa preta com a frase. Uso: python fazer_capa.py <frame_lucas> <zoom> <dx> <dy> <saida>
zoom amplia o print; dx e dy empurram ele em pixels (dx positivo leva o Lucas para a direita)."""
import sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, S = 1920, 1080, 2
HERE = os.path.dirname(os.path.abspath(__file__))
ANTON = os.path.join(HERE, "..", "..", "fontes", "Anton", "Anton-Regular.ttf")
OURO, AMARELO = (247, 181, 12), (255, 210, 31)
L1, L2 = "CALCULAR O PREÇO DO LANCHE ASSIM", "É O CAMINHO MAIS SIMPLES E DIRETO"
QUADRO = (92, 100, 860, 676)      # x0 y0 x1 y1
BANDA = (792, 1016)               # y0 y1
QUADRO_PRINT = "f_552.png"

def recorte(im, zoom, fx, fy, w, h):
    cw = im.width / zoom
    ch = cw * h / w
    x = (im.width - cw) * fx
    y = (im.height - ch) * fy
    return im.crop((int(x), int(y), int(x + cw), int(y + ch))).resize((w, h), Image.LANCZOS)

def fundo(frame, zoom, dx, dy):
    src = Image.open(frame).convert("RGB")
    src = src.resize((int(W * zoom), int(H * zoom)), Image.LANCZOS)
    x, y = int((W - src.width) / 2 + dx), int(dy)
    im = Image.new("RGB", (W, H), (12, 12, 14))
    if x > 0:  # a sobra da esquerda fica com o print espelhado e bem desfocado (texto invertido não pode aparecer)
        im.paste(src.transpose(Image.FLIP_LEFT_RIGHT).filter(ImageFilter.GaussianBlur(45)), (x - src.width, y))
    im.paste(src, (x, y))
    a = np.asarray(im).astype(np.float32)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    # escurece a cozinha em volta dele, como na capa original; o Lucas fica com a cor do print
    d = np.sqrt(((xx - 1400) / 600) ** 2 + ((yy - 400) / 620) ** 2)
    u = np.clip((d - 0.62) / 0.9, 0, 1)
    luz = 1.0 - 0.8 * u * u * (3 - 2 * u)
    return Image.fromarray((a * luz[..., None]).clip(0, 255).astype(np.uint8))

def bezier(p, n=160):
    t = np.linspace(0, 1, n)[:, None]
    p = np.array(p, float)
    return ((1 - t) ** 3 * p[0] + 3 * (1 - t) ** 2 * t * p[1] + 3 * (1 - t) * t ** 2 * p[2] + t ** 3 * p[3])

def seta(tela):
    pts = np.vstack([bezier([(500, 898), (320, 935), (130, 870), (196, 730)]),
                     bezier([(196, 730), (216, 660), (250, 610), (300, 578)])[1:]])
    d = np.gradient(pts, axis=0)
    nrm = np.stack([-d[:, 1], d[:, 0]], 1) / np.linalg.norm(d, axis=1, keepdims=True)
    u = np.linspace(0, 1, len(pts))[:, None]
    larg = 5 + 19 * np.minimum(u * 2.2, 1)     # traço de pincel: fino na ponta de trás
    a, b = pts + nrm * larg, pts - nrm * larg
    corpo = [tuple(x * S) for x in np.vstack([a, b[::-1]])]
    fim, dirc = pts[-1], d[-1] / np.linalg.norm(d[-1])
    n = np.array([-dirc[1], dirc[0]])
    ponta = [fim + dirc * 92, fim + n * 72 - dirc * 6, fim - n * 72 - dirc * 6]
    ponta = [tuple(x * S) for x in ponta]
    m = Image.new("L", (W * S, H * S), 0)
    dr = ImageDraw.Draw(m)
    dr.polygon(corpo, fill=255)
    dr.polygon(ponta, fill=255)
    contorno = m.filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(1.5))
    tela.paste((0, 0, 0), (0, 0), contorno)
    tela.paste((255, 255, 255), (0, 0), m)

def main(frame, zoom, fx, fy, saida):
    base = fundo(frame, float(zoom), float(fx), float(fy)).resize((W * S, H * S), Image.LANCZOS)
    x0, y0, x1, y1 = [v * S for v in QUADRO]
    # brilho dourado + quadro
    g = Image.new("L", base.size, 0)
    ImageDraw.Draw(g).rectangle((x0 - 8, y0 - 8, x1 + 8, y1 + 8), fill=255)
    g = g.filter(ImageFilter.GaussianBlur(26))
    base.paste(OURO, (0, 0), g.point(lambda v: int(v * 0.85)))
    ImageDraw.Draw(base).rectangle((x0 - 10, y0 - 10, x1 + 10, y1 + 10), fill=OURO)
    q = recorte(Image.open(os.path.join(HERE, QUADRO_PRINT)).convert("RGB"), 1.36, 0.3, 0.75, x1 - x0, y1 - y0)
    base.paste(q, (x0, y0))
    # faixa
    d = ImageDraw.Draw(base)
    b0, b1 = BANDA[0] * S, BANDA[1] * S
    d.rectangle((0, b0, W * S, b1), fill=(0, 0, 0))
    d.rectangle((0, b0 - 4 * S, W * S, b0 + 4 * S), fill=OURO)
    d.rectangle((0, b1 - 4 * S, W * S, b1 + 4 * S), fill=OURO)
    # texto: as duas linhas na mesma largura visual, à direita da seta
    tam, cx = 88 * S, 1160 * S
    f = ImageFont.truetype(ANTON, tam)
    for txt, cor, y in ((L1, (255, 255, 255), 893), (L2, AMARELO, 992)):
        d.text((cx, y * S), txt, font=f, fill=cor, anchor="ms")
    seta(base)
    base.resize((W, H), Image.LANCZOS).convert("RGB").save(saida, quality=92, subsampling=0)
    print(saida, os.path.getsize(saida) // 1024, "KB")

main(*sys.argv[1:6])
