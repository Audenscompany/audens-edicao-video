"""Cenas 3D do anúncio "Deixa o refri do lado" (Santo Burger): a má experiência do delivery em preto e branco; a cor só entra com o Santo Burger.
Uso: blender -b -noaudio -P cenas.py -- <cena> <pasta_saida> [--teste q1,q2,...] [--escala 40] [--ini n --fim n]"""
import json
import math
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import bpy
import bmesh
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
        if ate and round(ate) > 1:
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


# ---------- peças novas ----------
def caixote(nome, dim, loc, mt, pai=None, bisel=0.03, seg=3):
    bpy.ops.mesh.primitive_cube_add(size=1)
    o = bpy.context.object
    o.name, o.scale, o.location, o.parent = nome, dim, loc, pai
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    b = o.modifiers.new("b", "BEVEL")
    b.width, b.segments = bisel, seg
    o.data.materials.append(mt)
    o.data.shade_smooth()
    return o


def tubo(nome, pts, raio, mt, pai=None, fecha=False):
    c = bpy.data.curves.new(nome, "CURVE")
    c.dimensions, c.bevel_depth, c.bevel_resolution, c.use_fill_caps = "3D", raio, 6, True
    s = c.splines.new("NURBS")
    s.points.add(len(pts) - 1)
    for p, x in zip(s.points, pts):
        p.co = (*x, 1)
    s.use_endpoint_u, s.order_u, s.use_cyclic_u, s.resolution_u = not fecha, 4, fecha, 16
    c.materials.append(mt)
    o = bpy.data.objects.new(nome, c)
    bpy.context.collection.objects.link(o)
    o.parent = pai
    return o


def prisma(nome, pts, esp, mt, pai=None, bisel=0.06):
    """Contorno 2D (x, y) com espessura e borda arredondada."""
    c = bpy.data.curves.new(nome, "CURVE")
    c.dimensions, c.fill_mode, c.extrude, c.bevel_depth, c.bevel_resolution, c.offset = "2D", "BOTH", esp, bisel, 6, -bisel
    s = c.splines.new("POLY")
    s.points.add(len(pts) - 1)
    for p, (x, y) in zip(s.points, pts):
        p.co = (x, y, 0, 1)
    s.use_cyclic_u = True
    c.materials.append(mt)
    o = bpy.data.objects.new(nome, c)
    bpy.context.collection.objects.link(o)
    o.parent = pai
    return o


def relogio():
    e = vazio("relogio")
    aro, face, pret = mat("aro", (0.75, 0.76, 0.78), 0.18, metal=1), mat("face", (0.80, 0.80, 0.80), 0.45), mat("pret", (0.012, 0.012, 0.014), 0.3, coat=0.5)
    d = vazio("disco", e)
    d.rotation_euler.x = math.pi / 2
    torno("aro", [(0, -.3), (1.78, -.3), (1.98, -.2), (2.02, 0), (1.98, .2), (1.84, .26), (1.76, .2), (1.72, .02), (0, .02)], aro, d, 200)
    torno("face", [(0, .03), (1.72, .03), (1.72, .05), (0, .05)], face, d, 160)
    for i in range(60):
        a, g = 2 * math.pi * i / 60, i % 5 == 0
        m_ = caixote("m", (0.07 if g else 0.025, 0.26 if g else 0.10, 0.04), (0, 0, 0), pret, d, 0.008, 1)
        r = 1.50 if g else 1.58
        m_.location, m_.rotation_euler.z = (r * math.sin(a), r * math.cos(a), 0.07), -a
    ps = []
    for nome, L, l, z in (("hora", 0.85, 0.13, 0.12), ("minuto", 1.32, 0.09, 0.17)):
        p = vazio(nome, d)
        caixote(nome + "b", (l, L + 0.2, 0.045), (0, L / 2 - 0.1, z), pret, p, 0.02, 2)
        ps.append(p)
    torno("eixo", [(0, .05), (.13, .05), (.13, .24), (.1, .26), (0, .26)], pret, d, 48)
    return e, ps[0], ps[1]


