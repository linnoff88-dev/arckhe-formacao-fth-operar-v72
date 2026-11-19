# ATUALIZACAO — FTH 4 · Operar um humanoide real (19/10/2026)

Conferência "atualizar, não copiar": cada afirmação das fontes antigas usadas neste curso foi comparada com as pesquisas da formação e com o **código real** do fabricante, clonado e fixado num commit.

- Fontes antigas (intocadas): HG1 `5ee0596`, conteúdo de 22–25/11/2025 — `docs/tier2/02-seguranca.mdx`, `tier2/04-telemetria.mdx`, `tier2.1/seguranca-praticas.mdx`, `tier2.1/troubleshooting.mdx`, `tier3.1/introducao-sdk-g1.mdx`, `comunicacao-dds.mdx`, `estados-sensores.mdx`, `controle-baixo-nivel.mdx`, `integracao-ros2-g1.mdx`, `deploy-projetos-g1.mdx`.
- Pesquisas: `~/projetos/wifi/longrun/2026-10-19-formacao-fth-v72/PESQUISA-ESTADO-DA-ARTE.md` = **PE**; `../2026-10-19-vla-v72/PESQUISA-ECOSSISTEMA.md` = **VE**.
- Código: **SDK** = github.com/unitreerobotics/unitree_sdk2_python `814556d` (21/09/2026, `setup.py` versão 1.0.1) · **MJ** = github.com/unitreerobotics/unitree_mujoco `1eb6642` (07/09/2026) · **ROS** = github.com/unitreerobotics/unitree_ros2 `668d1ec` (02/07/2026). **Kit** = medido nesta máquina em 19/10/2026 (`kit/saidas/`).
- Legenda da 3ª coluna: **fato** (código ou fonte primária) · **relatado** (fonte secundária, dito como tal no texto) · **fora** (não entra).

## SDK, DDS e mensagens (aulas 2–4)

