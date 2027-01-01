"""Cenas 3D do anúncio "Atibaia tem a Pedra Grande" (Santo Burger). Cada cena lê tempos.json (gerado pelo ../tempos.py a partir da voz).
Mundo dos outros: preto e branco. A cor só entra com o Santo Burger.
Uso: blender -b -noaudio -P cenas.py -- <cena> <pasta_saida> [--teste q1,q2,...] [--escala 40] [--ini n --fim n]"""
import json
import math
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import bpy
from mathutils import Vector, noise
from pecas import *

args = sys.argv[sys.argv.index("--") + 1:]
CENA, SAIDA = args[0], args[1]
op = {args[i]: args[i + 1] for i in range(2, len(args) - 1) if args[i].startswith("--")}
T = json.load(open(os.path.join(AQUI, "..", "tempos.json"), encoding="utf-8")).get(CENA, dict(quadros=1, marcas={}))
N = T["quadros"]
FPS = 30
m = lambda k: 1 + T["marcas"][k] * FPS        # marca (segundos dentro da cena) -> quadro
FONTE = os.path.join(AQUI, "..", "assets", "fonts", "Inter-ExtraBold.ttf")


# ---------- animação ----------
def curva(o):
    a = o.animation_data.action
    try:
        return a.layers[0].strips[0].channelbag(a.slots[0]).fcurves
    except (AttributeError, IndexError):
        return a.fcurves


def anima(o, prop, ks, idx=-1):
    """ks: [(quadro, valor, interpolação até o próximo, easing)]"""
    for k in ks:
        setattr(o, prop, k[1]) if idx < 0 else getattr(o, prop).__setitem__(idx, k[1])
        o.keyframe_insert(prop, index=idx, frame=k[0])
    for fc in curva(o):
        if fc.data_path == prop and (idx < 0 or fc.array_index == idx):
            for p in fc.keyframe_points:
                for k in ks:
                    if abs(p.co.x - k[0]) < 1e-3 and len(k) > 2:
                        p.interpolation = k[2]
                        p.easing = k[3] if len(k) > 3 else "EASE_OUT"
                        if k[2] == "BACK":
                            p.back = k[4] if len(k) > 4 else 1.4


def cai(o, q, de, ate, dur=9, quica=0.0):
    """Cai acelerando e assenta com um quique curto."""
    ks = [(q - dur, de, "QUAD", "EASE_IN"), (q, ate, "SINE", "EASE_OUT")]
    if quica:
        ks += [(q + 4, ate + quica, "SINE", "EASE_IN"), (q + 8, ate)]
    anima(o, "location", ks, 2)


def esconde(o, ate=None, desde=None):
    alvo = [o] + list(o.children_recursive)
    for x in alvo:
        if ate:
            x.hide_render = True
            x.keyframe_insert("hide_render", frame=1)
            x.hide_render = False
            x.keyframe_insert("hide_render", frame=round(ate))
        if desde:
            x.hide_render = False
            x.keyframe_insert("hide_render", frame=1)
            x.hide_render = True
            x.keyframe_insert("hide_render", frame=round(desde))


def texto(txt, material, tam=1.0, prof=0.14, bisel=0.018, espaco=0.94):
    c = bpy.data.curves.new("t", "FONT")
    c.body, c.size, c.extrude, c.bevel_depth, c.bevel_resolution = txt, tam, prof, bisel, 4
    c.align_x, c.align_y, c.space_character = "CENTER", "BOTTOM_BASELINE", espaco
    c.font = bpy.data.fonts.load(FONTE, check_existing=True)
    c.materials.append(material)
    o = bpy.data.objects.new("t", c)
    bpy.context.collection.objects.link(o)
    o.rotation_euler.x = math.pi / 2
    return o


VISTA = None
ESCURO = dict(mundo=(0.008, 0.008, 0.009), chao=(0.012, 0.012, 0.013))


def palco_escuro(rug=0.32):
    mundo(ESCURO["mundo"])
    chao(ESCURO["chao"], rug)