def moto(ms):
    """Motinho de entrega com baú. ms: corpo, preto, aro, bau."""
    e = vazio("moto")
    rodas = []
    for x in (-1.05, 1.15):
        r = vazio("roda", e)
        r.location = (x, 0, 0.42)
        bpy.ops.mesh.primitive_torus_add(major_radius=0.33, minor_radius=0.105, major_segments=64, minor_segments=20)
        o = bpy.context.object
        o.rotation_euler.x, o.parent = math.pi / 2, r
        o.data.materials.append(ms["preto"])
        o.data.shade_smooth()
        g = torno("calota", [(0, -.07), (.22, -.07), (.25, -.03), (.25, .03), (.22, .07), (0, .07)], ms["aro"], r, 48)
        g.rotation_euler.x = math.pi / 2
        for k in range(5):
            a = 2 * math.pi * k / 5
            f = caixote("furo", (.05, .17, .11), (.135 * math.cos(a), -.045, .135 * math.sin(a)), ms["preto"], r, .015, 1)
            f.rotation_euler.y = -a
        rodas.append(r)
    lado = lambda nome, pts, esp, mt, bis=0.08: setattr(prisma(nome, pts, esp, mt, e, bis), "rotation_euler", (math.pi / 2, 0, 0))
    lado("traseira", [(-1.55, .62), (-1.50, .95), (-1.25, 1.14), (-.25, 1.12), (-.12, .95), (-.05, .55), (.05, .34), (-.55, .32), (-.62, .55), (-.82, .78), (-1.1, .86), (-1.35, .74)], .17, ms["corpo"])
    lado("piso", [(-.25, .30), (.72, .30), (.78, .40), (.72, .46), (-.25, .46)], .20, ms["corpo"], .05)
    lado("escudo", [(.55, .36), (.78, .34), (.98, .75), (.82, 1.62), (.66, 1.66), (.68, 1.1), (.60, .62)], .24, ms["corpo"])
    lado("paralama", [(.78, .62), (.90, .84), (1.15, .92), (1.42, .84), (1.58, .62), (1.50, .58), (1.36, .74), (1.15, .80), (.94, .74), (.86, .58)], .11, ms["corpo"], .04)
    lado("banco", [(-1.42, 1.16), (-1.44, 1.27), (-1.2, 1.33), (-.45, 1.30), (-.18, 1.22), (-.18, 1.14)], .17, ms["preto"], .06)
    tubo("garfo", [(.84, 0, 1.5), (.95, 0, 1.1), (1.12, 0, .45)], .05, ms["aro"], e)
    tubo("guidao", [(.62, -.48, 1.80), (.70, -.30, 1.84), (.80, 0, 1.70), (.70, .30, 1.84), (.62, .48, 1.80)], .045, ms["aro"], e)
    for y in (-.5, .5):
        tubo("manopla", [(.60, y - .1, 1.79), (.60, y, 1.79), (.61, y + .1, 1.79)], .062, ms["preto"], e)
    f = torno("farol", [(0, 0), (.17, 0), (.19, .05), (.15, .16), (0, .2)], ms["aro"], e, 48)
    f.location, f.rotation_euler.y = (.84, 0, 1.56), math.pi / 2 + .1
    caixote("bau", (.98, .92, .84), (-1.02, 0, 1.72), ms["bau"], e, .07, 4)
    caixote("tampa", (1.03, .97, .14), (-1.02, 0, 2.12), ms["preto"], e, .05, 3)
    return e, rodas


def chinelo(pai=None):
    """Sola de chinelo de dedo no lugar da carne."""
    e = vazio("chinelo", pai)
    sola, palm, tira = mat("sola", (0.045, 0.045, 0.048), 0.6, bump=0.3, escala=22), mat("palmilha", (0.36, 0.36, 0.37), 0.7, bump=0.35, escala=34), mat("tira", (0.025, 0.025, 0.028), 0.3, coat=0.5)
    pts = []
    for i in range(90):
        a = 2 * math.pi * i / 90
        u = math.cos(a)
        larg = 0.62 + 0.15 * u - 0.13 * math.exp(-((u + 0.15) / 0.35) ** 2)
        pts.append((1.72 * u, larg * math.sin(a) * (1 - 0.06 * u * math.sin(a))))
    a_ = prisma("sola", pts, .07, sola, e, .035)
    b_ = prisma("palm", [(x * .985, y * .97) for x, y in pts], .03, palm, e, .02)
    a_.location.z, b_.location.z = .105, .225
    tubo("tira1", [(1.02, .02, .24), (.98, .03, .44), (.62, .26, .58), (.15, .52, .50), (-.28, .60, .20)], .058, tira, e)
    tubo("tira2", [(1.02, .02, .24), (.98, .01, .44), (.62, -.24, .58), (.15, -.50, .50), (-.28, -.58, .20)], .058, tira, e)
    return e


