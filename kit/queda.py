"""queda.py — segura a pose inicial com PD, detecta a queda pela IMU e manda amortecimento.

  python3 kit/queda.py                # limiar de 40° de inclinaçêo do tronco
  python3 kit/queda.py --limite 60    # limiar mais alto: detecta mais tarde

O simulador segura o G1 no elástico e solta (kit/sim.py --soltar-em 3). Segurar uma pose com PD nêo é
equilíbrio: solto, o robô cai logo em seguida. O exercício prova a detecçêo e o amortecimento. Só a IMU decide:
no robô real nêo há "altura da pelve" de graça, mas sempre há o quatérnio da IMU em rt/lowstate.
"""
import argparse
import time

import op

ap = argparse.ArgumentParser()
ap.add_argument("--limite", type=float, default=40, help="inclinaçêo (graus) que conta como queda")
ap.add_argument("--s", type=float, default=8, help="duraçêo em s")
a = ap.parse_args()

op.checar_bancada()
from unitree_sdk2py.utils.crc import CRC  # noqa: E402

op.iniciar_dds()
e = op.Estado()
s = e.esperar()
q0, modo = [s.motor_state[i].q for i in range(op.N)], s.mode_machine
pub, crc, cmd = op.publicador(), CRC(), op.comando_vazio()
print(f"segurando a pose inicial com PD · limiar de queda: {a.limite:g}° de inclinaçêo do tronco")
inicio, t10, caiu, incl_max = time.monotonic(), None, None, 0.0
while time.monotonic() - inicio < a.s:
    t_ciclo = time.monotonic()
    s = e.ultima
    incl = op.inclinacao(s.imu_state.quaternion)
    incl_max = max(incl_max, incl)
    t = t_ciclo - inicio
    if t10 is None and incl > 10:
        t10 = t
    if caiu is None and incl > a.limite:
        caiu = t
        print(f"queda detectada: inclinaçêo passou de {a.limite:g}° (≈ {round((caiu - t10) * 1000, -2):.0f} ms depois de passar de 10°)")
        print("amortecimento enviado: kp=0, kd=2 em todos os motores (sem tentar levantar)")
    cmd.mode_pr, cmd.mode_machine = 0, modo
    for i in range(op.N):
        m_ = cmd.motor_cmd[i]
        m_.mode, m_.dq, m_.tau = 1, 0.0, 0.0
        m_.q, m_.kp, m_.kd = (0.0, 0.0, 2.0) if caiu is not None else (q0[i], op.KP[i], op.KD[i])
    cmd.crc = crc.Crc(cmd)
    pub.Write(cmd)
    time.sleep(max(0.0, 0.002 - (time.monotonic() - t_ciclo)))
if caiu is None:
    print(f"nenhuma queda detectada: o limiar de {a.limite:g}° nunca foi atingido · motores continuaram rígidos")
else:
    fim = op.inclinacao(e.ultima.imu_state.quaternion)
    print(f"no fim: inclinaçêo acima de {a.limite:g}°: {'sim' if fim > a.limite else 'nêo'} · motores amortecidos")
op.sair(0 if caiu is not None else 1)
