"""Mostra as palavras de um take num intervalo, com tempos. Uso: python palavras.py IMG_0102 530 552"""
import json, sys
tk, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
d = json.load(open(f"transcricoes/{tk}.json", encoding="utf-8"))
print(" ".join(f"{w['w'].strip()}[{w['s']:.2f}-{w['e']:.2f}]" for s in d for w in s["words"] if a <= w["s"] <= b))