def copo(pai=None):
    """Copo de refri com tampa e canudo."""
    e = vazio("copo", pai)
    pap, tp, cn = mat("papelc", (0.06, 0.06, 0.064), 0.45, coat=0.3), mat("tampac", (0.62, 0.62, 0.63), 0.25, coat=0.5), mat("canudo", (0.50, 0.50, 0.51), 0.35)
    torno("corpo", [(0, 0), (.56, 0), (.58, .03), (.78, 1.95), (0, 1.95)], pap, e, 128)
    torno("faixa", [(.655, .70), (.667, .70), (.735, 1.32), (.722, 1.32)], tp, e, 128)
    torno("tampa", [(0, 1.95), (.82, 1.95), (.84, 1.99), (.82, 2.06), (.74, 2.08), (.72, 2.17), (0, 2.17)], tp, e, 128)
    tubo("canudo", [(.12, 0, 2.1), (.16, 0, 2.5), (.20, 0, 2.86), (.24, 0, 2.98), (.50, 0, 3.10), (.72, 0, 3.20)], .062, cn, e)
    t_ = texto("refri", pap, .46, .01, 0, .95)
    return e, t_


def estrela(mt, r=0.62):
    pts = []
    for i in range(10):
        a, q_ = math.pi / 2 + math.pi * i / 5, r if i % 2 == 0 else r * .47
        pts.append((q_ * math.cos(a), q_ * math.sin(a)))
    fin = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):      # pontas arredondadas: pontos no meio das arestas e quinas suavizadas
        fin += [(x0 * .97, y0 * .97), (x0 * .8 + x1 * .2, y0 * .8 + y1 * .2), (x0 * .2 + x1 * .8, y0 * .2 + y1 * .8)]
    o = prisma("estrela", fin, .08, mt, None, .09)
    o.rotation_euler.x = math.pi / 2
    e = vazio("e")
    o.parent, o.location.z = e, r * .84
    return e


