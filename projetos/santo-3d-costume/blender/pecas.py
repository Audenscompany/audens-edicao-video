"""Peças 3D do Santo Burger para o Blender 5.3 (EEVEE): hambúrguer Salada, batata, caixa, pedestal, pedra, balança.
Unidade: 1 = raio do pão. Cada função devolve um Empty pai, para animar a peça inteira."""
import math
import random
import bpy
import bmesh
from mathutils import Vector, noise

AMARELO = (1.0, 0.50, 0.03)


def limpar():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def mat(nome, cor, rug=0.5, metal=0.0, sss=0.0, bump=0.0, escala=8.0, cor2=None, coat=0.0, emis=0.0, contraste=(0.35, 0.65), detalhe=8):
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*cor, 1)
    b.inputs["Roughness"].default_value = rug
    b.inputs["Metallic"].default_value = metal
    b.inputs["Coat Weight"].default_value = coat
    b.inputs["Coat Roughness"].default_value = 0.15
    if sss:
        b.inputs["Subsurface Weight"].default_value = sss
        b.inputs["Subsurface Radius"].default_value = (0.3, 0.15, 0.08)
        b.inputs["Subsurface Scale"].default_value = 0.15
    if emis:
        b.inputs["Emission Color"].default_value = (*cor, 1)
        b.inputs["Emission Strength"].default_value = emis
    if bump or cor2:
        tc = nt.nodes.new("ShaderNodeTexCoord")
        n = nt.nodes.new("ShaderNodeTexNoise")
        n.inputs["Scale"].default_value = escala
        n.inputs["Detail"].default_value = detalhe
        n.inputs["Roughness"].default_value = 0.62
        nt.links.new(tc.outputs["Object"], n.inputs["Vector"])
        if bump:
            bp = nt.nodes.new("ShaderNodeBump")
            bp.inputs["Strength"].default_value = bump
            bp.inputs["Distance"].default_value = 0.06
            nt.links.new(n.outputs["Fac"], bp.inputs["Height"])
            nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
        if cor2:
            r = nt.nodes.new("ShaderNodeValToRGB")
            r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = contraste
            r.color_ramp.elements[0].color = (*cor, 1)
            r.color_ramp.elements[1].color = (*cor2, 1)
            nt.links.new(n.outputs["Fac"], r.inputs["Fac"])
            nt.links.new(r.outputs["Color"], b.inputs["Base Color"])
    return m


def gradiente_z(m, z0, z1, c0, c1, c2=None):
    """Pão: cor muda com a altura (miolo claro na borda de baixo, casca dourada em cima)."""
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sx = nt.nodes.new("ShaderNodeSeparateXYZ")
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = z0, z1
    n = nt.nodes.new("ShaderNodeTexNoise")
    n.inputs["Scale"].default_value = 3.5
    n.inputs["Detail"].default_value = 6
    soma = nt.nodes.new("ShaderNodeMath")
    soma.operation = "MULTIPLY_ADD"
    soma.inputs[1].default_value = 0.35
    r = nt.nodes.new("ShaderNodeValToRGB")
    r.color_ramp.elements[0].position, r.color_ramp.elements[0].color = 0.15, (*c0, 1)
    r.color_ramp.elements[1].position, r.color_ramp.elements[1].color = 0.5, (*c1, 1)
    if c2:
        e = r.color_ramp.elements.new(1.0)
        e.color = (*c2, 1)
    nt.links.new(tc.outputs["Object"], sx.inputs[0])
    nt.links.new(tc.outputs["Object"], n.inputs["Vector"])
    nt.links.new(sx.outputs["Z"], mr.inputs["Value"])
    nt.links.new(n.outputs["Fac"], soma.inputs[0])
    nt.links.new(mr.outputs["Result"], soma.inputs[2])
    nt.links.new(soma.outputs[0], r.inputs["Fac"])
    nt.links.new(r.outputs["Color"], b.inputs["Base Color"])