| fonte antiga | o que dizia | o que o curso diz agora | fonte (URL/data) |
|---|---|---|---|
| tier3.1/introducao-sdk-g1 | `pip3 install unitree_sdk2_python`, "versão 1.2.3 ou superior", `from unitree_sdk2_python import G1Robot, RobotState, ControlMode` | O módulo é **`unitree_sdk2py`**, instalado da fonte (`pip install -e`) com **`cyclonedds==0.10.2`**; em aarch64 o pip precisa da biblioteca C, compilada da tag `0.10.2` com cmake e `CYCLONEDDS_HOME`. `G1Robot`/`RobotState`/`ControlMode` não existem. **fato** | SDK `README.md`, `setup.py` (814556d) · kit `a2b-cyclonedds` |
| tier3.1/comunicacao-dds | tópico `/robot_state` (`unitree_go…RobotState_`) a 100 Hz | Tópicos **`rt/lowstate`** e **`rt/lowcmd`**, IDL **`unitree_hg`** (G1/H1-2), não `unitree_go`. No simulador o estado sai a **200 Hz** (passo de 5 ms do `config.py`), medido com `monitor.py` e `ros2 topic hz`; a taxa do robô real não está no código e não é afirmada. **fato** (nomes, taxa do sim) · **fora** (100 Hz) | SDK `example/g1/low_level/g1_low_level_example.py`; MJ `simulate_python/config.py` · kit `a3-monitor`, `a6b-topicos` |
| tier3.1/comunicacao-dds | `/joint_command`, `/motion_command`, `/emergency_stop` | Não existem. Comando de junta = `rt/lowcmd`. Parada segura real = `LocoClient.Damp()` / `ZeroTorque()` no alto nível, ou `MotorCmd_` com `kp=0` e `kd>0` (amortecimento) no baixo nível; o curso ensina amortecer, nunca cortar seco. **fato** | SDK `unitree_sdk2py/g1/loco/g1_loco_client.py`, `idl/unitree_hg/msg/dds_/_MotorCmd_.py` |
| — (ausente) | — | Os três passos do baixo nível do exemplo oficial: liberar o controle interno (`MotionSwitcherClient` → `CheckMode`/`ReleaseMode`), copiar **`mode_machine`** do primeiro `LowState_`, preencher **`crc`** com `CRC().Crc(cmd)`. O simulador Python não confere CRC e manda `mode_machine = 0`; o kit faz os três mesmo assim (menos o MotionSwitcher, que não existe no simulador). **fato** | SDK `g1_low_level_example.py`, `utils/crc.py` · kit `a4a-rampa` |
| tier3.1/controle-baixo-nivel | laço de controle a 100 Hz (`sleep(0.01)`), PID com Ki, Kp=100/Kd=5 "padrão" | Exemplo oficial: laço de **2 ms** (`control_dt_ = 0.002`), `MotorCmd_` só tem `mode, q, dq, tau, kp, kd` (sem Ki); ganhos do exemplo (pernas 60/60/60/100/40/40, cintura 60/40/40, braços 40; kd 1, joelho 2) ensinados como ponto de partida do exemplo, não "padrão do robô". Faixa PD 500 Hz–1 kHz e política ~50 Hz: **relatado** (PE Top 10). **fato** | SDK `g1_low_level_example.py` · PE §Top 10 item 3 |
| tier3.1/controle-baixo-nivel | tabela de torques 45/30/25/20/10 N·m e limites em rad | Limites de posição e de torque lidos do MJCF do próprio simulador (`ctrlrange` dos motores: quadril 88, joelho 139, tornozelo 50, pitch e yaw do punho 5 N·m no `g1_29dof.xml`). A tabela antiga sai. **fato** (MJCF) · **fora** (tabela antiga) | MJ `unitree_robots/g1/g1_29dof.xml` · kit `rampa.py` |
| tier3.1/introducao-sdk-g1 | 23 GDL com 2 de pescoço; mão de 10 GDL | 29 motores no pacote (`motor_state[35]`, índices 0–28): pernas 0–11, cintura 12–14, braços 15–28; **sem pescoço**. Mão Dex3-1 = 7 GDL (curso 3). **fato** | SDK `g1_low_level_example.py` (`G1JointIndex`); PE §1.1, §2.2 |
| tier3.1/introducao-sdk-g1 | 55 kg; Jetson Orin NX de série; bateria 15.000 mAh 48 V "4S" | ~35 kg, 1,32 m; CPU de 8 núcleos de série, Orin **opcional no EDU**; bateria 9.000 mAh, 13S, ~2 h (página oficial). **fato** | https://www.unitree.com/g1 (lido 19/10/2026) · PE §1.1, §2.3 |
| tier3.1/introducao-sdk-g1 | IP do robô 192.168.123.10, Wi-Fi "Unitree_G1_XXXX" senha `unitree123` | PC em IPv4 manual na sub-rede **192.168.123.x** (exemplo do README: 192.168.123.99) e interface **pelo nome** (`enp3s0`) no `ChannelFactoryInitialize(0, "<interface>")` ou no `CYCLONEDDS_URI`. IP do robô, SSID e senhas: **fora** | ROS `README.md`; SDK `README.md` |
| — (ausente) | — | Armadilha do domínio: simulador em **domínio 1 na interface `lo`**; exemplos do SDK no domínio **0**. Programa no domínio errado parece "robô morto". **fato** | MJ `simulate_python/config.py` · kit `e2-sem-simulador` |

## Estado, bateria e temperatura (aula 3)