def quebra(o, semente=0):
    """Marca a superfície: pão ressecado, com rachaduras."""
    nt = o.active_material.node_tree
    b = nt.nodes["Principled BSDF"]
    tc, v, r, mx = (nt.nodes.new(k) for k in ("ShaderNodeTexCoord", "ShaderNodeTexVoronoi", "ShaderNodeValToRGB", "ShaderNodeMix"))
    v.feature, v.inputs["Scale"].default_value = "DISTANCE_TO_EDGE", 2.3
    r.color_ramp.elements[0].color, r.color_ramp.elements[1].position = (0.05, 0.05, 0.05, 1), 0.028
    mx.data_type, mx.blend_type, mx.inputs["Factor"].default_value = "RGBA", "MULTIPLY", 1.0
    de = b.inputs["Base Color"].links[0].from_socket
    nt.links.new(tc.outputs["Object"], v.inputs["Vector"])
    nt.links.new(v.outputs["Distance"], r.inputs["Fac"])
    nt.links.new(de, mx.inputs["A"])
    nt.links.new(r.outputs["Color"], mx.inputs["B"])
    nt.links.new(mx.outputs["Result"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value, b.inputs["Coat Weight"].default_value = 0.85, 0


def seco_burger(com_chinelo=False):
    """Lanche do concorrente: pão rachado, sem brilho. Opcional: sola de chinelo no lugar da carne."""
    ms = materiais(True)
    for k in ms.values():
        k.node_tree.nodes["Principled BSDF"].inputs["Coat Weight"].default_value = 0
        k.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.8
    global MIOLO, CARNE_D
    MIOLO, CARNE_D = mat("miolo_d", (0.62, 0.62, 0.62), 0.9, bump=0.7, escala=16, cor2=(0.42, 0.42, 0.42)), mat("carne_d", (0.10, 0.10, 0.10), 0.9, bump=1.0, escala=12, cor2=(0.20, 0.20, 0.20))
    p, c, z = hamburguer(ms, nome="seco")
    quebra(c["topo"].children[0])
    quebra(c["base"])
    for k in ("maionese", "tomate", "cebola"):
        for x in [c[k]] + list(c[k].children_recursive):
            x.hide_render = True
    c["alface"].location.z, c["topo"].location.z = .84, .88
    z.update(alface=.84, topo=.88)
    ch = None
    if com_chinelo:
        for x in (c["carne"], c["queijo"]):
            x.hide_render = True
        ch = chinelo(p)
        ch.location.z = .33
        c["alface"].location.z, c["topo"].location.z = .60, .66
        z.update(alface=.60, topo=.66)
    return p, c, z, ch


MIOLO = CARNE_D = None
DENTES = [((.80, -.62), .36), ((.98, -.28), .34), ((.50, -.90), .36), ((1.05, -.75), .55)]


def morde(p, c, q=None):
    """Tira uma mordida do lanche a partir do quadro q (sem q, já mordido). Folhas finas: apaga os pontos; peças cheias: corte feito uma vez só."""
    bpy.context.view_layer.update()
    for o in [c["base"], c["carne"], c["queijo"], c["alface"], c["topo"].children[0]]:
        n = o.copy()
        n.data = o.data.copy()
        bpy.context.collection.objects.link(n)
        if o in (c["queijo"], c["alface"]):
            bm = bmesh.new()
            bm.from_mesh(n.data)
            bmesh.ops.delete(bm, geom=[v for v in bm.verts if any(math.hypot(v.co.x - x, v.co.y - y) < r + .02 * math.sin(40 * math.atan2(v.co.y - y, v.co.x - x)) for (x, y), r in DENTES)], context="VERTS")
            bm.to_mesh(n.data)
            bm.free()
        else:
            ms_ = n.data.materials
            ms_.append(MIOLO if o is not c["carne"] else CARNE_D)
            for (x, y), r in DENTES:
                bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=r, depth=6, location=(x, y, 0))
                k = bpy.context.object
                for mm in ms_:
                    k.data.materials.append(mm)
                for f in k.data.polygons:
                    f.material_index = len(ms_) - 1
                md = n.modifiers.new("m", "BOOLEAN")
                md.operation, md.object, md.solver = "DIFFERENCE", k, "MANIFOLD"
                mm_ = bpy.data.meshes.new_from_object(n.evaluated_get(bpy.context.evaluated_depsgraph_get()))
                n.modifiers.clear()
                n.data = mm_
                bpy.data.objects.remove(k)
            ms_ = n.data.materials
        if q:
            esconde(n, ate=q)
            esconde(o, desde=q)
        else:
            o.hide_render = True


def poeira(q, n=26, semente=1, raio=1.0, esc=1.0, mt=None):
    """Migalhas e pó que espirram do chão no quadro q."""
    import random
    random.seed(semente)
    mt = mt or mat("po", (0.28, 0.28, 0.285), 0.9)
    for i in range(n):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=random.uniform(.025, .085) * esc)
        o = bpy.context.object
        o.data.materials.append(mt)
        o.scale = (1, random.uniform(.5, 1), random.uniform(.5, 1))
        a, v, h = random.uniform(0, 2 * math.pi), random.uniform(.5, 1.7) * esc, random.uniform(.25, 1.1) * esc
        x0, y0 = raio * math.cos(a), raio * math.sin(a)
        T_ = 8 + 9 * h
        anima(o, "location", [(q, x0, "QUAD", "EASE_OUT"), (q + T_ * 1.3, x0 + v * math.cos(a)), (q + T_ * 1.3 + 1, x0 + v * math.cos(a))], 0)
        anima(o, "location", [(q, y0, "QUAD", "EASE_OUT"), (q + T_ * 1.3, y0 + v * math.sin(a)), (q + T_ * 1.3 + 1, y0 + v * math.sin(a))], 1)
        anima(o, "location", [(q, .05, "QUAD", "EASE_OUT"), (q + T_ / 2, h, "QUAD", "EASE_IN"), (q + T_, .03)], 2)
        esconde(o, ate=q)


# ---------- cenas ----------
def espera():
    """O relógio dispara a cada "espera"."""
    palco_escuro(0.25)
    e, h, mi = relogio()
    e.location.z = 2.1
    e1, e2 = m("e1"), m("e2")
    # ponteiro dos minutos: anda em solavancos que aceleram
    giro = [(1, 1.2, "QUAD", "EASE_IN_OUT"), (e1 - 3, -11.0, "CUBIC", "EASE_IN_OUT"), (e1 + 12, -21.0, "SINE", "EASE_IN_OUT"), (e2 - 3, -22.0, "CUBIC", "EASE_IN"), (N + 1, -52.0)]
    anima(mi, "rotation_euler", giro, 2)
    anima(h, "rotation_euler", [(g[0], -1.9 + g[1] / 7, *g[2:]) for g in giro], 2)
    anima(e, "rotation_euler", [(1, -0.42, "SINE", "EASE_IN_OUT"), (N, 0.34)], 2)
    for k in (e1, e2):
        anima(e, "scale", [(k - 1, (1, 1, 1), "SINE", "EASE_OUT"), (k + 3, (1.05, 1.05, 1.05), "SINE", "EASE_IN_OUT"), (k + 11, (1, 1, 1))])
    area("key", (-4.5, -6.5, 6.5), (0, 0, 2.1), 3.5, 900).data.specular_factor = 0.15
    area("rimD", (4.5, 2.5, 5), (0, 0, 2.1), 2, 900)
    area("rimE", (-4.5, 2.5, 3), (0, 0, 2.1), 2, 500)
    area("baixo", (3, -6, 1), (0, 0, 2.1), 2, 200).data.specular_factor = 0.15
    cam, alvo = camera((0, -21, 2.6), (0, 0, 2.15), 72)
    anima(cam, "location", [(1, -22.4, "SINE", "EASE_IN_OUT"), (N, -19.4)], 1)


