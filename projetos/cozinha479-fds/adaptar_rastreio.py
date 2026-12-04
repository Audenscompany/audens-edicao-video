"""Adapta o build.py do dans-rastreio (copiado em cozinha479-rastreio) para a Cozinha 479. Roda uma vez."""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "cozinha479-rastreio", "build.py")
s = open(P, encoding="utf-8").read()


def troca(a, b):
    global s
    assert a in s, a[:60]
    s = s.replace(a, b)


b = s.index('"""', 3) + 3
s = '''"""Cozinha 479 | Xis Artesanal (Tramandaí, RS): anúncio de fim de semana, sem a promoção. Estilo 17 "Rastreio do pedido"
(modelo dans-rastreio v6): POV de quem pede, o rastreio no topo acende uma etapa por vez (Confirmado, Na chapa, Montando,
A caminho, Entregue) enquanto o vídeo mostra aquela etapa. Elementos direto sobre o vídeo (sem fundo), cor do logo (#e2652c).
Sem preço, fecha com dias e horário + card do Instagram (bib. 01). Voz ElevenLabs Malu (fhtZMBwha5du5OxuvexO), eleven_v3,
1 geração com sobra "[pause] Beijo!" cortada, colada (comum/colar_junto.py). Takes em ../cozinha479/takes, sem zoom.
Uso: python build.py [base]"""''' + s[b:]
troca('TAKES = os.path.join(HERE, "takes")', 'TAKES = os.path.join(HERE, "..", "cozinha479", "takes")')
troca('''def w(i):
    return W[i]["s"]
''', '''def w(i):
    return W[i]["s"]


def t(palavra, n=1):
    """Índice da n-ésima ocorrência da palavra (sem pontuação) na narração."""
    k = 0
    for i, x in enumerate(W):
        if x["w"].strip(".,!?:").lower() == palavra.lower():
            k += 1
            if k == n:
                return i
    raise KeyError(palavra)
''')
a = s.index("# (take, início no take")
b = s.index("CUTS = ")
s = s[:a] + '''# (take, início no take, índice da palavra do corte). Take como foi gravado: sem zoom.
SHOTS = [
    ("T25", 2.0, 0),                  # "Sábado em casa? Olha o que acontece": xis frango em pé
    ("T24", 0.5, t("quando")),        # "quando você pede na Cozinha 479": xis com o pão marcado da chapa
    ("T22", 0.3, t("pedido")),        # "Pedido confirmado": a chapa com o ovo
    ("T23", 0.4, t("recheio")),       # "e o recheio já vai direto pra chapa": iscas na chapa
    ("T22", 4.0, t("junto")),         # "junto com o ovo": ovo na chapa
    ("T24", 3.4, t("pão")),           # "Pão doce tostado": pão com a marca da chapa
    ("T25", 0.3, t("alface")),        # "alface, maionese caseira": alface e iscas
    ("T25", 5.0, t("fecha")),         # "e fecha o xis": o xis fechado
    ("T00", 76.0, t("embala")),       # "Embala bem quentinho": o xis embrulhado saindo da sacola
    ("T00", 0.6, t("sai")),           # "e sai pra entrega": a sacola fechada na mesa
    ("T00", 8.0, t("quando", 2)),     # "Quando você vê, chegou!": abre a sacola "VOCÊ PEDIU, CHEGOU!"
    ("T00", 84.0, t("abre")),         # "Abre o papel": desembrulha no prato
    ("T00", 111.4, t("recheado")),    # "e é xis gaúcho recheado até a borda": o xis aberto pra câmera
    ("T11", 61.0, t("todo")),         # "Todo dia, das onze às três...": o dono com o xis na mão
    ("T10", 18.0, t("pede")),         # "Pede pelo link!": o dono comendo + card do Instagram
]
''' + s[b:]
troca("    for i, (take, ss, _, z0, z1) in enumerate(SHOTS):", "    for i, (take, ss, _) in enumerate(SHOTS):")
a = s.index('        z = f"{min(z0, z1)}"')
b = s.index('        o = os.path.join(foot, f"shot_{i:02d}.mp4")')
s = s[:a] + '        vf = "tpad=stop_mode=clone:stop_duration=6,fps=30,setsar=1,format=yuv420p"   # take como foi gravado: sem zoom, sem filtro\n' + s[b:]
a = s.index("# legenda: (palavra")
b = s.index("legs = []")
s = s[:a] + '''# legenda: (palavra de entrada, texto). Fica até a próxima entrada; None esconde.
LEG = [(0, "sábado em casa?"), (t("olha"), "olha o que acontece"), (t("quando"), "quando você pede"), (t("na"), "na <b>Cozinha 479</b>"),
       (t("pedido"), "pedido confirmado"), (t("recheio"), "o recheio vai direto"), (t("pra"), "pra <b>chapa</b>"), (t("junto"), "junto com o ovo"),
       (t("pão"), "pão doce tostado"), (t("alface"), "alface, maionese caseira"), (t("fecha"), "e fecha o xis"),
       (t("embala"), "embala bem quentinho"), (t("sai"), "e sai pra entrega"), (t("quando", 2), "quando você vê..."), (t("chegou"), "<b>chegou!</b>"),
       (t("abre"), "abre o papel"), (t("xis", 2), "xis gaúcho"), (t("recheado"), "recheado até a <b>borda</b>"),
       (t("todo"), None), (t("pede"), "pede pelo link!")]
''' + s[b:]
troca('''for k, (i, txt) in enumerate(LEG):
    fim''', '''for k, (i, txt) in enumerate(LEG):
    if txt is None:
        continue
    fim''')