| fonte antiga | o que dizia | o que o curso diz agora | fonte (URL/data) |
|---|---|---|---|
| tier3.1/comunicacao-dds, introducao-sdk-g1 | `battery_voltage` / `battery_percentage` dentro do estado | O `LowState_` do `unitree_hg` **não tem** bateria (isso é do Go2). Existe `BmsState_` no IDL (`soc`, `soh`, `bmsvoltage`, `cell_vol`, `temperature[12]`); no simulador C++ do unitree_mujoco ela sai em `rt/lf/bmsstate`; no robô real o tópico **não foi conferido** e o curso diz isso. **fato** (campos) · **fora** (tópico no robô) | SDK `idl/unitree_hg/msg/dds_/_LowState_.py`, `_BmsState_.py`; MJ `simulate/src/unitree_sdk2_bridge.h` |
| tier3.1/estados-sensores | força/torque de 4 eixos em cada pé, ±500 N, 100 Hz | Nenhum campo de força no pé no `LowState_` do G1. **fora** (números antigos) · **fato** (ausência no IDL) | SDK `_LowState_.py` |
| tier3.1/estados-sensores | IMU 6 eixos a 1 kHz, ±16 g; encoder 14 bits | Campos reais `imu_state.quaternion[4]`, `gyroscope[3]`, `accelerometer[3]`, `rpy[3]`; motor `q, dq, ddq, tau_est, temperature[2], vol`; fabricante: encoder duplo. Taxas e resolução: **fora** | SDK `_IMUState_.py`, `_MotorState_.py`; PE §1.1 |
| várias (02-seguranca, troubleshooting, seguranca-praticas) | limites de temperatura 60/70/75/80 °C; bateria mínima 15/20/30 %; tensão 22–25 V | Sem fonte e contraditórios entre si: saem. O curso lê `motor_state[i].temperature` (no simulador vem 0 → "sem dado") e manda tirar o limiar do manual do fabricante. **fora** (números) · **fato** (campos) | SDK `_MotorState_.py`, `_BmsState_.py` · kit `a3-monitor` |
| tier2/04-telemetria | taxas de telemetria (motores 10 Hz, bateria 1 Hz, IMU 100 Hz) e alarmes | Taxas se **medem** (`monitor.py`, `ros2 topic hz`), não se decoram. **fora** (números antigos) | kit `a3-monitor`, `a6b-topicos` |
| tier2.1/troubleshooting | `G1Diagnostics`, `calibrate_imu()`, códigos E001–E099 | Não existem no SDK. Campos crus: `motor_state[i].motorstate`, `BmsState_.bmsstate[5]` (sem tabela de códigos nos clones). **fora** (APIs e códigos) | SDK `_MotorState_.py`, `_BmsState_.py` |

## Segurança (aulas 1, 4, 5, 8)

| fonte antiga | o que dizia | o que o curso diz agora | fonte (URL/data) |
|---|---|---|---|
| tier2/02-seguranca | e-stop "corta TODA a potência" e "mantém freios mecânicos" | Humanoide tem estabilidade ativa: **cai** sem energia ou controle. A parada leva a amortecimento com o robô suspenso ou em área preparada, não a corte seco. Freios e posição do botão no G1: **fora**. **relatado** (princípio) | PE §6.1 |
| tier2.1/seguranca-praticas | `G1Safety().emergency_stop()`, `enable_auto_estop`, `enable_human_detection` | Não existem. O curso implementa e mede: watchdog (comando velho → amortecimento), rampa, limites do MJCF e detector de queda pela IMU, tudo no simulador. **fato** (kit) | kit `a4a-rampa`, `a5-queda` |
| tier2/02-seguranca, seguranca-praticas | zonas 0–1/1–3/3–10 m num arquivo e 0,5/1,5/2 m no outro | Zona de exclusão como **conceito**; o raio é decisão da análise de risco do laboratório. A página do G1 diz "manter distância segura de pessoas". **fato** (aviso) · **fora** (raios) | https://www.unitree.com/g1 · PE §6.1 |
| tier2/02-seguranca | "dados reais de acidentes 2020-2024" com percentuais | Sem fonte verificável: **fora** | — |
| tier2/02-seguranca | ISO 10218-1:2011, ISO/TS 15066:2016, ANSI/RIA R15.06 | Segundo a pesquisa VLA (out/2026): ISO 10218-1/-2:2025 publicadas; **ISO 25785-1 (humanoides) em rascunho (CD), não publicada** — ninguém certifica humanoide nela. O curso só cita e aponta para o vla-v72 aula 8 (dono de normas). **relatado** | VE §5 (18/10/2026) |
| tier2/02-seguranca | botão cogumelo "padrão ISO 13850" | Norma fora das pesquisas: **fora** | — |
| — (ausente) | — | Primeiro teste **suspenso** (pórtico/elástico), como no fluxo do unitree_rl_lab; no simulador, o `ElasticBand` do unitree_mujoco faz o papel do pórtico. O exemplo oficial pede "garanta que não há obstáculos" e faz rampa de 3 s. **fato** | PE §6.1; MJ `simulate_python/unitree_sdk2py_bridge.py` (`ElasticBand`); SDK `g1_low_level_example.py` |
| — (ausente) | — | **Medido no kit**: segurar uma pose com PD não é equilíbrio — solto do elástico, o G1 do simulador cai logo em seguida; o detector pela IMU amortece. Degrau sem rampa pede torque acima do limite em 4 juntas (punho ≈ 170 % do teto de 5 N·m); com rampa de 3 s, todas abaixo de 50 %. **fato** (kit, 19/10/2026) | kit `a5-queda`, `a4a-rampa`, `e4-sem-rampa` |