def objeto(nome, bm, material, pai=None, suave=True):
    me = bpy.data.meshes.new(nome)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(nome, me)
    bpy.context.collection.objects.link(o)
    me.materials.append(material)
    if suave:
        me.shade_smooth()
    if pai:
        o.parent = pai
    return o


def vazio(nome, pai=None):
    o = bpy.data.objects.new(nome, None)
    bpy.context.collection.objects.link(o)
    o.parent = pai
    return o


def torno(nome, perfil, material, pai=None, seg=128, ruido=0.0, freq=1.5, semente=0, fino=0.0):
    """Gira um perfil (r, z) em volta do eixo e deforma com ruído para não parecer plástico."""
    pts = []
    for (r0, z0), (r1, z1) in zip(perfil, perfil[1:]):
        n = max(1, int(math.hypot(r1 - r0, z1 - z0) / 0.035))
        pts += [(r0 + (r1 - r0) * i / n, z0 + (z1 - z0) * i / n) for i in range(n)]
    pts.append(perfil[-1])
    for _ in range(5):      # amacia as quinas do perfil
        pts = [pts[0]] + [((a[0] + 2 * b[0] + c[0]) / 4, (a[1] + 2 * b[1] + c[1]) / 4) for a, b, c in zip(pts, pts[1:], pts[2:])] + [pts[-1]]
    bm = bmesh.new()
    aneis = []
    for r, z in pts:
        if r < 1e-4:
            aneis.append([bm.verts.new((0, 0, z))])
        else:
            aneis.append([bm.verts.new((r * math.cos(2 * math.pi * i / seg), r * math.sin(2 * math.pi * i / seg), z)) for i in range(seg)])
    for a, b in zip(aneis, aneis[1:]):
        for i in range(seg):
            j = (i + 1) % seg
            f = [a[0], b[j], b[i]] if len(a) == 1 else ([a[i], a[j], b[0]] if len(b) == 1 else [a[i], a[j], b[j], b[i]])
            bm.faces.new(f)
    bm.normal_update()
    off = Vector((semente * 7.3, semente * 3.1, semente))
    mov = [(v, v.normal * (ruido * noise.fractal(v.co * freq + off, 1.0, 2.0, 3) + fino * noise.turbulence(v.co * freq * 5 + off, 4, False))) for v in bm.verts]
    for v, d in mov:
        v.co += d
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return objeto(nome, bm, material, pai)


def materiais(cinza=False):
    """cinza=True: mundo do concorrente, preto e branco."""
    g = lambda c: tuple([(0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2]) ** 1.5] * 3) if cinza else c
    topo = mat("pao_topo", g((0.6, 0.27, 0.07)), 0.42, sss=0.12, coat=0.22, bump=0.10, escala=34)
    gradiente_z(topo, 0.0, 0.62, g((0.95, 0.66, 0.28)), g((0.80, 0.36, 0.075)), g((0.58, 0.18, 0.026)))
    base = mat("pao_base", g((0.7, 0.35, 0.1)), 0.55, sss=0.12, bump=0.12, escala=34)
    gradiente_z(base, 0.0, 0.36, g((0.52, 0.2, 0.045)), g((0.76, 0.4, 0.12)), g((0.9, 0.63, 0.3)))
    return dict(
        topo=topo, base=base,
        miolo=mat("miolo", g((0.92, 0.72, 0.42)), 0.8, bump=0.5, escala=14, cor2=g((0.72, 0.40, 0.14))),
        carne=mat("carne", g((0.035, 0.012, 0.006)), 0.42, bump=1.0, escala=9, cor2=g((0.20, 0.075, 0.032)), coat=0.25, contraste=(0.38, 0.68)),
        queijo=mat("queijo", g((1.0, 0.55, 0.05)), 0.28, sss=0.25, coat=0.3),
        tomate=mat("tomate", g((0.72, 0.035, 0.012)), 0.22, sss=0.2, bump=0.15, escala=5, cor2=g((0.85, 0.10, 0.03)), coat=0.6),
        cebola=mat("cebola", g((0.42, 0.03, 0.17)), 0.22, sss=0.2, coat=0.5),
        cebola2=mat("cebola2", g((0.9, 0.72, 0.8)), 0.25, sss=0.3, coat=0.5),
        alface=mat("alface", g((0.16, 0.42, 0.03)), 0.35, sss=0.25, bump=0.5, escala=6, cor2=g((0.48, 0.72, 0.12)), coat=0.3),
        maionese=mat("maionese", g((0.95, 0.85, 0.58)), 0.25, sss=0.3, coat=0.4),
        batata=mat("batata", g((0.93, 0.52, 0.10)), 0.45, sss=0.15, bump=0.4, escala=10, cor2=g((0.72, 0.30, 0.035))),
    )


