"""Cenas 3D do anúncio "Você tem costume" (Santo Burger): as palavras da copy viram objetos 3D, em preto e branco; a cor só entra com o Santo Burger.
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
import random


def branco():
    return mat("branco", (0.62, 0.62, 0.63), 0.32, metal=0.55, coat=0.3)


def cinza():
    return mat("cinza", (0.20, 0.20, 0.21), 0.35, metal=0.8)


def amarelo():
    return mat("ama", (1.0, 0.50, 0.015), 0.25, metal=0.15, coat=0.6)


def palavra(txt, mt, larg, prof=0.17):
    """Palavra 3D em pé, com a largura pedida; o pai fica no chão, no centro."""
    o = texto(txt, mt, 1.0, prof, 0.02, 0.93)
    bpy.context.view_layer.update()
    k = larg / o.dimensions.x
    o.scale = (k, k, k)
    p = vazio("p")
    o.parent = p
    o.location.z = 0.02
    return p


def luz_texto(y=-.4, z=.7):
    area("E", (-5, -6, 5), (0, y, z), 2.2, 900)
    area("D", (5, -4, 3), (0, y, z), 1.4, 420)
    area("contra", (0, 5, 5), (0, y, z), 3, 260).data.specular_factor = 0.0


def tomba(p, q):
    """A palavra cai de costas, quica e some no chão."""
    H = math.pi / 2
    anima(p, "rotation_euler", [(q, 0.0, "QUAD", "EASE_IN"), (q + 9, -H + .02, "SINE", "EASE_OUT"), (q + 12, -H + .10, "SINE", "EASE_IN"), (q + 15, -H + .02)], 0)
    anima(p, "location", [(q, p.location.y, "QUAD", "EASE_OUT"), (q + 10, p.location.y + .9)], 1)
    anima(p, "location", [(q + 9, 0.0, "SINE", "EASE_IN"), (q + 19, -.9)], 2)


def treme(alvo, q, z, f=.10):
    for i, d in enumerate((f, -.7 * f, .4 * f, -.2 * f, 0)):
        alvo.location.z = z + d
        alvo.keyframe_insert("location", index=2, frame=q + 2 * i)
    alvo.location.z = z
    alvo.keyframe_insert("location", index=2, frame=max(1, q - 1))


def padrao():
    global VISTA
    VISTA = "Standard"


def azar():
    """AZAR em pé; COSTUME cai na frente e derruba."""
    padrao()
    palco_escuro(0.22)
    a, c = palavra("AZAR", branco(), 3.3, .2), palavra("COSTUME", branco(), 3.75, .2)
    cai(a, m("azar"), 5.2, 0.0, 9, .12)
    q = m("costume")
    tomba(a, q)
    anima(c, "location", [(1, -.75), (2, -.75)], 1)
    cai(c, q, 6.0, 0.0, 8, .12)
    esconde(c, ate=q - 8)
    luz_texto()
    fx = area("faixa", (-6, -9, 2.6), (0, -.7, .6), .6, 420, tam_y=4)
    anima(fx, "location", [(1, -7.0, "SINE", "EASE_IN_OUT"), (N, 7.0)], 0)
    cam, alvo = camera((0, -19, 1.6), (0, -.4, .9), 72)
    anima(cam, "location", [(1, -18.2, "SINE", "EASE_OUT"), (q, -18.8, "SINE", "EASE_OUT"), (N, -18.0)], 1)
    anima(cam, "location", [(1, -1.6, "SINE", "EASE_IN_OUT"), (N, .6)], 0)
    treme(alvo, q, .9)


def pilha():
    """PEDE, ESPERA, FRIO, SECO, CARO: uma torre que balança e cai."""
    palco_claro()
    esc, cla, tx = mat("bloco", (0.030, 0.030, 0.033), 0.35, coat=0.5), mat("bloco2", (0.16, 0.16, 0.165), 0.35, coat=0.5), mat("letra", (0.85, 0.85, 0.85), 0.4)
    torre = vazio("torre")
    torre.location.x = 1.55
    A = .70
    for i, (k, rz, dx) in enumerate((("pede", .10, 0), ("espera", -.14, .06), ("frio", .16, -.08), ("seco", -.12, .10), ("caro", .18, -.04))):
        b = vazio("b", torre)
        caixote("c", (3.05, .95, A - .02), (0, 0, A / 2), esc if i % 2 == 0 else cla, b, .07, 4)
        t_ = texto(k.upper(), tx, .62, .02, .004, .95)
        t_.parent, t_.location = b, (0, -.49, A / 2 - .225)
        b.rotation_euler.z, b.location.x = rz, dx - 1.55
        q = m(k)
        cai(b, q, i * A + 5.2, i * A, 8, .07)
        esconde(b, ate=q - 8)
    f = m("caro")
    anima(torre, "rotation_euler", [(f, 0.0, "SINE", "EASE_IN_OUT"), (f + 5, -.045, "SINE", "EASE_IN_OUT"), (f + 9, .02, "QUAD", "EASE_IN"), (N + 3, 1.15)], 1)
    luz_clara(1.6, 1.1)
    cam, alvo = camera((0, -20.5, 3.6), (0, 0, 1.45), 72)
    anima(cam, "location", [(1, -18.6, "SINE", "EASE_IN_OUT"), (N, -21.4)], 1)


def calendario():
    """Folhinha de mesa com SEX."""
    e = vazio("cal")
    pap, top, tin, arg = mat("pap", (0.66, 0.66, 0.67), 0.5), mat("topc", (0.05, 0.05, 0.055), 0.35, coat=0.5), mat("tin", (0.015, 0.015, 0.017), 0.4), mat("arg", (0.6, 0.6, 0.61), 0.2, metal=1)
    caixote("corpo", (2.7, .60, 2.05), (0, 0, 1.03), pap, e, .09, 4)
    caixote("faixa", (2.74, .64, .56), (0, 0, 2.08), top, e, .09, 4)
    for x in (-.8, .8):
        tubo("argola", [(x, -.40, 2.02), (x, -.44, 2.30), (x, -.10, 2.52), (x, .20, 2.40)], .055, arg, e)
    t_ = texto("SEX", tin, 1.22, .015, .004, .94)
    t_.parent, t_.location = e, (0, -.315, .46)
    d = texto("SEXTA DE NOVO", pap, .215, .006, .002, 1.0)
    d.parent, d.location = e, (0, -.335, 1.98)
    return e


def promessa():
    """NUNCA MAIS cai firme; a sexta-feira cai em cima e esmaga."""
    padrao()
    palco_escuro(0.3)
    br = branco()
    p = vazio("nm")
    a, b = palavra("NUNCA", br, 3.1, .2), palavra("MAIS", br, 3.1, .2)
    bpy.context.view_layer.update()
    h = b.children[0].scale.z * .74
    for o, z in ((b, 0.0), (a, h + .14)):
        o.parent, o.location.z = p, z
    q, s_ = m("nunca"), m("sexta")
    cai(p, q, 6.0, 0.0, 9, .12)
    esconde(p, ate=q - 9)
    anima(p, "scale", [(s_ - 1, (1, 1, 1), "QUAD", "EASE_OUT"), (s_ + 1, (1.12, 1.3, .10), "SINE", "EASE_OUT"), (s_ + 5, (1.08, 1.25, .13)), (s_ + 9, (1.10, 1.25, .12))])
    c = calendario()
    cai(c, s_, 8.0, .24, 8, .14)
    esconde(c, ate=s_ - 8)
    poeira(s_, 40, 3, 1.3, 1.2, mat("po", (0.35, 0.35, 0.355), 0.9))
    n = m("novo")
    anima(c, "rotation_euler", [(n - 2, 0.0, "SINE", "EASE_IN_OUT"), (n + 3, .10, "SINE", "EASE_IN_OUT"), (n + 7, -.07, "SINE", "EASE_IN_OUT"), (n + 11, 0.0)], 1)
    luz_texto(0, 1.1)
    cam, alvo = camera((0, -19, 2.3), (0, 0, 1.15), 72)
    anima(cam, "location", [(1, -18.0, "SINE", "EASE_IN_OUT"), (s_, -18.6), (N, -17.6)], 1)
    treme(alvo, s_, 1.15, .12)


def peca_bumerangue():
    """Bumerangue de madeira em cinza, girando em torno do próprio centro."""
    mt, fx = mat("bum", (0.10, 0.10, 0.105), 0.3, coat=0.7), mat("fx", (0.70, 0.70, 0.71), 0.35)
    L, l = 1.55, .27
    eixo = []
    for i in range(121):      # arco aberto em V suave
        u = i / 60 - 1
        eixo.append(Vector((L * u, .95 * (1 - abs(u) ** 1.8) - .46, 0)))
    def faixa(a, b, larg, esp):
        e_, d_ = [], []
        pts = eixo[a:b + 1]
        for i, p_ in enumerate(pts):
            t_ = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
            n_ = Vector((-t_.y, t_.x, 0))
            k = a + i
            w_ = larg * (1 if 11 < k < 109 else math.sqrt(max(.02, 1 - ((12 - min(k, 120 - k)) / 12.1) ** 2)))
            e_.append((p_ + n_ * w_)[:2])
            d_.append((p_ - n_ * w_)[:2])
        return e_ + d_[::-1]
    g = vazio("giro")
    prisma("bum", faixa(0, 120, l, 0), .06, mt, g, .05)
    for a, b in ((16, 22), (98, 104)):
        prisma("fx", faixa(a, b, l * 1.0, 0), .108, fx, g, .01)
    return g


def voo(g, pts, voltas):
    """pts: [(quadro, (x, y, z), inclinação)] com passagem suave; gira o tempo todo no plano dele."""
    e = vazio("voo")
    g.parent = e
    for q, l, inc in pts:
        e.location, e.rotation_euler = l, (inc, 0, 0)
        e.keyframe_insert("location", frame=q)
        e.keyframe_insert("rotation_euler", frame=q)
    anima(g, "rotation_euler", [(pts[0][0], 0.0, "LINEAR"), (pts[-1][0], voltas * 2 * math.pi)], 2)
    return e


def bumerangue():
    """Você vai embora... e volta."""
    palco_claro()
    v = m("volta")
    g = peca_bumerangue()
    D = math.pi / 2
    voo(g, [(1, (.2, -1.0, 1.5), D - .15), (14, (.9, 4, 2.2), D - .35), (round(v * .36), (1.5, 24, 5.6), D - .7), (round(v * .62), (-2.4, 30, 6.6), D - .7), (v - 10, (-1.9, 8, 3.3), D - .4), (v + 6, (0, -1.2, 1.45), D - .12), (N + 2, (.05, -1.3, 1.45), D - .1)], 9)
    luz_clara(1.2, 1.1)
    area("frente", (2.5, -7, 4), (0, 0, 1.4), 2.5, 160)
    cam, alvo = camera((0, -20, 2.6), (0, 0, 1.45), 72)
    anima(cam, "location", [(1, -19.4, "SINE", "EASE_IN_OUT"), (N, -18.8)], 1)


def quebra():
    """COSTUME em pé; na palavra "quebra" vira caco."""
    padrao()
    palco_escuro(0.25)
    mt = branco()
    t_ = palavra("COSTUME", mt, 3.75, .2).children[0]
    bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(t_.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    me.transform(t_.matrix_world)
    t_.hide_render = True
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    random.seed(5)
    cacos = []
    falta = set(bm.verts)
    while falta:      # uma letra por vez
        pilha_, ilha = [falta.pop()], set()
        while pilha_:
            v = pilha_.pop()
            ilha.add(v)
            for e_ in v.link_edges:
                o = e_.other_vert(v)
                if o in falta:
                    falta.discard(o)
                    pilha_.append(o)
        ids = {v: i for i, v in enumerate(ilha)}
        nova = bmesh.new()
        vs = [nova.verts.new(v.co) for v in ids]
        for f in {f for v in ilha for f in v.link_faces}:
            nova.faces.new([vs[ids[v]] for v in f.verts])
        partes = [nova]
        for _ in range(3):
            prox = []
            for b in partes:
                c = sum((v.co for v in b.verts), Vector()) / len(b.verts)
                n = Vector((random.uniform(-1, 1), random.uniform(-.25, .25), random.uniform(-1, 1))).normalized()
                for lado in (True, False):
                    k = b.copy()
                    r = bmesh.ops.bisect_plane(k, geom=k.verts[:] + k.edges[:] + k.faces[:], plane_co=c, plane_no=n, clear_inner=lado, clear_outer=not lado)
                    bor = [e_ for e_ in k.edges if e_.is_boundary]
                    if bor:
                        bmesh.ops.holes_fill(k, edges=bor, sides=0)
                    if len(k.faces) > 3:
                        prox.append(k)
            partes = prox
        cacos += partes
    q = round(m("quebra"))
    for b in cacos:
        c = sum((v.co for v in b.verts), Vector()) / len(b.verts)
        for v in b.verts:
            v.co -= c
        o = objeto("caco", b, mt, None, suave=False)
        o.location = c
        vel = Vector((c.x * 2.3 + random.uniform(-1.2, 1.2), random.uniform(-5.5, .5), random.uniform(1.5, 6.5) + c.z * 2))
        gi = [random.uniform(-9, 9) for _ in range(3)]
        pos, rot = Vector(c), [0, 0, 0]
        o.keyframe_insert("location", frame=q)
        o.keyframe_insert("rotation_euler", frame=q)
        for f in range(q + 1, N + 2):
            vel.z -= 15 / 30
            pos += vel / 30
            if pos.z < .06:
                pos.z, vel = .06, Vector((vel.x * .5, vel.y * .5, -vel.z * .28))
                gi = [x * .4 for x in gi]
            rot = [a + b_ / 30 for a, b_ in zip(rot, gi)]
            o.location, o.rotation_euler = pos, rot
            o.keyframe_insert("location", frame=f)
            o.keyframe_insert("rotation_euler", frame=f)
    luz_texto()
    fogo = area("fogo", (0, 5, 4.5), (0, -1, .5), 3, 0, (1, .42, .08))      # clarão laranja que puxa a cena do fogo
    fogo.data.specular_factor = 0.0
    anima(fogo.data, "energy", [(q, 0.0, "QUAD", "EASE_IN"), (N, 900.0)])
    cam, alvo = camera((0, -18, 1.6), (0, -.2, .85), 72)
    anima(cam, "location", [(1, -18.6, "SINE", "EASE_IN_OUT"), (N, -17.0)], 1)
    treme(alvo, q, .85, .12)


def nota():
    """Cinco estrelas acendem e a nota cai."""
    padrao()
    palco_escuro(0.2)
    am = amarelo()
    for i in range(5):
        e = estrela(am, .62)
        e.location = ((i - 2) * .84, .1, 1.95)
        q = 1 + i * 3
        anima(e, "scale", [(q, (.01,) * 3, "BACK", "EASE_OUT", 2.0), (q + 8, (.65,) * 3)])
        anima(e, "rotation_euler", [(q, -2.2, "CUBIC", "EASE_OUT"), (q + 14, 0.0)], 2)
    n = palavra("4,8", am, 2.5, .2)
    n.children[0].location.z = .24 * n.children[0].scale.x
    q = m("nota")
    cai(n, q, 6.5, 0.0, 9, .12)
    esconde(n, ate=q - 9)
    for e in [o for o in bpy.data.objects if o.name.startswith("e") and o.type == "EMPTY"]:
        b = e.location.z
        anima(e, "location", [(q - 9, 1.15, "BACK", "EASE_OUT", 1.3), (q + 1, 2.35)], 2)
    luz_texto(0, 1.2)
    fx = area("faixa", (-6, -9, 2.6), (0, -.3, 1.2), .6, 420, tam_y=4)
    anima(fx, "location", [(q, -7.0, "SINE", "EASE_IN_OUT"), (N, 7.0)], 0)
    cam, alvo = camera((0, -19, 1.9), (0, 0, 1.25), 72)
    anima(cam, "location", [(1, -18.4, "SINE", "EASE_OUT"), (N, -17.8)], 1)
    treme(alvo, q, 1.25, .07)


def desconto():
    """10% em amarelo cai no primeiro pedido."""
    padrao()
    palco_escuro(0.2)
    n = palavra("10%", amarelo(), 3.6, .24)
    q = m("dez")
    cai(n, q, 6.5, 0.0, 9, .14)
    esconde(n, ate=q - 9)
    anima(n, "rotation_euler", [(q, .28, "SINE", "EASE_OUT"), (N, -.12)], 2)
    luz_texto(0, .9)
    fx = area("faixa", (-6, -9, 2.6), (0, -.3, .8), .6, 420, tam_y=4)
    anima(fx, "location", [(q, -7.0, "SINE", "EASE_IN_OUT"), (N, 7.0)], 0)
    cam, alvo = camera((0, -19, 1.7), (0, 0, .9), 72)
    anima(cam, "location", [(1, -19.0, "SINE", "EASE_OUT"), (N, -18.0)], 1)
    treme(alvo, q, .9, .09)


def fecho():
    """Sexta de novo: o bumerangue volta e bate no calendário."""
    palco_claro()
    c = calendario()
    c.scale = (.86,) * 3
    anima(c, "scale", [(1, (.7,) * 3, "BACK", "EASE_OUT", 1.5), (9, (.86,) * 3)])
    q = m("novo")
    g = peca_bumerangue()
    g.scale = (.72,) * 3
    D = math.pi / 2
    e = voo(g, [(1, (-3.2, 26, 6.0), D - .6), (round(q * .55), (2.8, 18, 5.0), D - .6), (q, (.55, -1.0, 1.55), D - .25), (q + 6, (.75, -1.35, .62), .5), (q + 10, (.8, -1.45, .09), 0), (N + 2, (.8, -1.45, .09), 0)], 5)
    esconde(e, ate=2)
    giro = curva(g)[0]
    giro.keyframe_points[-1].co = (q + 14, 5 * 2 * math.pi + .35)
    anima(c, "rotation_euler", [(q, 0.0, "SINE", "EASE_OUT"), (q + 4, -.16, "SINE", "EASE_IN_OUT"), (q + 9, .07, "SINE", "EASE_IN_OUT"), (q + 14, 0.0)], 0)
    k = m("conversa")
    anima(c, "rotation_euler", [(k - 2, 0.0, "SINE", "EASE_IN_OUT"), (k + 3, .09, "SINE", "EASE_IN_OUT"), (k + 7, -.06, "SINE", "EASE_IN_OUT"), (k + 11, 0.0)], 1)
    luz_clara(1.0, 1.1)
    cam, alvo = camera((0, -20, 3.6), (0, 0, 1.25), 72)
    anima(cam, "location", [(1, -19.6, "SINE", "EASE_OUT"), (N, -20.6)], 1)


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