def palco_claro():
    global VISTA
    VISTA = "Standard"
    FUNDO = (0.86, 0.875, 0.88)
    mundo(FUNDO, 1.0)
    c = chao((0.8, 0.8, 0.8), 1.0)
    # o chão some no fundo: só a sombra aparece (luz -> cor -> rampa que satura na cor do fundo)
    nt = c.data.materials[0].node_tree
    dif, s2r, rampa, em = (nt.nodes.new(x) for x in ("ShaderNodeBsdfDiffuse", "ShaderNodeShaderToRGB", "ShaderNodeValToRGB", "ShaderNodeEmission"))
    dif.inputs["Color"].default_value = (0.58, 0.58, 0.58, 1)
    e0, e1 = rampa.color_ramp.elements
    e0.position, e0.color, e1.position, e1.color = 0.12, (0.20, 0.205, 0.21, 1), 0.92, (*FUNDO, 1)
    for a, b in ((dif.outputs[0], s2r.inputs[0]), (s2r.outputs[0], rampa.inputs[0]), (rampa.outputs[0], em.inputs[0]), (em.outputs[0], nt.nodes["Material Output"].inputs[0])):
        nt.links.new(a, b)
    sol = bpy.data.lights.new("sol", "SUN")
    sol.energy, sol.angle = 2.6, 0.55
    so = bpy.data.objects.new("sol", sol)
    bpy.context.collection.objects.link(so)
    so.rotation_euler = (0.42, -0.30, 0)


def luz_heroi(z=0.8, k=1.0):
    area("key", (-3.6, -4.4, 5.2), (0, 0, z), 3, 430 * k, (1, .95, .88))
    area("rimD", (3.6, 3.4, 3.4), (0, 0, z), 2, 620 * k, (1, .96, .9))
    area("rimE", (-3.8, 3.2, 2.2), (0, 0, z), 2, 300 * k, (1, .96, .9))
    area("fill", (4.2, -4.4, 1.6), (0, 0, z), 3, 130 * k)


def luz_clara(z=0.5, k=1.0):
    area("key", (-3.5, -3.5, 7), (0, 0, z), 3.5, 110 * k)
    area("rim", (4, 3, 4), (0, 0, z), 2.5, 120 * k)


# ---------- cenas ----------
def atibaia():
    """ATIBAIA em metal desde o quadro 1; em "Pedra Grande" a montanha sobe por trás."""
    palco_escuro(0.25)
    aco = mat("aco", (0.82, 0.83, 0.85), 0.2, metal=1.0)
    t = texto("ATIBAIA", aco, 1.0, 0.2, 0.022, 0.95)
    t.location = (0, -2.2, 0)
    bpy.context.view_layer.update()
    t.scale = (3.75 / t.dimensions.x,) * 3
    # Pedra Grande: lajeado de granito arredondado, com encosta longa
    bm = bmesh.new()
    nx, ny = 300, 110
    g = []
    for i in range(nx + 1):
        lin = []
        for j in range(ny + 1):
            x, y = (i / nx - .5) * 26, (j / ny - .5) * 11
            p = Vector((x * 0.55, y * 0.55, 3.3))
            # perfil de lajeado: topo arredondado, um lado cai em parede e o outro desce em rampa
            k = (x - 0.3) / (2.3 if x > 0.3 else 3.3)
            dom = 5.0 * math.exp(-abs(k) ** (3.2 if x > 0.3 else 2.2) - (y / 3.3) ** 2)
            dom += 2.3 * math.exp(-((x + 4.6) / 2.6) ** 2 - (y / 3.4) ** 2) + 1.9 * math.exp(-((x - 4.8) / 2.9) ** 2 - (y / 3.4) ** 2)
            fenda = -0.16 * max(0, 1 - abs(noise.noise(Vector((x * 0.9 + y * 0.35, y * 0.25, 8.1)))) * 9)      # sulcos que descem a rocha
            ru = 0.5 * noise.fractal(p * 0.8, 1.35, 2.1, 6) + 0.09 * noise.fractal(p * 5, 1.2, 2.1, 4)
            lin.append(bm.verts.new((x, y, max(0, dom + (ru + fenda) * min(1, dom) * 0.8) - 0.02)))
        g.append(lin)
    for i in range(nx):
        for j in range(ny):
            bm.faces.new((g[i][j], g[i + 1][j], g[i + 1][j + 1], g[i][j + 1]))
    pedra = objeto("pedra", bm, mat("granito", (0.045, 0.045, 0.05), 0.6, bump=0.55, escala=2.2, cor2=(0.13, 0.13, 0.135), detalhe=14))
    q = m("pedra")
    pedra.location = (0, 6.2, -6.4)
    anima(pedra, "location", [(q - 7, -6.4, "EXPO", "EASE_OUT"), (q + 20, 0.0)], 2)
    area("topo", (-9, 2.0, 8), (0, 6, 3.0), 2.0, 2600)
    area("contra", (7.5, 11, 8.5), (0, 6.2, 3.4), 3, 5200)
    area("letrasE", (-4, -8.5, 4.0), (0, -2.2, .4), 3.5, 1300)
    area("letrasD", (4.5, -7.5, 1.6), (0, -2.2, .5), 1.6, 800)
    faixa = area("faixa", (-6, -8.0, 2.6), (0, -2.2, .4), 0.6, 420, tam_y=4)      # brilho que corre nas letras
    anima(faixa, "location", [(1, -6.0, "LINEAR"), (q, 6.0)], 0)
    cam, alvo = camera((0, -19, 0.85), (0, -2.2, 0.75), 72)
    anima(cam, "location", [(1, -19.6, "SINE", "EASE_IN_OUT"), (q - 4, -18.9, "CUBIC", "EASE_IN_OUT"), (q + 26, -23.5, "SINE"), (N + 20, -24.2)], 1)
    anima(alvo, "location", [(q - 7, 0.75, "CUBIC", "EASE_IN_OUT"), (q + 20, 2.7)], 2)
    anima(cam, "location", [(1, 0.45, "SINE", "EASE_IN_OUT"), (q, 0.85), (q + 26, 1.1)], 2)
    anima(t, "rotation_euler", [(1, 0.20, "SINE", "EASE_IN_OUT"), (q + 10, 0.0)], 2)


