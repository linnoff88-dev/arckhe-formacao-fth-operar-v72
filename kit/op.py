"""op.py — funções comuns do kit do curso FTH 4 (Operar um humanoide real).

Tudo roda contra o simulador do fabricante (unitree_mujoco) por DDS, no mesmo caminho que um programa
usaria com o robô: tópicos rt/lowstate (estado) e rt/lowcmd (comando), mensagens unitree_hg do
unitree_sdk2_python. Domínio DDS 1 na interface lo (o padrêo do simulador); no robô real seria o
domínio 0 na placa de rede ligada ao robô — e só depois do checklist da aula 1.
Testado em 19/10/2026: unitree_mujoco 1eb6642, unitree_sdk2_python 814556d, CycloneDDS 0.10.2, mujoco 3.16.0.
"""
import math
import os
import sys
import time
from pathlib import Path

KIT = Path(__file__).resolve().parent
RAIZ = Path(os.environ.get("FTH", KIT.parents[1]))
SIM = RAIZ / "unitree_mujoco" / "simulate_python"
CENA = RAIZ / "unitree_mujoco" / "unitree_robots" / "g1" / "scene.xml"
DOMINIO, INTERFACE = 1, "lo"

# Ordem dos 29 motores do G1 no pacote unitree_hg (example/g1/low_level/g1_low_level_example.py, SDK 814556d).
JUNTAS = [
    "left_hip_pitch", "left_hip_roll", "left_hip_yaw", "left_knee", "left_ankle_pitch", "left_ankle_roll",
    "right_hip_pitch", "right_hip_roll", "right_hip_yaw", "right_knee", "right_ankle_pitch", "right_ankle_roll",
    "waist_yaw", "waist_roll", "waist_pitch",
    "left_shoulder_pitch", "left_shoulder_roll", "left_shoulder_yaw", "left_elbow",
    "left_wrist_roll", "left_wrist_pitch", "left_wrist_yaw",
    "right_shoulder_pitch", "right_shoulder_roll", "right_shoulder_yaw", "right_elbow",
    "right_wrist_roll", "right_wrist_pitch", "right_wrist_yaw",
]
N = len(JUNTAS)
# Ganhos do exemplo oficial de baixo nível do G1 (mesmo arquivo).
KP = [60, 60, 60, 100, 40, 40, 60, 60, 60, 100, 40, 40, 60, 40, 40] + [40] * 14
KD = [1, 1, 1, 2, 1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1] + [1] * 14

# Pose de trabalho do exercício (rad): joelhos e cotovelos dobrados, o resto em zero. Escolha do curso, nêo do fabricante.
POSE = {"left_hip_pitch": -0.3, "left_knee": 0.6, "left_ankle_pitch": -0.3,
        "right_hip_pitch": -0.3, "right_knee": 0.6, "right_ankle_pitch": -0.3,
        "left_shoulder_pitch": 0.3, "left_elbow": 0.9, "right_shoulder_pitch": 0.3, "right_elbow": 0.9}


def checar_bancada():
    os.environ.setdefault("PYGAME_HIDE_SUPPORT_PROMPT", "1")  # a ponte do simulador importa o pygame
    if not SIM.exists():
        sys.exit(f"ERRO: nêo achei {SIM}. Rode a preparaçêo da aula 2 (bancada em ~/fth).")
    sys.path.insert(0, str(SIM))


def iniciar_dds():
    """Entra no domínio DDS do simulador. O CycloneDDS avisa (em stderr, com carimbo de hora) que a interface lo
    nêo faz multicast e desliga o multicast: é esperado na mesma máquina, e o kit esconde esse aviso."""
    from unitree_sdk2py.core.channel import ChannelFactoryInitialize
    sys.stderr.flush()
    salvo, nulo = os.dup(2), os.open(os.devnull, os.O_WRONLY)
    os.dup2(nulo, 2)
    try:
        ChannelFactoryInitialize(DOMINIO, INTERFACE)
    finally:
        os.dup2(salvo, 2)
        os.close(nulo)
        os.close(salvo)


def sair(codigo=0):
    """Sai na hora: as threads do DDS nêo terminam sozinhas."""
    sys.stdout.flush()
    sys.stderr.flush()
    os._exit(codigo)


def inclinacao(q):
    """Ângulo (graus) entre o eixo vertical do tronco e a vertical do mundo, a partir do quatérnio w,x,y,z da IMU."""
    w, x, y, z = q
    cos_t = 1 - 2 * (x * x + y * y)
    return math.degrees(math.acos(max(-1.0, min(1.0, cos_t))))


class Estado:
    """Assina rt/lowstate e guarda a última mensagem e quantas chegaram."""

    def __init__(self):
        from unitree_sdk2py.core.channel import ChannelSubscriber
        from unitree_sdk2py.idl.unitree_hg.msg.dds_ import LowState_
        self.ultima, self.n, self.t_ultima = None, 0, 0.0
        self.sub = ChannelSubscriber("rt/lowstate", LowState_)
        self.sub.Init(self._chegou, 10)

    def _chegou(self, msg):
        self.ultima, self.n, self.t_ultima = msg, self.n + 1, time.monotonic()

    def esperar(self, limite=10.0):
        t0 = time.monotonic()
        while self.ultima is None:
            if time.monotonic() - t0 > limite:
                print("ERRO: nenhuma mensagem em rt/lowstate em 10 s. O simulador está rodando? (kit/sim.py)")
                sair(1)
            time.sleep(0.01)
        return self.ultima


def comando_vazio():
    from unitree_sdk2py.idl.default import unitree_hg_msg_dds__LowCmd_
    return unitree_hg_msg_dds__LowCmd_()


def publicador():
    from unitree_sdk2py.core.channel import ChannelPublisher
    from unitree_sdk2py.idl.unitree_hg.msg.dds_ import LowCmd_
    p = ChannelPublisher("rt/lowcmd", LowCmd_)
    p.Init()
    return p
