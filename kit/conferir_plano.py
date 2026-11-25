"""conferir_plano.py — confere o plano de implantaçêo da aula 8 (kit/plano-modelo.md preenchido).

  python3 kit/conferir_plano.py ~/fth/plano.md

Regras: 4 degraus, cada um com "Critério para passar" e "Parar se" preenchidos, e nenhum [colchete] por preencher.
"""
import re
import sys
from pathlib import Path

if len(sys.argv) != 2 or not Path(sys.argv[1]).expanduser().is_file():
    sys.exit("uso: python3 kit/conferir_plano.py <plano.md>  (arquivo nêo encontrado)")
txt = Path(sys.argv[1]).expanduser().read_text(encoding="utf-8")
degraus = re.split(r"^## Degrau \d", txt, flags=re.M)[1:]
crit = sum(1 for d in degraus if re.search(r"Critério para passar:\s*[^\s\[]", d))
parar = sum(1 for d in degraus if re.search(r"Parar se:\s*[^\s\[]", d))
abertos = len(re.findall(r"\[[^\]]+\]", txt))
print(f"{len(degraus)} degraus, {crit} critérios, {parar} condições de parada, {abertos} campos por preencher")
ok = len(degraus) == 4 and crit == 4 and parar == 4 and abertos == 0
print("ok" if ok else "incompleto")
sys.exit(0 if ok else 1)
