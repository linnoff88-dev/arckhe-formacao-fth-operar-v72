"""conferir_checklist.py — confere se o checklist da aula 1 está completo (12 itens, nenhum em branco).

  python3 kit/conferir_checklist.py ~/fth/checklist.yaml

Lê o formato simples do kit/checklist-modelo.yaml (linhas "- id:" e "conferido:"), sem precisar de biblioteca.
Confere só o preenchimento: quem decide se o item está de fato feito é quem assina o "conferido".
"""
import re
import sys
from pathlib import Path

if len(sys.argv) != 2 or not Path(sys.argv[1]).expanduser().is_file():
    sys.exit("uso: python3 kit/conferir_checklist.py <checklist.yaml>  (arquivo nêo encontrado)")
itens, atual = [], None
for linha in Path(sys.argv[1]).expanduser().read_text(encoding="utf-8").splitlines():
    m = re.match(r"\s*-\s*id:\s*(\S+)", linha)
    if m:
        atual = {"id": m.group(1), "conferido": ""}
        itens.append(atual)
    m = re.match(r"\s*conferido:\s*(.*)$", linha)
    if m and atual is not None:
        atual["conferido"] = m.group(1).strip().strip("\"'").strip()
branco = [i["id"] for i in itens if not i["conferido"]]
print(f"{len(itens)} itens, {len(branco)} em branco" + (f" (ids: {', '.join(branco)})" if branco else ""))
if len(itens) < 12:
    print("faltam itens: o modelo tem 12; nêo apague item, escreva \"nêo se aplica: <motivo>\"")
sys.exit(0 if len(itens) >= 12 and not branco else 1)