def pequeno():
    """Um hambúrguer minúsculo no meio do nada."""
    palco_claro()
    p, _, _ = hamburguer(cinza=True)
    p.scale = (0.46,) * 3
    p.rotation_euler.z = 0.4
    q = m("cai")
    cai(p, q, 5.5, 0.0, 10, 0.32)
    esconde(p, ate=q - 9)      # antes de cair, a sombra dele aparecia sozinha no canto
    anima(p, "rotation_euler", [(q - 10, 0.5, "SINE"), (q, 0.0)], 0)
    e = m("pequeno")
    anima(p, "scale", [(e - 3, (0.46,) * 3, "BACK", "EASE_OUT", 2.0), (e + 7, (0.25,) * 3)])
    luz_clara(0.3)
    cam, alvo = camera((0, -11, 2.4), (0, 0, 0.55), 78)
    anima(cam, "location", [(1, -10.2, "SINE", "EASE_OUT"), (N, -11.4)], 1)


def monumento():
    """Na foto: estátua de mármore em cima de um pedestal."""
    palco_escuro(0.4)
    marm = mat("marmore", (0.80, 0.80, 0.80), 0.35, bump=0.12, escala=3, cor2=(0.55, 0.55, 0.56), contraste=(0.52, 0.60), detalhe=12)
    ms = {k: marm for k in ("topo", "base", "miolo", "carne", "queijo", "tomate", "cebola", "cebola2", "alface", "maionese", "batata")}
    e = vazio("estatua")
    p, _, _ = hamburguer(ms)
    p.parent, p.location.z, p.scale = e, 2.75, (1.0,) * 3
    torno("fuste", [(0, 0), (1.45, 0), (1.45, .22), (1.25, .24), (1.25, .42), (1.02, .55), (0.96, 2.2), (1.14, 2.36), (1.3, 2.42), (1.3, 2.72), (0, 2.75)], marm, e, 128)
    anima(e, "location", [(1, -3.6, "EXPO", "EASE_OUT"), (1 + 22, 0.0)], 2)
    anima(e, "rotation_euler", [(1, -1.0, "SINE", "EASE_OUT"), (N + 10, 0.55)], 2)
    area("spot", (-2.5, -4.5, 9.5), (0, 0, 3.2), 1.6, 1500)
    area("rimD", (4.5, 4, 5.5), (0, 0, 3.2), 2, 1700)
    area("rimE", (-4.5, 4, 4), (0, 0, 2.8), 2, 800)
    cam, alvo = camera((0, -18, 0.7), (0, 0, 3.15), 66)
    anima(cam, "location", [(1, -16.6, "SINE", "EASE_OUT"), (N, -18.4)], 1)


