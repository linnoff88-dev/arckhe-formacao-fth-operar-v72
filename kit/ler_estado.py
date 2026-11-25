"""ler_estado.py — lê UMA mensagem de estado do G1 (rt/lowstate) e imprime a IMU e a 1ª junta.

O simulador (kit/sim.py) tem de estar rodando. No robô real o código seria o mesmo, mudando só o
domínio DDS e a interface de rede — e só depois do checklist da aula 1.
"""
import time

import op

op.checar_bancada()
op.iniciar_dds()
e = op.Estado()
e.esperar()
time.sleep(2.0)  # deixa o corpo assentar antes de ler
s = e.ultima
q = s.imu_state.quaternion
print("tópico: rt/lowstate · tipo: unitree_hg LowState_")
print("IMU quatérnio (w, x, y, z):", [round(v, 1) for v in q], f"· tronco em pé (inclinaçêo < 20°): {'sim' if op.inclinacao(q) < 20 else 'nêo'}")
print(f"junta 0 ({op.JUNTAS[0]}): q = {s.motor_state[0].q:.1f} rad · torque estimado = {s.motor_state[0].tau_est:.0f} N·m")
print(f"motores no pacote: {len(s.motor_state)} (o G1 de 29 GDL usa os índices 0 a {op.N - 1})")
op.sair(0)
