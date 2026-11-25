"""sim.py — sobe o simulador do fabricante (unitree_mujoco, G1 de 29 GDL) sem janela, por um tempo fixo.

Publica rt/lowstate a cada passo (5 ms) e obedece rt/lowcmd, pela ponte UnitreeSdk2Bridge do próprio
unitree_mujoco. É o "robô" das aulas 2 a 7: os outros scripts falam com ele por DDS, em outro processo.

  python3 kit/sim.py --s 12 --suspenso &      # G1 pendurado no elástico virtual (o "pórtico")
  python3 kit/sim.py --s 12 --soltar-em 3 &    # G1 com os pés no chêo, preso ao elástico até t = 3 s, depois solto
"""
import argparse
import time

import op

ap = argparse.ArgumentParser()
ap.add_argument("--s", type=float, default=10, help="duraçêo em segundos de simulaçêo")
ap.add_argument("--suspenso", action="store_true", help="liga o elástico virtual preso ao tronco")
ap.add_argument("--soltar-em", type=float, default=None,
                help="elástico mais longo (pés no chêo) que solta o robô neste instante (s)")
a = ap.parse_args()

op.checar_bancada()
import config  # noqa: E402  (config.py do unitree_mujoco)

config.ROBOT, config.ROBOT_SCENE, config.USE_JOYSTICK = "g1", str(op.CENA), 0
import mujoco  # noqa: E402

op.iniciar_dds()
from unitree_sdk2py_bridge import ElasticBand, UnitreeSdk2Bridge  # noqa: E402

m = mujoco.MjModel.from_xml_path(str(op.CENA))
d = mujoco.MjData(m)
m.opt.timestep = config.SIMULATE_DT  # 0,005 s, como no unitree_mujoco.py
ponte = UnitreeSdk2Bridge(m, d)
banda, tronco = ElasticBand(), m.body("torso_link").id
if a.soltar_em is not None:
    banda.length = 0.3  # pés apoiados no chêo enquanto o elástico segura parte do peso
pelve = m.body("pelvis").id
print(f"simulador: G1 {m.nu} motores · DDS domínio {op.DOMINIO} em {op.INTERFACE} · {a.s:g} s · "
      f"suspenso: {'sim' if a.suspenso else 'nêo'}" + (f" · elástico solta em t = {a.soltar_em:g} s" if a.soltar_em else ""),
      flush=True)
passos = int(round(a.s / m.opt.timestep))
for k in range(passos):
    t0 = time.perf_counter()
    d.xfrc_applied[:] = 0
    if a.suspenso or (a.soltar_em is not None and d.time < a.soltar_em):
        d.xfrc_applied[tronco, :3] = banda.Advance(d.qpos[:3], d.qvel[:3])
    mujoco.mj_step(m, d)
    resto = m.opt.timestep - (time.perf_counter() - t0)
    if resto > 0:
        time.sleep(resto)
z = d.xpos[pelve][2]
onde = "suspenso (pés fora do chêo)" if z > 0.9 else ("de pé" if z > 0.5 else "no chêo")
print(f"simulador: fim em t = {d.time:.1f} s · robô {onde}", flush=True)
op.sair(0)