def caixa():
    """A caixa abre e lá dentro... um aperitivo."""
    palco_claro()
    pap = mat("papelao", (0.018, 0.018, 0.02), 0.5, bump=0.05, escala=40)
    den = mat("dentro", (0.55, 0.55, 0.55), 0.8)
    L, A, E = 1.35, 0.95, 0.045

    def placa(nome, dim, loc, mt, pai):
        bpy.ops.mesh.primitive_cube_add(size=1)
        o = bpy.context.object
        o.name, o.scale, o.location, o.parent = nome, dim, loc, pai
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        b = o.modifiers.new("b", "BEVEL")
        b.width, b.segments = 0.015, 2
        o.data.materials.append(mt)
        return o
    cx = vazio("caixa")
    placa("fundo", (2 * L, 2 * L, E), (0, 0, E / 2), den, cx)
    for nome, d, l in (("f", (2 * L, E, A), (0, -L, A / 2)), ("t", (2 * L, E, A), (0, L, A / 2)), ("e", (E, 2 * L, A), (-L, 0, A / 2)), ("d", (E, 2 * L, A), (L, 0, A / 2))):
        placa(nome, d, l, pap, cx)
    tampa = vazio("tampa", cx)
    tampa.location = (0, L, A + 0.02)
    placa("tp", (2 * L + .1, 2 * L + .1, E), (0, -L, 0), pap, tampa)
    placa("ab", (2 * L + .1, E, 0.32), (0, -2 * L - .05, -0.16), pap, tampa)
    p, _, _ = hamburguer(cinza=True)
    p.scale, p.location, p.rotation_euler.z = (0.36,) * 3, (0.0, -0.05, E), 0.5
    a, q = m("abre"), m("aperitivo")
    esconde(p, ate=a - 1)      # só existe quando a tampa começa a abrir
    anima(cx, "location", [(1, 4.5, "QUAD", "EASE_IN"), (8, 0.0, "SINE", "EASE_OUT"), (11, 0.13, "SINE", "EASE_IN"), (14, 0.0)], 2)
    anima(tampa, "rotation_euler", [(a, 0.0, "BACK", "EASE_OUT", 1.1), (a + 17, -1.95)], 0)
    anima(p, "location", [(q - 2, E, "SINE", "EASE_OUT"), (q + 3, E + 0.42, "SINE", "EASE_IN"), (q + 8, E, "SINE", "EASE_OUT"), (q + 11, E + 0.08, "SINE", "EASE_IN"), (q + 14, E)], 2)
    cx.rotation_euler.z = 0.22
    luz_clara(0.5, 1.1)
    cam, alvo = camera((0, -11, 3.2), (0, 0, 0.75), 66)
    anima(cam, "location", [(1, -16.0, "SINE", "EASE_IN_OUT"), (a, -16.0, "CUBIC", "EASE_IN_OUT"), (a + 24, -12.4)], 1)
    anima(cam, "location", [(1, 4.0, "SINE", "EASE_IN_OUT"), (a, 4.0, "CUBIC", "EASE_IN_OUT"), (a + 24, 12.6)], 2)


