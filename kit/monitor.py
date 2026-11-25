"""monitor.py — escuta rt/lowstate por alguns segundos e resume a saúde do robô.

  python3 kit/monitor.py --s 5

Conta as amostras e a taxa, a maior inclinaçêo do tronco, a junta com mais torque estimado e a temperatura
dos motores. O simulador nêo preenche temperatura (o campo motor_state[i].temperature vem 0): o monitor
diz "sem dado" em vez de inventar um número. Bateria nêo vem no LowState_ do G1 (BmsState_ existe no IDL
unitree_hg; o tópico dele nêo é conferido neste kit).
"""
import argparse
import time

import op

ap = argparse.ArgumentParser()
ap.add_argument("--s", type=float, default=5, help="segundos de escuta")
ap.add_argument("--faixa", type=float, nargs=2, default=[150, 250], help="taxa aceitável em Hz")
a = ap.parse_args()

op.checar_bancada()
op.iniciar_dds()
e = op.Estado()
e.esperar()
n0, incl, tau, temp = e.n, 0.0, [0.0] * op.N, 0
t0 = time.monotonic()
while time.monotonic() - t0 < a.s:
    s = e.ultima
    incl = max(incl, op.inclinacao(s.imu_state.quaternion))
    for i in range(op.N):
        tau[i] = max(tau[i], abs(s.motor_state[i].tau_est))
        temp = max(temp, max(s.motor_state[i].temperature))
    time.sleep(0.01)
amostras = e.n - n0
taxa = amostras / a.s
j = max(range(op.N), key=lambda i: tau[i])
ok = a.faixa[0] <= taxa <= a.faixa[1]
print(f"amostras em {a.s:g} s: ≈ {round(amostras, -2):.0f} · taxa ≈ {round(taxa, -1):.0f} Hz")
print(f"taxa dentro de {a.faixa[0]:g}–{a.faixa[1]:g} Hz: {'sim' if ok else 'NêO'}")
print(f"inclinaçêo máx. do tronco: {incl:.0f}°")
print(f"maior torque estimado: {tau[j]:.0f} N·m ({op.JUNTAS[j]})" if tau[j] >= 0.5
      else "maior torque estimado: 0 N·m (sem comando: motores soltos)")
print("temperatura máx. dos motores:", f"{temp} °C" if temp else "sem dado (o simulador manda 0)")
op.sair(0 if ok else 1)