def queijo(m, pai, semente=0, lado=0.98):
    """Fatia quadrada que derrete: o que passa da carne escorre para baixo, com gotas."""
    bm = bmesh.new()
    n = 72
    g = [[None] * (n + 1) for _ in range(n + 1)]
    R = 0.94
    for i in range(n + 1):
        for j in range(n + 1):
            x, y = (2 * i / n - 1) * lado, (2 * j / n - 1) * lado
            r, a = math.hypot(x, y), math.atan2(y, x)
            z = 0.0
            if r > R:
                e = r - R
                gota = 1 + 0.75 * max(0, noise.noise(Vector((math.cos(a) * 3.2, math.sin(a) * 3.2, semente * 5))))
                z = -e * 1.05 * gota
                k = R + 0.09 * (1 - math.exp(-e * 9))
                x, y = x * k / r, y * k / r
            z += 0.012 * noise.noise(Vector((x * 3, y * 3, semente)))
            g[i][j] = bm.verts.new((x, y, z))
    for i in range(n):
        for j in range(n):
            bm.faces.new((g[i][j], g[i + 1][j], g[i + 1][j + 1], g[i][j + 1]))
    o = objeto("queijo", bm, m, pai)
    s = o.modifiers.new("esp", "SOLIDIFY")
    s.thickness, s.offset = 0.055, 1
    b = o.modifiers.new("sub", "SUBSURF")
    b.levels = b.render_levels = 1
    return o


def alface(m, pai, semente=0, raio=1.12):
    """Folha com borda crespa: quanto mais perto da borda, mais onda."""
    bm = bmesh.new()
    rn, sg = 26, 260
    centro = bm.verts.new((0, 0, 0))
    ant = None
    for i in range(1, rn + 1):
        u = i / rn
        anel = []
        for j in range(sg):
            a = 2 * math.pi * j / sg
            p = Vector((math.cos(a), math.sin(a), semente * 3.7))
            r = raio * u * (1 + 0.10 * u * noise.noise(p * 2.2))
            o1 = math.sin(a * 9 + 3 * noise.noise(p * 1.7)) * 0.075 * u ** 4
            o2 = math.sin(a * 23 + 5 * noise.noise(p * 2.9)) * 0.045 * u ** 7
            cai = -0.03 * max(0, u - 0.72) / 0.28 * (1 + noise.noise(p * 1.3))
            anel.append(bm.verts.new((r * math.cos(a), r * math.sin(a), o1 + o2 + cai + 0.02 * noise.noise(Vector((r * 3 * math.cos(a), r * 3 * math.sin(a), 9))))))
        for j in range(sg):
            k = (j + 1) % sg
            bm.faces.new((centro, anel[j], anel[k]) if ant is None else (ant[j], anel[j], anel[k], ant[k]))
        ant = anel
    o = objeto("alface", bm, m, pai)
    s = o.modifiers.new("esp", "SOLIDIFY")
    s.thickness = 0.022
    return o


def tomate(m, pai, n=3):
    e = vazio("tomates", pai)
    for i in range(n):
        a = 2 * math.pi * i / n + 0.5
        o = torno("tomate", [(0, 0), (0.50, 0), (0.545, 0.03), (0.545, 0.075), (0.50, 0.105), (0, 0.105)], m, e, 72, 0.012, 2, i)
        o.location = (0.50 * math.cos(a), 0.50 * math.sin(a), 0.018 * i)
        o.rotation_euler = (0.07 * math.sin(a), -0.07 * math.cos(a), a)
    return e