def balanca():
    """Santo Burger entra e a cor também: a carne cai na balança e o visor conta até 160 g."""
    palco_escuro(0.3)
    ms = materiais()
    b = vazio("balanca")
    corpo = mat("corpo", (0.03, 0.03, 0.033), 0.35, metal=0.3, coat=0.4)
    torno("pe", [(0, 0), (1.75, 0), (1.82, .08), (1.82, .42), (1.72, .52), (0, .52)], corpo, b, 160)
    inox = mat("inox", (0.72, 0.73, 0.75), 0.26, metal=1.0)
    prato = torno("prato", [(0, .60), (1.45, .60), (1.58, .64), (1.60, .70), (1.50, .70), (1.44, .66), (0, .66)], inox, b, 160)
    vis = vazio("visor", b)
    vis.location, vis.rotation_euler.x = (0, -1.80, 0.25), 0
    bpy.ops.mesh.primitive_cube_add(size=1)
    c = bpy.context.object
    c.scale, c.parent = (1.5, 0.12, 0.40), vis
    c.data.materials.append(mat("vidro", (0.004, 0.004, 0.005), 0.12, coat=1))
    led = mat("led", AMARELO, 0.5, emis=3.2)
    q = m("cai")
    fim = m("cento") + 12
    # visor: um texto por valor, trocado por visibilidade
    passos = 14
    ant = None
    for i in range(passos + 1):
        u = i / passos
        v = 0 if i == 0 else round(160 * (1 - (1 - u) ** 2.2))
        o = texto(f"{v} g", led, 0.34, 0.004, 0, 1.0)
        o.parent, o.location = vis, (0, -0.075, -0.125)
        ini = 1 if i == 0 else q + 1 + (fim - q) * (i - 1) / (passos - 1)
        prox = q + 1 + (fim - q) * i / (passos - 1) if i < passos else None
        if i:
            o.hide_render = True
            o.keyframe_insert("hide_render", frame=0)
        o.hide_render = False
        o.keyframe_insert("hide_render", frame=round(ini))
        if prox:
            o.hide_render = True
            o.keyframe_insert("hide_render", frame=round(prox))
    _, cam_, _ = hamburguer(ms)
    carne = cam_["carne"]
    for k, o in cam_.items():
        if k != "carne":
            for x in [o] + list(o.children_recursive):
                x.hide_render = True
    carne.parent = None
    carne.scale = (1.18,) * 3
    cai(carne, q, 6.0, 0.67, 11, 0.16)
    anima(carne, "rotation_euler", [(q - 11, -0.6, "SINE"), (q, 0.0)], 0)
    anima(prato, "location", [(q, 0.0, "SINE", "EASE_OUT"), (q + 3, -0.07, "SINE", "EASE_IN_OUT"), (q + 9, 0.0)], 2)
    luz_heroi(0.9, 1.15)
    cam, alvo = camera((0, -16, 4.2), (0, 0, 0.85), 72)
    anima(cam, "location", [(1, -17.6, "SINE", "EASE_OUT"), (N, -15.4)], 1)
    anima(cam, "location", [(1, 1.1, "SINE", "EASE_IN_OUT"), (N, -0.6)], 0)


def monta():
    """Cada ingrediente cai na palavra dele; o pão fecha em "manteiga"."""
    palco_escuro(0.3)
    p, c, z = hamburguer()
    for k in ("queijo", "tomate", "cebola", "alface", "topo"):
        q = m(k)
        cai(c[k], q, z[k] + 4.6, z[k], 10, 0.10 if k != "queijo" else 0.0)
        giro = dict(queijo=-.3, tomate=.5, cebola=-.5, alface=.35, topo=-.22)[k]
        anima(c[k], "rotation_euler", [(q - 10, giro, "SINE"), (q, 0.0)], 1)
        anima(p, "scale", [(q, (1, 1, 1), "SINE", "EASE_OUT"), (q + 3, (1.018, 1.018, 0.955), "SINE", "EASE_IN_OUT"), (q + 9, (1, 1, 1))])
    # a fatia chega reta e derrete: escorre depois de tocar a carne
    o = c["queijo"]
    zq = z["queijo"]
    anima(o, "location", [(m("queijo") - 10, zq + 4.6, "QUAD", "EASE_IN"), (m("queijo"), zq + 0.10, "CUBIC", "EASE_OUT"), (m("queijo") + 16, zq)], 2)      # fina demais, a carne furava a fatia
    anima(o, "scale", [(m("queijo") - 10, (1, 1, 0.12), "LINEAR"), (m("queijo"), (1, 1, 0.12), "CUBIC", "EASE_OUT"), (m("queijo") + 16, (1, 1, 1))])
    anima(p, "rotation_euler", [(1, 0.1, "SINE", "EASE_IN_OUT"), (N + 6, 1.25)], 2)
    luz_heroi(0.9, 1.1)
    cam, alvo = camera((0, -11.5, 2.0), (0, 0, 1.0), 76)
    anima(cam, "location", [(1, -12.4, "SINE", "EASE_IN_OUT"), (N, -10.3)], 1)
    anima(cam, "location", [(1, 2.7, "SINE", "EASE_IN_OUT"), (N, 1.45)], 2)


def dois():
    """E vêm dois, com batata: cor em cima do branco."""
    palco_claro()
    ms = materiais()
    a, _, _ = hamburguer(ms, nome="a")
    b, _, _ = hamburguer(ms, nome="b", semente=3)
    f = fritas(ms, cartucho=(0.05, 0.05, 0.055))
    a.rotation_euler.z, b.rotation_euler.z = 0.4, -0.7
    a.location, b.location, f.location = (0, -0.6, 0), (1.14, -0.6, 0), (0.0, 1.35, 0)
    d, q = m("dois"), m("batata")
    anima(a, "location", [(d - 6, 0.0, "BACK", "EASE_OUT", 1.2), (d + 7, -1.14)], 0)
    cai(b, d + 3, 6.0, 0.0, 10, 0.16)
    esconde(b, ate=d - 6)
    f.scale = (1.25,) * 3
    cai(f, q, 7.5, 0.0, 11, 0.14)
    esconde(f, ate=q - 10)
    luz_clara(0.8, 1.0)
    cam, alvo = camera((0, -20, 4.2), (0, 0, 1.25), 72)
    anima(cam, "location", [(1, -19.0, "SINE", "EASE_IN_OUT"), (q, -21.6), (N + 10, -21.0)], 1)


