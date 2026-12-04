"""Adapta o build.py da cozinha479-fome (promo) para a V1 de fim de semana (cozinha479-fds-fome). Roda uma vez."""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "cozinha479-fds-fome", "build.py")
s = open(P, encoding="utf-8").read()


def troca(a, b):
    global s
    assert a in s, a[:70]
    s = s.replace(a, b)


def entre(ini, fim, novo):
    global s
    a = s.index(ini)
    b = s.index(fim, a)
    s = s[:a] + novo + s[b:]


b = s.index('"""', 3) + 3
s = '''"""Cozinha 479 | Xis Artesanal (Tramandaí, RS): anúncio de fim de semana, SEM a promoção. Estilo 01 "fome" (biblioteca 10),
sem preço: desejo, fecha com dias e horário (bloco no topo) + card do Instagram (bib. 01).
Voz ElevenLabs Mariana (tZ2oxQJXfOrGrN7iKnta), eleven_v3, [excited], 1 geração com guarda "Valeu" cortada, colada (comum/colar_junto.py).
Takes em ../cozinha479/takes (mezz.sh, sem áudio), fotos em ../cozinha479/fotos. Vídeo sem zoom; foto com avanço suave a 4x.
Uso: python build.py [base]"""''' + s[b:]

entre("SHOTS = [", "CUTS = ", '''SHOTS = [
    ("T00", 111.2, 0),              # "Fim de semana em Tramandaí": o dono abre o xis pra câmera · FIM DE SEMANA
    ("T26", 41.5, 5),               # "pede xis gaúcho de verdade": xis aberto com luva, recheio à mostra
    ("T24", 3.4, 10),               # "Pão doce tostado": pão com a marca da chapa
    ("T22", 1.0, 13),               # "na chapa": ovo e iscas na chapa
    ("T23", 0.4, 15),               # "cento e cinquenta gramas de recheio": iscas na chapa · 150 G
    ("T22", 5.5, 21),               # "ovo, queijo": ovo na chapa
    ("F09", 0, 23, 0.0, 1.0, 1.06), # "milho, ervilha": recheio com milho e ervilha (foto)
    ("T28", 1.5, 25),               # "e maionese caseira": pote de maionese
    ("F19", 0, 28, 0.5, 1.06, 1.0), # "É hambúrguer": xis de hambúrguer empilhado (foto)
    ("T25", 2.2, 30),               # "frango": xis frango em pé
    ("F06", 0, 32, 0.0, 1.0, 1.06), # "ou calabresa": o dono segura o xis calabresa aberto (foto)
    ("T00", 95.2, 33),              # "recheado até a borda": xis aberto pra câmera · ATÉ A BORDA
    ("T27", 8.5, 37),               # "Sábado e domingo, das onze às três...": dois xis, batata e latas · bloco do horário
    ("T10", 18.0, 50),              # "na Cozinha 479": o dono comendo
    ("T26", 52.0, 55),              # "Pede pelo link!": xis cortado + card do Instagram
]
''')

entre("LEG = [", "# palavra gigante", '''LEG = [(3, "em <em>Tramandaí</em>"), (5, "pede xis"), (7, "<em>gaúcho</em> de verdade"), (10, "pão doce"), (12, "tostado na chapa"),
       (15, None), (19, "de recheio"), (21, "ovo, queijo"), (23, "milho, ervilha"), (25, "e maionese <em>caseira</em>"),
       (28, "hambúrguer"), (30, "frango"), (31, "ou calabresa"), (33, None), (50, "na <em>Cozinha 479</em>"), (55, "pede pelo link!")]
''')
entre("GIG = [", "legs = []", '''GIG = [("g1", "FIM DE<br>SEMANA", 0.0, w(5) - 0.02), ("g2", "150 G", w(15) - 0.04, w(19) - 0.02),
       ("g3", "ATÉ A<br>BORDA", w(34) - 0.04, w(37) - 0.02)]

''')
troca("""    + ['        <div id="oferta"><div class="nome">de segunda a quinta</div><div class="valor">LEVE 3<br>PAGUE 2</div>'
       '<div class="rot">XIS SALADA · FRANGO · CALABRESA</div></div>',""",
      """    + ['        <div id="oferta"><div class="nome">sábado e domingo</div><div class="valor">11H ÀS 15H<br>18H ÀS 23H59</div>'
       '<div class="rot">DELIVERY EM TRAMANDAÍ</div></div>',""")
troca("#g1 span, #g3 span { font-size: 215px; }", "#g1 span, #g3 span { font-size: 215px; }\n      #oferta .valor { font-size: 150px; }")
entre("js += [\n    f'tl.fromTo(\"#oferta .valor\"", "for at in (", """js += [
    f'tl.fromTo("#oferta .nome", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "expo.out", immediateRender: false }}, {w(37) - 0.04:.3f});',
    f'tl.fromTo("#oferta .valor", {{ opacity: 0, scale: 1.4 }}, {{ opacity: 1, scale: 1, duration: 0.24, ease: "expo.out", immediateRender: false }}, {w(40) - 0.05:.3f});',
    f'tl.fromTo("#oferta .rot", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "expo.out", immediateRender: false }}, {w(50):.3f});',
    f'tl.to("#oferta", {{ opacity: 0, duration: 0.14, ease: "power2.in" }}, {w(55) - 0.14:.3f});',
    f'tl.fromTo(".bib-ig", {{ opacity: 0, y: 30, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "expo.out", immediateRender: false }}, {w(55):.3f});',
    f'tl.fromTo(".bib-ig-ring", {{ rotation: -90 }}, {{ rotation: 0, duration: 0.8, ease: "expo.out", immediateRender: false }}, {w(55):.3f});',
]
""")
troca("for at in (CUTS[2], CUTS[8], CUTS[14]):", "for at in (CUTS[2], CUTS[8], CUTS[11]):")
troca("""SFX = [("whoosh-short.mp3", CUTS[2] - 0.1, 0.14), ("pop.mp3", GIG[0][2], 0.22), ("pop.mp3", GIG[1][2], 0.2),
       ("whoosh-short.mp3", CUTS[8] - 0.1, 0.14), ("pop.mp3", GIG[2][2], 0.2), ("whoosh-short.mp3", CUTS[14] - 0.1, 0.14),
       ("impact-bass-1.mp3", w(50) - 0.05, 0.2), ("click-soft.mp3", w(60), 0.24)]""",
      """SFX = [("impact-bass-1.mp3", 0.02, 0.18), ("whoosh-short.mp3", CUTS[2] - 0.1, 0.14), ("pop.mp3", GIG[1][2], 0.2),
       ("whoosh-short.mp3", CUTS[8] - 0.1, 0.14), ("whoosh-short.mp3", CUTS[11] - 0.1, 0.14), ("pop.mp3", GIG[2][2], 0.2),
       ("pop.mp3", w(40) - 0.05, 0.2), ("click-soft.mp3", w(55), 0.24)]""")
open(P, "w", encoding="utf-8").write(s)
print("ok")
