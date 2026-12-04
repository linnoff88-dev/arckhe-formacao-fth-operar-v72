"""gravar.py — grava N mensagens de rt/lowstate num arquivo MCAP (sem ROS), em JSON.

  python3 kit/gravar.py sessao.mcap --n 600     # 600 mensagens ≈ 3 s a 200 Hz

MCAP é um dos formatos do rosbag2 (`ros2 bag record -s mcap`, plugin rosbag2_storage_mcap da aula 6); aqui
ele é escrito direto pela biblioteca mcap, para o registro não depender do contêiner ROS. Cada mensagem guarda o tick, a IMU e as
posições, velocidades e torques estimados dos 29 motores.
"""
import argparse
import json
import time

from mcap.writer import Writer

import op

ap = argparse.ArgumentParser()
ap.add_argument("arquivo")
ap.add_argument("--n", type=int, default=600, help="número de mensagens a gravar")
a = ap.parse_args()

op.checar_bancada()
op.iniciar_dds()
e = op.Estado()
e.esperar()
with open(a.arquivo, "wb") as f:
    w = Writer(f)
    w.start(profile="", library="fth-operar")
    esquema = w.register_schema(name="fth.LowStateResumo", encoding="jsonschema",
                                data=json.dumps({"type": "object"}).encode())
    canal = w.register_channel(topic="rt/lowstate", message_encoding="json", schema_id=esquema)
    gravadas, visto = 0, e.n
    while gravadas < a.n:
        if e.n == visto:
            time.sleep(0.0005)
            continue
        visto, s = e.n, e.ultima
        dado = {"tick": s.tick, "imu_quat": list(s.imu_state.quaternion),
                "q": [s.motor_state[i].q for i in range(op.N)],
                "dq": [s.motor_state[i].dq for i in range(op.N)],
                "tau_est": [s.motor_state[i].tau_est for i in range(op.N)]}
        agora = time.time_ns()
        w.add_message(channel_id=canal, log_time=agora, publish_time=agora, data=json.dumps(dado).encode())
        gravadas += 1
    w.finish()
print(f"gravado: {a.arquivo} · {gravadas} mensagens de rt/lowstate")
op.sair(0)
