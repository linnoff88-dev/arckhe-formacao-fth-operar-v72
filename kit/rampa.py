"""rampa.py — comando de baixo nível com as três proteções: limite, rampa e watchdog.

  python3 kit/rampa.py               # rampa de 3 s até a pose de trabalho, segura, a "política" trava, watchdog amortece
  python3 kit/rampa.py --sem-rampa   # o erro comum: manda a pose-alvo de uma vez (degrau)

Duas threads, como num controlador de robô:
  - "política" (50 Hz): calcula o alvo de cada junta e carimba a hora;
  - "envio" (500 Hz, a cada 2 ms): manda rt/lowcmd com o alvo recortado nos limites do MJCF; se o carimbo
    da política ficar velho (mais de 100 ms), troca para amortecimento (kp = 0, kd = 2) e nêo volta sozinho.
O G1 está suspenso no elástico do simulador (kit/sim.py --suspenso), como num pórtico.
"""
import argparse
import threading
import time

import op

ap = argparse.ArgumentParser()
ap.add_argument("--rampa", type=float, default=3.0, help="duraçêo da rampa em s")
ap.add_argument("--sem-rampa", action="store_true", help="degrau: alvo final desde o 1º comando")
ap.add_argument("--trava-em", type=float, default=4.5, help="instante (s) em que a política para de responder")
ap.add_argument("--fim", type=float, default=6.0, help="duraçêo total em s")
a = ap.parse_args()

op.checar_bancada()
import mujoco  # noqa: E402

from unitree_sdk2py.utils.crc import CRC  # noqa: E402

modelo = mujoco.MjModel.from_xml_path(str(op.CENA))
lim = [tuple(modelo.joint(j + "_joint").range) for j in op.JUNTAS]
tau_max = [float(modelo.actuator(j).ctrlrange[1]) for j in op.JUNTAS]
MARGEM, IDADE_MAX, KD_AMORTECER = 0.05, 0.100, 2.0

op.iniciar_dds()
e = op.Estado()
s = e.esperar()
q0 = [s.motor_state[i].q for i in range(op.N)]
modo = s.mode_machine
pedida = [op.POSE.get(j, 0.0) for j in op.JUNTAS]
alvo_final = [min(max(p, lo + MARGEM), hi - MARGEM) for p, (lo, hi) in zip(pedida, lim)]  # recorta nos limites
fora = sum(1 for p, q in zip(pedida, alvo_final) if p != q)
print(f"estado recebido: {op.N} juntas · pose inicial lida · mode_machine = {modo}")
print(f"limites: {op.N - fora}/{op.N} alvos já dentro da faixa do MJCF (margem {MARGEM} rad), {fora} recortados")

comp = {"alvo": list(q0), "carimbo": time.monotonic()}
inicio = time.monotonic()
parar = threading.Event()


def politica():
    while not parar.is_set():
        t = time.monotonic() - inicio
        if t < a.trava_em:  # depois disso a "política" trava: nêo calcula nem carimba mais
            r = 1.0 if a.sem_rampa else min(t / a.rampa, 1.0)
            comp["alvo"] = [(1 - r) * q0[i] + r * alvo_final[i] for i in range(op.N)]
            comp["carimbo"] = time.monotonic()
        time.sleep(0.02)


pub, crc, cmd = op.publicador(), CRC(), op.comando_vazio()
threading.Thread(target=politica, daemon=True).start()
amortecendo, pico = False, [0.0] * op.N
while time.monotonic() - inicio < a.fim:
    t_ciclo = time.monotonic()
    s = e.ultima
    idade = t_ciclo - comp["carimbo"]
    if not amortecendo and idade > IDADE_MAX:
        amortecendo = True
        print(f"política sem resposta desde t = {a.trava_em:.1f} s")
        print(f"watchdog: comando velho há mais de {IDADE_MAX * 1000:.0f} ms → amortecimento ativado (kp=0, kd={KD_AMORTECER:g})")
    cmd.mode_pr, cmd.mode_machine = 0, modo
    for i in range(op.N):
        m_ = cmd.motor_cmd[i]
        m_.mode, m_.dq, m_.tau = 1, 0.0, 0.0
        if amortecendo:
            m_.q, m_.kp, m_.kd = 0.0, 0.0, KD_AMORTECER
        else:
            m_.q, m_.kp, m_.kd = comp["alvo"][i], op.KP[i], op.KD[i]
            pedido = op.KP[i] * (m_.q - s.motor_state[i].q) - op.KD[i] * s.motor_state[i].dq
            pico[i] = max(pico[i], abs(pedido))
    cmd.crc = crc.Crc(cmd)
    pub.Write(cmd)
    time.sleep(max(0.0, 0.002 - (time.monotonic() - t_ciclo)))
parar.set()
j = max(range(op.N), key=lambda i: (round(pico[i] / tau_max[i] * 100, -1), -i))  # empate: a de menor índice
acima = sum(1 for i in range(op.N) if pico[i] > tau_max[i])
uso = pico[j] / tau_max[j] * 100
modo_txt = "degrau" if a.sem_rampa else f"rampa de {a.rampa:g} s"
if uso < 50:
    print(f"{modo_txt} · todas as juntas pediram menos de 50 % do torque máximo")
else:
    print(f"{modo_txt} · junta mais perto do limite: {op.JUNTAS[j]} "
          f"({pico[j]:.0f} de {tau_max[j]:.0f} N·m, ≈ {round(uso, -1):.0f} %)")
print(f"juntas que pediram acima do limite: {acima}")
print(f"ciclo de envio: 2 ms · watchdog: {'amortecimento ativado' if amortecendo else 'nêo disparou'}")
op.sair(0 if (amortecendo and acima == 0) else 1)