def preco():
    """R$ 94,70 cinza em pé; R$ 74,90 amarelo cai e derruba o outro."""
    global VISTA
    VISTA = "Standard"
    palco_escuro(0.22)
    cin = mat("cinza", (0.34, 0.34, 0.35), 0.35, metal=0.9)
    ama = mat("ama", (1.0, 0.50, 0.015), 0.25, metal=0.15, coat=0.6)
    v, n = texto("94,70", cin, 1.0, 0.16, 0.02, 0.93), texto("74,90", ama, 1.0, 0.18, 0.022, 0.93)
    bpy.context.view_layer.update()
    for o, l in ((v, 3.4), (n, 3.9)):
        o.scale = (l / o.dimensions.x,) * 3
        rs = texto("R$", cin if o is v else ama, 0.40, 0.10, 0.014, 0.95)
        rs.parent, rs.rotation_euler.x = o, 0
        rs.location = (-l / 2 / o.scale.x + 0.27, 0.80, 0)
    q = m("combo")
    # o antigo entra, balança e tomba para trás quando o novo cai na frente
    pv = vazio("pv")
    v.parent = pv
    cai(pv, 7, 4.6, 0.0, 7, 0.10)
    anima(pv, "rotation_euler", [(q, 0.0, "QUAD", "EASE_IN"), (q + 9, -math.pi / 2 + 0.02, "SINE", "EASE_OUT"), (q + 12, -math.pi / 2 + 0.10, "SINE", "EASE_IN"), (q + 15, -math.pi / 2 + 0.02)], 0)
    anima(pv, "location", [(q, 0.0, "QUAD", "EASE_OUT"), (q + 10, 0.9)], 1)
    anima(pv, "location", [(q + 9, 0.0, "SINE", "EASE_IN"), (q + 19, -0.8)], 2)      # deitado, o preço antigo some no chão
    pn = vazio("pn")
    n.parent = pn
    pn.location.y = -0.75
    cai(pn, q, 6.0, 0.0, 8, 0.12)
    esconde(pn, ate=q - 7)
    v.location.z, n.location.z = 0.20 * v.scale.x, 0.20 * n.scale.x      # acima do chão: a vírgula precisa aparecer inteira
    area("E", (-5, -6, 5), (0, -.4, .7), 2.2, 900)
    area("D", (5, -4, 3), (0, -.4, .7), 1.4, 420)
    area("contra", (0, 5, 5), (0, -.4, .7), 3, 260).data.specular_factor = 0.0
    fx = area("faixa", (-6, -9, 2.6), (0, -.7, .6), 0.6, 420, tam_y=4)
    anima(fx, "location", [(q + 4, -7.0, "SINE", "EASE_IN_OUT"), (N, 7.0)], 0)
    cam, alvo = camera((0, -13.4, 1.5), (0, -0.4, 1.0), 72)
    anima(cam, "location", [(1, -19.4, "SINE", "EASE_OUT"), (q, -18.9, "SINE", "EASE_OUT"), (N, -18.3)], 1)
    anima(cam, "location", [(1, 1.3, "SINE", "EASE_IN_OUT"), (N, 0.0)], 0)


