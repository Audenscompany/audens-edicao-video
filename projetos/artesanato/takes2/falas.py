import json, sys
n, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
for s in json.load(open(f"transcricoes/C_IMG_{n}.json", encoding="utf-8")):
    for w, s0, e0, p in s["w"]:
        if a <= s0 <= b: print(f"{w.strip()}@{s0:.2f}-{e0:.2f}", end=" ")
print()