def motinho():
    """A moto acelera no lugar: roda gira, treme, solta fumaça e não anda."""
    palco_claro()
    ms = dict(corpo=mat("corpo", (0.17, 0.17, 0.175), 0.25, coat=0.8), preto=mat("preto", (0.012, 0.012, 0.014), 0.45), aro=mat("aro", (0.55, 0.55, 0.56), 0.25, metal=1), bau=mat("bau", (0.045, 0.045, 0.048), 0.4, coat=0.4))
    e, rodas = moto(ms)
    e.rotation_euler.z = -0.42
    for r in rodas:
        anima(r, "rotation_euler", [(1, 0.0, "LINEAR"), (N + 1, (N + 1) * 0.62)], 1)
    for i in range(1, N + 2):      # tremedeira do motor
        e.location.z = 0.022 * math.sin(i * 2.4)
        e.rotation_euler.y = 0.010 * math.sin(i * 1.7)
        e.keyframe_insert("location", index=2, frame=i)
        e.keyframe_insert("rotation_euler", index=1, frame=i)
    fum = mat("fumaca", (0.50, 0.50, 0.51), 1.0)
    for i in range(7):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4, radius=.2)
        o = bpy.context.object
        o.data.materials.append(fum)
        o.data.shade_smooth()
        q0 = -12 + i * 8
        anima(o, "location", [(q0, -1.55, "SINE", "EASE_OUT"), (q0 + 26, -2.05 - .08 * (i % 3))], 0)
        anima(o, "location", [(q0, .35, "SINE"), (q0 + 26, .9 + .15 * (i % 2))], 2)
        anima(o, "location", [(q0, .45, "SINE"), (q0 + 26, .8)], 1)
        anima(o, "scale", [(q0, (.25,) * 3, "SINE", "EASE_OUT"), (q0 + 16, (.95,) * 3, "SINE", "EASE_IN"), (q0 + 26, (.01,) * 3)])
    luz_clara(1.0, 1.1)
    cam, alvo = camera((0, -19, 3.2), (-0.12, 0, 1.15), 72)
    anima(cam, "location", [(1, -18.6, "SINE", "EASE_OUT"), (N, -17.4)], 1)


def seco():
    """Cai feito tijolo, racha e solta pó; no "chinelo" o pão levanta e mostra a sola."""
    palco_escuro(0.45)
    p, c, z, ch = seco_burger(True)
    q, k = m("chega"), m("sola")
    cai(p, q, 7.5, 0.0, 9, 0.10)
    anima(p, "rotation_euler", [(q - 9, 0.5, "QUAD"), (q, 0.0)], 1)
    p.rotation_euler.z = -0.35
    poeira(q, 46, 2, 1.0, 1.1, mat("po", (0.35, 0.35, 0.355), 0.9))
    for o, h, g in ((c["topo"], 1.55, -0.5), (c["alface"], 0.95, -0.3)):
        b = z["topo" if o is c["topo"] else "alface"]
        anima(o, "location", [(k - 3, b, "BACK", "EASE_OUT", 1.3), (k + 9, b + h, "SINE", "EASE_IN_OUT"), (N + 8, b + h + .12)], 2)
        anima(o, "rotation_euler", [(k - 3, 0.0, "BACK", "EASE_OUT", 1.3), (k + 9, g)], 1)
    anima(ch, "rotation_euler", [(k - 3, 0.0, "BACK", "EASE_OUT", 1.2), (k + 12, -0.55)], 2)
    anima(ch, "rotation_euler", [(k - 3, 0.0, "BACK", "EASE_OUT", 1.2), (k + 12, 0.30)], 0)
    anima(ch, "location", [(k - 3, 0.33, "BACK", "EASE_OUT", 1.2), (k + 12, 0.72)], 2)
    area("key", (-3.6, -4.4, 5.2), (0, 0, .8), 3, 520).data.specular_factor = 0.15
    area("rimD", (3.6, 3.4, 3.4), (0, 0, .9), 2, 700).data.specular_factor = 0.06
    area("rimE", (-3.8, 3.2, 2.2), (0, 0, .9), 2, 380).data.specular_factor = 0.06
    area("fill", (4.2, -4.4, 1.6), (0, 0, .8), 3, 200).data.specular_factor = 0.15
    cam, alvo = camera((0, -14.5, 2.9), (0, 0, 0.95), 72)
    anima(cam, "location", [(1, -15.4, "SINE", "EASE_IN_OUT"), (k - 4, -14.6, "CUBIC", "EASE_IN_OUT"), (k + 12, -16.6)], 1)
    anima(cam, "location", [(1, 2.4, "SINE", "EASE_IN_OUT"), (k - 4, 2.6, "CUBIC", "EASE_IN_OUT"), (k + 12, 5.0)], 2)
    anima(alvo, "location", [(k - 4, .95, "CUBIC", "EASE_IN_OUT"), (k + 12, 1.25)], 2)