def cebola(m1, m2, pai, semente=1):
    e = vazio("cebolas", pai)
    random.seed(semente)
    for i, (R, x, y) in enumerate([(0.60, 0.36, -0.12), (0.50, -0.44, 0.3), (0.55, -0.34, -0.38), (0.40, 0.46, -0.42), (0.3, -0.45, -0.1)]):
        bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=0.045, major_segments=96, minor_segments=12)
        o = bpy.context.object
        o.scale = (1, 0.93, 0.8)
        o.location = (x, y, 0.03 + 0.03 * i)
        o.rotation_euler = (random.uniform(-.1, .1), random.uniform(-.1, .1), random.uniform(0, 6))
        o.data.materials.append(m1 if i % 2 == 0 else m2)
        o.data.shade_smooth()
        o.parent = e
    return e


def hamburguer(ms=None, cinza=False, nome="burger", semente=0):
    """Salada do Santo: pão, maionese, carne 160 g, queijo prato, tomate, cebola roxa, alface e pão.
    Devolve (pai, {camada: objeto}) com cada camada já na altura montada."""
    ms = ms or materiais(cinza)
    p = vazio(nome)
    c = {}
    c["base"] = torno("base", [(0, 0), (0.86, 0), (0.97, 0.06), (1.0, 0.18), (0.985, 0.30), (0.93, 0.335), (0, 0.335)], ms["base"], p, ruido=0.03, semente=semente)
    c["maionese"] = torno("maionese", [(0, 0), (0.88, 0), (0.945, 0.025), (0.90, 0.06), (0, 0.07)], ms["maionese"], p, ruido=0.07, freq=2.6, semente=semente + 1)
    c["carne"] = torno("carne", [(0, 0), (0.86, 0), (0.965, 0.07), (0.985, 0.19), (0.95, 0.31), (0.85, 0.36), (0, 0.37)], ms["carne"], p, seg=220, ruido=0.045, freq=2.4, semente=semente + 2, fino=0.05)
    c["queijo"] = queijo(ms["queijo"], p, semente)
    c["tomate"] = tomate(ms["tomate"], p)
    c["cebola"] = cebola(ms["cebola"], ms["cebola2"], p, semente + 1)
    c["alface"] = alface(ms["alface"], p, semente)
    topo = vazio("topo", p)
    torno("topo_casca", [(0.0, -0.0), (0.90, 0.0), (0.985, 0.05), (1.02, 0.17), (0.985, 0.33), (0.86, 0.49), (0.64, 0.605), (0.34, 0.665), (0, 0.68)], ms["topo"], topo, ruido=0.035, freq=1.1, semente=semente + 4)
    c["topo"] = topo
    z = dict(base=0, maionese=0.325, carne=0.355, queijo=0.735, tomate=0.79, cebola=0.94, alface=1.09, topo=1.15)
    for k, v in z.items():
        c[k].location.z = v
    return p, c, z


def fritas(ms, pai=None, n=34, semente=4, cartucho=(0.93, 0.93, 0.92)):
    """Cartucho de papel com batata palito."""
    e = vazio("fritas", pai)
    random.seed(semente)
    papel = mat("papel", cartucho, 0.65)
    bm = bmesh.new()
    a, b = [(-.55, -.3), (.55, -.3), (.55, .3), (-.55, .3)], [(-.78, -.42), (.78, -.42), (.78, .42), (-.78, .42)]
    va = [bm.verts.new((x, y, 0)) for x, y in a]
    vb = [bm.verts.new((x, y, 1.15 if y < 0 else 1.55)) for x, y in b]
    bm.faces.new(va[::-1])
    for i in range(4):
        j = (i + 1) % 4
        bm.faces.new((va[i], va[j], vb[j], vb[i]))
    o = objeto("cartucho", bm, papel, e, suave=False)
    s = o.modifiers.new("e", "SOLIDIFY")
    s.thickness = 0.03
    for i in range(n):
        bm = bmesh.new()
        bmesh.ops.create_cube(bm, size=1)
        L = random.uniform(1.15, 1.75)
        for v in bm.verts:
            v.co = Vector((v.co.x * 0.125, v.co.y * 0.125, v.co.z * L))
        bmesh.ops.bevel(bm, geom=bm.edges[:], offset=0.022, segments=2, affect="EDGES")
        f = objeto("batata", bm, ms["batata"], e)
        x, y = random.uniform(-.56, .56), random.uniform(-.24, .24)
        f.location = (x * 1.08, y, 1.12 + random.uniform(-.12, .28))
        f.rotation_euler = (random.uniform(-.14, .14) - y * 0.3, x * 0.42 + random.uniform(-.13, .13), random.uniform(0, 3))
    return e


