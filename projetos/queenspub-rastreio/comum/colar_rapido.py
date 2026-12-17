import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import colar
# narração dinâmica (revisão de 09/11/2026): pausas acima de 0,3 s viram 0,18 s
colar.MAX_GAP, colar.GAP_FRASE = 0.30, 0.18
colar.main(".", sys.argv[1])