def refri():
    """Mordida no lanche seco e o copo de refri que chega para socorrer."""
    palco_claro()
    p, c, z, _ = seco_burger()
    p.rotation_euler.z = 0.5
    b_, r_ = m("mordida"), m("refri")
    morde(p, c, round(b_))
    poeira(round(b_), 22, 5, .9, .9, mat("po", (0.20, 0.20, 0.205), 0.9))
    anima(p, "scale", [(b_ - 1, (1, 1, 1), "SINE", "EASE_OUT"), (b_ + 2, (1.05, 1.05, .93), "SINE", "EASE_IN_OUT"), (b_ + 8, (1, 1, 1))])
    anima(p, "location", [(r_ - 8, 0.0, "BACK", "EASE_OUT", 1.1), (r_ + 5, -.95)], 0)
    e, t_ = copo()
    t_.parent, t_.location = e, (0, -.74, .90)
    t_.rotation_euler.x = math.pi / 2 - .10
    e.location.x = 1.18
    e.scale = (1.08,) * 3
    cai(e, r_, 7.0, 0.0, 10, .18)
    esconde(e, ate=r_ - 9)
    luz_clara(1.0, 1.1)
    cam, alvo = camera((0, -19, 3.8), (0, 0, 1.25), 72)
    anima(cam, "location", [(1, -16.0, "SINE", "EASE_IN_OUT"), (r_ - 8, -16.6, "CUBIC", "EASE_IN_OUT"), (r_ + 6, -20.6)], 1)


def pagou():
    """A etiqueta de preço cai e esmaga o lanche."""
    palco_escuro(0.35)
    p, c, z, _ = seco_burger()
    p.rotation_euler.z = .3
    q = m("pagou")
    et = vazio("etiqueta")
    papel, tinta = mat("etq", (0.72, 0.72, 0.73), 0.35, metal=0.6), mat("tinta", (0.012, 0.012, 0.014), 0.3)
    f = prisma("corpo", [(-1.75, 0), (1.35, 0), (1.95, .85), (1.35, 1.7), (-1.75, 1.7)], .16, papel, et, .05)
    f.rotation_euler.x = math.pi / 2
    furo = torno("furo", [(0, 0), (.15, 0), (.15, .03), (0, .03)], tinta, et, 48)
    furo.location, furo.rotation_euler.x = (1.50, -.20, .85), math.pi / 2
    tx = texto("R$$$", tinta, 1.18, .02, 0, .95)
    tx.parent, tx.location = et, (-.28, -.215, .42)
    cai(et, q, 8.0, .36, 9, .12)
    anima(et, "rotation_euler", [(q - 9, -.25, "QUAD"), (q, 0.0), (q + 1, 0.0)], 1)
    esconde(et, ate=q - 8)
    anima(p, "scale", [(q - 1, (1, 1, 1), "QUAD", "EASE_OUT"), (q + 1, (1.42, 1.42, .22), "SINE", "EASE_OUT"), (q + 5, (1.36, 1.36, .25), "SINE"), (q + 9, (1.38, 1.38, .23))])
    poeira(q, 46, 7, 1.3, 1.25, mat("po", (0.35, 0.35, 0.355), 0.9))
    area("key", (-3.6, -5.4, 5.2), (0, 0, 1), 3, 650).data.specular_factor = 0.15
    area("rimD", (3.6, 3.4, 4.4), (0, 0, 1.2), 2, 800).data.specular_factor = 0.06
    area("rimE", (-3.8, 3.2, 3.2), (0, 0, 1.2), 2, 420).data.specular_factor = 0.06
    cam, alvo = camera((0, -17.5, 2.6), (0, 0, 1.05), 72)
    anima(cam, "location", [(1, -16.4, "SINE", "EASE_IN_OUT"), (q, -17.6), (N, -18.3)], 1)
    for i, d_ in enumerate((.10, -.07, .04, -.02, 0)):      # tranco da batida
        alvo.location.z = 1.05 + d_
        alvo.keyframe_insert("location", index=2, frame=q + 2 * i)
    alvo.location.z = 1.05
    alvo.keyframe_insert("location", index=2, frame=max(1, q - 1))