## ROS 2 e registro (aulas 6–7)

| fonte antiga | o que dizia | o que o curso diz agora | fonte (URL/data) |
|---|---|---|---|
| tier3.1/deploy, introducao-sdk-g1 | ROS 2 Humble como "o" ROS 2; "Humble pré-instalado no G1" | ROS 2 atual = **Lyrical Luth** (LTS, 22/05/2026); **Humble suportado até 05/2027**. O unitree_ros2 suporta **Humble (recomendado) e Foxy**; Jazzy/Lyrical sem suporte oficial (**relatado**). Por isso: Humble **em contêiner**, só para falar com o robô. "Pré-instalado no G1": **fora**. **fato** | ROS `README.md` (668d1ec); VE §3; PE §5 |
| tier3.1/integracao-ros2-g1 | é preciso escrever um bridge SDK↔ROS 2; "ROS 2 não é oficial Unitree" | Não precisa de bridge: o unitree_ros2 (oficial) usa as mesmas mensagens DDS; `rt/lowstate` no DDS = `/lowstate` no ROS 2. Medido: o contêiner Humble lista `/lowstate` e `/lowcmd` do simulador e mede ≈ 200 Hz. A prosa do README ainda descreve o LowState do Go2: ler os `.msg` de `unitree_hg`. **fato** | ROS `README.md`, `cyclonedds_ws/src/unitree/unitree_hg/msg/` · kit `a6b-topicos` |
| — (ausente) | — | **CycloneDDS 0.10.2** é a versão do robô; no Humble o `rmw_cyclonedds_cpp` do apt serve (o README diz que o passo de compilar pode ser pulado no Humble). **fato** | ROS `README.md` |
| tier2/04-telemetria | Foxglove Studio v1.87.0 + `ros-humble-foxglove-bridge` | Versão não verificada nas pesquisas: **fora**. O curso grava MCAP (biblioteca `mcap` 1.6.0 e `ros2 bag record -s mcap`) e lê com script próprio. **fato** (kit) | kit `a7a-gravar`, `a7b-rosbag` |
| tier2/04-telemetria, deploy | `ros2 bag record -a` | Gravar tópicos escolhidos (`/lowstate`), não `-a`. **fato** (comando) | kit `a7b-rosbag` |
| tier3.1/deploy-projetos-g1 | Docker `arm64v8/ros:humble` com Nav2/MoveIt no G1 | Ideia de contêiner por robô vale; imagem testada aqui: `ros:humble-ros-base` (arm64) + `unitree_ros2` 668d1ec num PC Linux, não no computador do robô. Nav2/MoveIt são do curso `robot`. **fato** (kit) · **fora** (imagem no G1) | kit `kit/ros2/Dockerfile` |

## Preço e mercado (só onde aparece)

| fonte antiga | o que dizia | o que o curso diz agora | fonte (URL/data) |
|---|---|---|---|
| tier3.1/introducao-sdk-g1 | G1 "base ~US$ 16.000" | Não aparece. Na aula 2: o G1 base (US$ 13,5 mil, página oficial) **não tem SDK**; para programar é preciso a versão EDU, vendida sob consulta (revendas citadas na pesquisa: US$ 43,5–73,9 mil, **relatado**); preço varia por versão e revenda. | https://www.unitree.com/g1 (19/10/2026) · PE §1.1 |

## Ficou de fora por falta de fonte
Latências "DDS < 1 ms / ROS 2 5–10 ms"; taxas de publicação do robô real (IMU, motores, bateria); limiares de temperatura e de bateria; raios fixos de zona; tabela de acidentes; ISO 13850; freios mecânicos e botão físico no pescoço; IP, SSID e senhas do robô; códigos de erro E0xx; Foxglove 1.87; "Humble pré-instalado"; watchdog interno de 500 ms do firmware.
