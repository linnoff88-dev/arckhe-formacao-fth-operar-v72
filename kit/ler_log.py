"""ler_log.py — resume um arquivo MCAP: canais, mensagens, duração e (se for JSON do kit) a inclinação máxima.

  python3 kit/ler_log.py sessao.mcap
  python3 kit/ler_log.py bag_lowstate/bag_lowstate_0.mcap   # gravado com ros2 bag record (CDR): só contagem e tempo

Não precisa do simulador nem do ROS: só da biblioteca mcap.
"""
import json
import math
import sys
from pathlib import Path

from mcap.reader import make_reader

if len(sys.argv) != 2 or not Path(sys.argv[1]).is_file():
    sys.exit("uso: python3 kit/ler_log.py <arquivo.mcap>  (arquivo não encontrado)")
with open(sys.argv[1], "rb") as f:
    r = make_reader(f)
    resumo = r.get_summary()
    if resumo is None or resumo.statistics is None:
        sys.exit("ERRO: MCAP sem resumo (gravação interrompida antes de fechar o arquivo?)")
    est = resumo.statistics
    canais = resumo.channels
    print(f"arquivo: {Path(sys.argv[1]).name} · {len(canais)} canal(is)")
    for cid, c in sorted(canais.items()):
        print(f"canal {c.topic} ({c.message_encoding}): {est.channel_message_counts.get(cid, 0)} mensagens")
    dur = (est.message_end_time - est.message_start_time) / 1e9
    print(f"mensagens: {est.message_count}")
    print(f"duração: {dur:.1f} s")
    print(f"taxa média ≈ {round(est.message_count / dur, -1):.0f} Hz" if dur > 0 else "taxa média: sem dado")
    if any(c.message_encoding == "json" for c in canais.values()):
        incl = 0.0
        for _, _, msg in r.iter_messages():
            w, x, y, z = json.loads(msg.data)["imu_quat"]
            incl = max(incl, math.degrees(math.acos(max(-1.0, min(1.0, 1 - 2 * (x * x + y * y))))))
        print(f"queda no registro (inclinação acima de 40°): {'sim' if incl > 40 else 'não'}")