def estrelas():
    """Cinco estrelas: cada defeito derruba uma. No fim sobra uma só."""
    palco_claro()
    mt = mat("est", (0.14, 0.14, 0.145), 0.28, coat=0.7)
    xs = [-2.16, -1.08, 0, 1.08, 2.16]
    ordem = [(4, m("demorado")), (3, m("seco")), (2, m("caro")), (1, m("cinco"))]
    es = []
    for i, x in enumerate(xs):
        e = estrela(mt, .58)
        e.location.x = x
        anima(e, "scale", [(1 + i * 1.5, (.01,) * 3, "BACK", "EASE_OUT", 1.8), (8 + i * 1.5, (1, 1, 1))])
        es.append(e)
    for i, q in ordem:
        lado = -1 if i % 2 else 1
        anima(es[i], "rotation_euler", [(q, 0.0, "QUAD", "EASE_IN"), (q + 8, lado * 1.50, "SINE", "EASE_OUT"), (q + 11, lado * 1.36, "SINE", "EASE_IN"), (q + 14, lado * 1.50)], 0)
        anima(es[i], "location", [(q, 0.0, "QUAD", "EASE_IN"), (q + 8, .17), (q + 9, .17)], 2)
        poeira(q + 8, 7, i, .25, .55, mt)
        for o in bpy.data.objects:
            pass
    f = m("cinco") + 12
    anima(es[0], "rotation_euler", [(f, 0.0, "SINE", "EASE_IN_OUT"), (f + 4, .20, "SINE", "EASE_IN_OUT"), (f + 9, -.16, "SINE", "EASE_IN_OUT"), (f + 14, .08, "SINE", "EASE_IN_OUT"), (f + 19, 0.0)], 1)
    luz_clara(.6, 1.1)
    cam, alvo = camera((0, -21.4, 11.2), (0, 0, .30), 72)
    anima(cam, "location", [(1, -22.3, "SINE", "EASE_OUT"), (N, -21.4)], 1)


def monta():
    """Santo Burger, em cor: cada ingrediente cai na palavra dele."""
    palco_escuro(0.3)
    ms = materiais()
    p, c, z = hamburguer(ms)
    c["maionese"].hide_render = True
    # maionese por cima do queijo, escorrendo pela borda
    mai = torno("maio2", [(0, 0), (.74, 0), (.86, .015), (.84, .06), (.5, .085), (0, .09)], ms["maionese"], p, 200, ruido=.075, freq=1.9, semente=3)
    c["maio2"], z["maio2"] = mai, .775
    z.update(tomate=.87, cebola=1.02, alface=1.15, topo=1.21)
    for k in ("tomate", "cebola", "alface", "topo"):
        c[k].location.z = z[k]
    qs = dict(carne=m("carne"), queijo=m("queijo"), maio2=m("maionese"), tomate=m("tomate"), cebola=m("pao") - 9, alface=m("pao") - 4, topo=m("pao") + 5)
    for k, q in qs.items():
        if k != "queijo":
            cai(c[k], q, z[k] + 4.8, z[k], 10, 0.10)
        giro = dict(carne=.3, queijo=-.3, maio2=0, tomate=.5, cebola=-.5, alface=.35, topo=-.22)[k]
        anima(c[k], "rotation_euler", [(q - 10, giro, "SINE"), (q, 0.0)], 1)
        anima(p, "scale", [(q, (1, 1, 1), "SINE", "EASE_OUT"), (q + 3, (1.018, 1.018, 0.955), "SINE", "EASE_IN_OUT"), (q + (9 if k not in ("cebola", "alface") else 4), (1, 1, 1))])
        esconde(c[k], ate=q - 9)
    o, q = c["queijo"], qs["queijo"]
    anima(o, "location", [(q - 10, z["queijo"] + 4.8, "QUAD", "EASE_IN"), (q, z["queijo"] + 0.10, "CUBIC", "EASE_OUT"), (q + 20, z["queijo"])], 2)
    anima(o, "scale", [(q - 10, (1, 1, 0.12), "LINEAR"), (q, (1, 1, 0.12), "CUBIC", "EASE_OUT"), (q + 20, (1, 1, 1.12))])
    q = qs["maio2"]
    anima(mai, "scale", [(q, (.62, .62, 1.6), "CUBIC", "EASE_OUT"), (q + 14, (1.03, 1.03, 1.0))])
    anima(p, "rotation_euler", [(1, 0.1, "SINE", "EASE_IN_OUT"), (N + 6, 1.35)], 2)
    luz_heroi(0.9, 1.1)
    cam, alvo = camera((0, -11.5, 2.0), (0, 0, 1.0), 74)
    anima(cam, "location", [(1, -14.2, "SINE", "EASE_IN_OUT"), (qs["carne"], -12.6, "SINE", "EASE_IN_OUT"), (N, -11.0)], 1)
    anima(cam, "location", [(1, 3.0, "SINE", "EASE_IN_OUT"), (N, 1.5)], 2)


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
    anima(cam, "location", [(1, -20.4, "SINE", "EASE_IN_OUT"), (q, -21.6), (N + 10, -21.0)], 1)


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