def coracao():
    """Curtida: a do concorrente cai murcha; a da fome enche e fica amarela."""
    palco_claro()
    sg, rn = 180, 40
    borda = [(16 * math.sin(u) ** 3 / 17, (13 * math.cos(u) - 5 * math.cos(2 * u) - 2 * math.cos(3 * u) - math.cos(4 * u)) / 17) for u in (2 * math.pi * i / sg for i in range(sg))]
    bm = bmesh.new()
    for lado in (1, -1):
        cen, ant = bm.verts.new((0, 0.05, 0.42 * lado)), None
        for i in range(1, rn + 1):
            u = math.sin(i / rn * math.pi / 2)
            anel = [bm.verts.new((x * u, 0.05 + (y - 0.05) * u, 0.42 * lado * math.sqrt(max(0, 1 - u ** 2.6)))) for x, y in borda]
            for j in range(sg):
                k2 = (j + 1) % sg
                bm.faces.new((cen, anel[j], anel[k2]) if ant is None else (ant[j], anel[j], anel[k2], ant[k2]))
            ant = anel
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for _ in range(4):
        bmesh.ops.smooth_vert(bm, verts=bm.verts, factor=0.5, use_axis_x=True, use_axis_y=True, use_axis_z=True)
    mt = mat("cora", (0.16, 0.16, 0.165), 0.3, coat=0.6)
    o = objeto("cor", bm, mt)
    o.rotation_euler.x = math.pi / 2
    o.scale = (0.95,) * 3
    e = vazio("e")
    o.parent, o.location.z = e, 1.15
    k, f = m("curtir"), m("fome")
    anima(e, "location", [(1, 5.0, "QUAD", "EASE_IN"), (8, 0.0, "SINE", "EASE_OUT"), (12, 0.2, "SINE", "EASE_IN"), (16, 0.0)], 2)
    anima(e, "rotation_euler", [(1, 0.0, "LINEAR"), (k, 0.0, "QUAD", "EASE_IN"), (k + 10, math.pi / 2 - 0.02 - math.pi, "SINE", "EASE_OUT"), (f - 3, math.pi / 2 - 0.02 - math.pi, "BACK", "EASE_OUT", 1.6), (f + 8, 0.0)], 0)
    anima(e, "scale", [(k, (1, 1, 1), "SINE", "EASE_IN"), (k + 12, (0.9, 0.9, 0.9), "SINE"), (f - 3, (0.9, 0.9, 0.9), "BACK", "EASE_OUT", 2.2), (f + 8, (1.3, 1.3, 1.3), "SINE", "EASE_IN_OUT"), (f + 14, (1.2, 1.2, 1.2), "SINE", "EASE_IN_OUT"), (f + 20, (1.34, 1.34, 1.34), "SINE", "EASE_IN_OUT"), (f + 27, (1.25, 1.25, 1.25))])
    anima(e, "location", [(1, 0.0, "LINEAR"), (k, 0.0, "QUAD"), (k + 10, 0.9, "LINEAR"), (f - 3, 0.9, "SINE", "EASE_OUT"), (f + 8, 0.0)], 1)
    bc = mt.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
    for q, cor in ((1, (0.16, 0.16, 0.165, 1)), (f - 2, (0.16, 0.16, 0.165, 1)), (f + 5, (1.0, 0.47, 0.02, 1))):
        bc.default_value = cor
        bc.keyframe_insert("default_value", frame=q)
    luz_clara(1.0, 1.0)
    area("frente", (2.5, -6, 3), (0, 0, 1), 2, 160)
    cam, alvo = camera((0, -13, 2.6), (0, 0, 1.15), 72)
    anima(cam, "location", [(1, -13.4, "SINE", "EASE_OUT"), (N, -12.6)], 1)


def mini():
    """Recorte com fundo transparente do hambúrguer pequeno, para o fecho."""
    global VISTA
    VISTA = "Standard"
    mundo((0.5, 0.5, 0.5), 0.5)
    bpy.context.scene.render.film_transparent = True
    p, _, _ = hamburguer(cinza=True)
    p.rotation_euler.z = 0.4
    luz_heroi(0.8, 0.9)
    camera((0, -9.5, 1.9), (0, 0, .85), 62)


limpar()
globals()[CENA]()
_conf = configurar


def configurar(*a):
    _conf(*a)
    if VISTA:
        bpy.context.scene.view_settings.look = "None"
        bpy.context.scene.view_settings.view_transform = VISTA


esc = int(op.get("--escala", 100))
if "--teste" in op:
    configurar("", FPS, 1, N, 24, esc, True)
    for q in op["--teste"].split(","):
        bpy.context.scene.frame_set(int(q))
        bpy.context.scene.render.filepath = os.path.join(SAIDA, f"{CENA}_{int(q):03d}.png")
        bpy.ops.render.render(write_still=True)
else:
    configurar(os.path.join(SAIDA, CENA + "_####"), FPS, int(op.get("--ini", 1)), int(op.get("--fim", N)), int(op.get("--amostras", 32)), esc, True)
    bpy.ops.render.render(animation=True)