# ---------- luz, câmera, render ----------
def area(nome, loc, alvo, tam, forca, cor=(1, 1, 1), tam_y=None):
    l = bpy.data.lights.new(nome, "AREA")
    l.size, l.energy, l.color = tam, forca, cor
    if tam_y:
        l.shape, l.size_y = "RECTANGLE", tam_y
    o = bpy.data.objects.new(nome, l)
    bpy.context.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = (Vector(alvo) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    return o


def camera(loc, alvo, lente=70, foco=None, fstop=4.0):
    c = bpy.data.cameras.new("cam")
    o = bpy.data.objects.new("cam", c)
    bpy.context.collection.objects.link(o)
    a = vazio("alvo")
    a.location = alvo
    o.location = loc
    k = o.constraints.new("TRACK_TO")
    k.target, k.track_axis, k.up_axis = a, "TRACK_NEGATIVE_Z", "UP_Y"
    c.lens, c.sensor_fit, c.sensor_height = lente, "VERTICAL", 36
    if foco:
        c.dof.use_dof, c.dof.focus_object, c.dof.aperture_fstop = True, foco, fstop
    bpy.context.scene.camera = o
    return o, a


def mundo(cor, forca=1.0):
    w = bpy.data.worlds.new("m")
    bpy.context.scene.world = w
    w.use_nodes = True
    f = w.node_tree.nodes["Background"]
    f.inputs[0].default_value, f.inputs[1].default_value = (*cor, 1), forca


def chao(cor, rug=0.5, tam=200):
    """Chão com curva no fundo (ciclorama): não aparece linha de horizonte."""
    bm = bmesh.new()
    perfil = [(-tam, 0), (14, 0)] + [(14 + 20 * math.sin(a * math.pi / 32), 20 - 20 * math.cos(a * math.pi / 32)) for a in range(1, 17)] + [(34, tam)]
    ant = None
    for y, z in perfil:
        v = [bm.verts.new((-tam, y, z)), bm.verts.new((tam, y, z))]
        if ant:
            bm.faces.new((ant[0], ant[1], v[1], v[0]))
        ant = v
    m = mat("chao", cor, rug)
    m.node_tree.nodes["Principled BSDF"].inputs["Specular IOR Level"].default_value = 0.18 if cor[0] < 0.1 else 0.0
    return objeto("chao", bm, m)


def configurar(saida, fps=30, ini=1, fim=1, amostras=32, escala=100, borrao=True, look="AgX - Medium High Contrast"):
    s = bpy.context.scene
    s.render.engine = "BLENDER_EEVEE"
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = 1080, 1920, escala
    s.render.fps, s.frame_start, s.frame_end = fps, ini, fim
    s.eevee.taa_render_samples = amostras
    for k, v in dict(use_raytracing=True, use_shadows=True, use_gtao=True).items():
        if hasattr(s.eevee, k):
            setattr(s.eevee, k, v)
    s.render.use_motion_blur = borrao
    s.render.motion_blur_shutter = 0.45
    s.view_settings.view_transform = "AgX"
    try:
        s.view_settings.look = look
    except TypeError:
        pass
    s.render.image_settings.file_format = "PNG"
    s.render.image_settings.compression = 15
    s.render.filepath = saida