def moeda():
    """O dinheiro machucado: moeda com curativo entra rolando, cambaleia e tomba."""
    palco_claro()
    met, esc, cur, alm = mat("metal", (0.22, 0.22, 0.23), 0.3, metal=0.5, coat=0.4), mat("esc", (0.02, 0.02, 0.022), 0.35), mat("curativo", (0.62, 0.62, 0.62), 0.75), mat("almof", (0.42, 0.42, 0.42), 0.85)
    R = 1.25
    g = vazio("g")
    d = vazio("d", g)
    d.location.z = R
    f = torno("disco", [(0, -.13), (R - .05, -.13), (R, -.09), (R, .09), (R - .05, .13), (R - .14, .13), (R - .17, .09), (0, .09)], met, d, 180)
    f.rotation_euler.x = math.pi / 2
    tx = texto("R$", esc, 1.15, .05, .01, .93)
    tx.parent, tx.location = d, (0, -.12, -.42)
    for (x, zz, a) in ((.52, .58, -.65), (-.60, -.52, .55)):
        v = vazio("v", d)
        v.location, v.rotation_euler.y = (x, -.155, zz), a
        caixote("fita", (.86, .035, .25), (0, 0, 0), cur, v, .015, 2)
        caixote("almo", (.27, .05, .23), (0, -.008, 0), alm, v, .012, 2)
    s_ = m("sofreu")
    ang = lambda x: x / R
    anima(g, "location", [(1, -5.2, "SINE", "EASE_OUT"), (s_, 0.0), (s_ + 1, 0.0)], 0)
    anima(d, "rotation_euler", [(1, ang(-5.2), "SINE", "EASE_OUT"), (s_, 0.0), (s_ + 1, 0.0)], 1)
    t_ = m("outros")
    anima(g, "rotation_euler", [(s_, 0.0, "SINE", "EASE_IN_OUT"), (s_ + 6, .14, "SINE", "EASE_IN_OUT"), (s_ + 13, -.16, "SINE", "EASE_IN_OUT"), (t_ - 4, .05, "QUAD", "EASE_IN"), (t_ + 6, -1.44, "SINE", "EASE_OUT"), (t_ + 9, -1.34, "SINE", "EASE_IN"), (t_ + 12, -1.44)], 0)
    luz_clara(1.0, 1.1)
    area("frente", (2.5, -6, 3), (0, 0, 1), 2, 120)
    cam, alvo = camera((0, -17.5, 3.6), (0, 0, 1.2), 72)
    anima(cam, "location", [(1, -18.4, "SINE", "EASE_OUT"), (N, -17.0)], 1)


def fecho():
    """A piada volta: o lanche seco e, do lado, o refri."""
    palco_claro()
    p, c, z, _ = seco_burger()
    p.rotation_euler.z, p.location.x = .5, 0
    morde(p, c)
    l = m("refri")
    anima(p, "scale", [(1, (.9, .9, .9), "BACK", "EASE_OUT", 1.5), (8, (1, 1, 1))])
    anima(p, "location", [(l - 8, 0.0, "BACK", "EASE_OUT", 1.1), (l + 5, -.95)], 0)
    e, t_ = copo()
    t_.parent, t_.location = e, (0, -.74, .90)
    t_.rotation_euler.x = math.pi / 2 - .10
    e.scale, e.location.x = (1.08,) * 3, 1.18
    cai(e, l, 7.0, 0.0, 10, .18)
    esconde(e, ate=l - 9)
    luz_clara(1.0, 1.1)
    cam, alvo = camera((0, -20, 3.8), (0, 0, 1.5), 72)
    anima(cam, "location", [(1, -20.8, "SINE", "EASE_OUT"), (N, -22.6)], 1)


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