a = s.index("ETAPAS = [")
b = s.index("T_ETAPA = ")
s = s[:a] + '''ETAPAS = [("ok", "Confirmado", "Pedido confirmado", t("pedido")), ("fogo", "Na chapa", "Seu xis está na chapa", t("chapa")),
          ("burger", "Montando", "Montando seu xis", t("pão")), ("moto", "A caminho", "Saiu pra entrega", t("sai")),
          ("casa", "Entregue", "Pedido entregue!", t("chegou"))]
''' + s[b:]
troca("IG = w(58)", 'IG = w(t("pede"))\nHORA = w(t("todo"))')
troca("<div class=\"nm\"><div>Dan's Burger</div><small>1x Cheese Salad · delivery</small></div>",
      '<div class="nm"><div>Cozinha 479</div><small>Xis Artesanal · delivery</small></div>')
troca("""       '        <div class="bib-ig-row">""",
      """       '        <div id="hora"><div class="d">todo dia</div><div class="h">11H ÀS 15H · 18H ÀS 23H59</div></div>',
       '        <div class="bib-ig-row">""")
s = s.replace('src="assets/img/logo.png"', 'src="assets/img/perfil.jpg"')
troca("@dansburgerpira", "@cozinha479xisartesanais")
s = s.replace("#ffcf1f", "#e2652c")
troca("      .bib-ig-row {", """      #hora { position: absolute; left: 0; right: 0; top: 1180px; text-align: center; z-index: 4; text-shadow: 0 4px 18px rgba(0,0,0,.75); }
      #hora .d { font-family: "Instrument Serif", serif; font-style: italic; font-size: 110px; line-height: 1; color: #f6e7c8; opacity: 0; }
      #hora .h { font-family: "Inter", sans-serif; font-weight: 800; font-size: 56px; color: #fff; letter-spacing: 0.02em; margin-top: 10px; opacity: 0; }
      .bib-ig-row {""")
troca("""js += [
    f'tl.fromTo(".bib-ig\"""", """js += [
    f'tl.fromTo("#hora .d", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "expo.out", immediateRender: false }}, {HORA - 0.04:.3f});',
    f'tl.fromTo("#hora .h", {{ opacity: 0, y: 18 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "expo.out", immediateRender: false }}, {w(t("onze")) - 0.04:.3f});',
    f'tl.fromTo(".bib-ig\"""")
troca("""("Inter", "Inter-ExtraBold.ttf", 800)])""", """("Inter", "Inter-ExtraBold.ttf", 800)])
FONTES += '@font-face { font-family: "Instrument Serif"; src: url("assets/fonts/InstrumentSerif-Italic.ttf"); font-weight: 400; font-style: italic; }\\n      '""")
open(P, "w", encoding="utf-8").write(s)
print("ok")
