# PLANO — FTH 4 · Operar um humanoide real (formacao-fth-operar-v72)

Curso 4 de 5 (o último) da **FTH — Formaçêo Tecnológica em Humanoides** (v7.2, PT/EN/ES). Público: quem programa em Python, já viu ROS 2 e quer trabalhar com humanoides sem ter um. **Tudo roda no simulador do fabricante** (unitree_mujoco) pelo mesmo caminho que um programa usaria com o robô real: DDS, tópicos `rt/lowstate` e `rt/lowcmd`, mensagens `unitree_hg`. Nenhuma prática pede robô; o robô real só entra depois do checklist da aula 1 e da escada da aula 8.

## Regra de queda do CURRICULO
Provada antes de escrever: `unitree_mujoco` + `unitree_sdk2_python` rodam nesta máquina (aarch64 / NVIDIA GB10, Ubuntu, Python 3.12.3) sem tela. O curso 4 fica de pé: a formaçêo continua com 5 cursos.

## Versões testadas nesta máquina (19/10/2026)
| item | versêo | como |
|---|---|---|
| Python | 3.12.3 | venv `~/fth/.venv` (o mesmo do curso 0, se existir) |
| MuJoCo | 3.16.0 (wheel aarch64) | `pip install mujoco==3.16.0` |
| unitree_mujoco | commit **1eb6642** (07/09/2026) | `git clone --filter=blob:none --sparse` + `sparse-checkout set simulate_python unitree_robots/g1` |
| unitree_sdk2_python | commit **814556d** (21/09/2026), pacote `unitree_sdk2py` 1.0.1 | `pip install -e` |
| CycloneDDS (C) | tag **0.10.2**, compilada com cmake 3.28 | `cmake -S cyclonedds -B …` + `CYCLONEDDS_HOME` (o `pip install cyclonedds==0.10.2` falha em aarch64 sem a biblioteca C) |
| cyclonedds (Python) | 0.10.2 | `pip install cyclonedds==0.10.2` com `CYCLONEDDS_HOME` |
| pygame | 2.6.1 | a ponte do simulador importa (sem controle de jogo) |
| mcap | 1.6.0 | gravar e ler o registro |
| ROS 2 | **Humble em contêiner**: imagem `ros:humble-ros-base` (arm64) + `ros-humble-rmw-cyclonedds-cpp` + `ros-humble-rosbag2-storage-mcap` + unitree_ros2 **668d1ec** (02/07/2026) compilado (`unitree_api`, `unitree_go`, `unitree_hg`) | `docker build -t fth-humble kit/ros2` (testado em Linux aarch64 com `--network host` e interface `lo`; Windows/macOS nêo testados) |

## Pasta do aluno
`~/fth/` (variável `FTH` muda o lugar) com `.venv/`, `unitree_mujoco/`, `unitree_sdk2_python/`, `cyclonedds/` e `operar/` (clone deste repo). Os blocos começam com `F=${FTH:-$HOME/fth}`. A captura roda o mesmo texto com `FTH=<scratchpad>/aluno` e troca o caminho por `~/fth` na saída (`kit/capturar.sh`).

## O "robô" do curso
`kit/sim.py` sobe a ponte `UnitreeSdk2Bridge` do próprio unitree_mujoco (G1 de 29 GDL, `scene.xml`), sem janela, por um tempo fixo, em segundo plano. Os outros scripts sêo **outro processo** que fala com ele por DDS (domínio 1, interface `lo`). Opções: `--suspenso` (elástico virtual `ElasticBand` do unitree_mujoco = pórtico, pés fora do chêo) e `--soltar-em T` (elástico mais longo, pés no chêo, solta no instante T).

## Aulas (objetivo · diagrama · prática "pronto quando", já testada)
| # | slug | objetivo (≤ 160) | diagrama | pronto quando (comando → saída) |
|---|---|---|---|---|
| 1 | antes-de-ligar | preencher o checklist de 12 itens antes de ligar um humanoide: área, pórtico, parada, queda, software e robô | escada de prontidêo: área → pórtico → parada → software → ligar | `python3 operar/kit/conferir_checklist.py checklist.yaml` → `12 itens, 0 em branco` + `saída: 0` (antes: `12 itens, 12 em branco`, `saída: 1`) |
| 2 | arquitetura | montar a bancada do fabricante (simulador, SDK e CycloneDDS 0.10.2) e ler a primeira mensagem de estado do G1 por DDS | PC (seu programa) ⇄ DDS ⇄ robô ou simulador; alto × baixo nível | `python3 kit/ler_estado.py` (com `sim.py` rodando) → `motores no pacote: 35 (o G1 de 29 GDL usa os índices 0 a 28)` + `saída: 0` |
| 3 | estado | medir a taxa do estado e resumir inclinaçêo, torque e temperatura sem inventar o que o simulador nêo manda | campos do LowState_: IMU, motor_state[35], tick, crc; bateria fora | `python3 kit/monitor.py --s 5` → `taxa dentro de 150–250 Hz: sim` + `temperatura máx. dos motores: sem dado (o simulador manda 0)` + `saída: 0` |
| 4 | baixo-nivel | comandar as 29 juntas com limite, rampa e watchdog, e ver o degrau pedir torque acima do limite | 3 camadas: política 50 Hz → envio 2 ms (limite, rampa) → watchdog → motor | `python3 kit/rampa.py` → `juntas que pediram acima do limite: 0` + `watchdog: amortecimento ativado` + `saída: 0`; erro comum `--sem-rampa` → `juntas que pediram acima do limite: 4`, `saída: 1` |
| 5 | queda | detectar a queda pela IMU e mandar amortecimento, sem tentar levantar | inclinaçêo → limiar → amortecer → registrar → inspecionar | `python3 kit/queda.py` (sim com `--soltar-em 3`) → `queda detectada: inclinaçêo passou de 40°` + `saída: 0`; erro comum `--limite 170` → `nenhuma queda detectada`, `saída: 1` |
| 6 | ros2 | ver os tópicos do G1 no ROS 2 Humble em contêiner e rodar um nó de política a 50 Hz | robô (Humble, contêiner) ⇄ DDS ⇄ PC (Lyrical) | `ros2 topic hz /lowstate` no contêiner → `average rate ≈ 200 Hz`; `no_politica.py 5` → `/lowcmd publicado a ≈ 50 Hz (alvo 50 Hz)` + `saída: 0` |
| 7 | registro | gravar uma sessêo em MCAP e conferir mensagens, duraçêo e a queda no registro | gravar → fechar → ler → diagnosticar | `python3 kit/ler_log.py ~/fth/sessao.mcap` → `mensagens: 1200`, `queda no registro (inclinaçêo acima de 40°): sim`, `saída: 0` |
| 8 | implantacao | escrever o plano de implantaçêo do laboratório em 4 degraus com critério e condiçêo de parada | mapa (4 degraus) + gerador; escada sim → sim2sim → suspenso → chêo | `python3 operar/kit/conferir_plano.py plano.md` → `ok` + `saída: 0` (antes: `incompleto`, `saída: 1`) |

Saídas de erro comum capturadas: `e2-sem-simulador` (aula 2: script sem o simulador → `ERRO: nenhuma mensagem em rt/lowstate em 10 s`), `e4-sem-rampa` (aula 4), `e5-limiar-alto` (aula 5), `e6-sem-rede-host` (aula 6: contêiner sem `--network host` nêo vê `/lowstate`). Aulas 1 e 8: o próprio modelo em branco (`a1a`, `a8a`).

## Determinismo (capturar 2× + diff)
`captura-tudo.sh` (scratchpad) rodou todos os blocos duas vezes seguidas; números dependentes de tempo foram arredondados na origem ou trocados por veredito ("taxa dentro de 150–250 Hz: sim", "queda detectada", "≈ 500 ms"). **Varia de propósito e está declarado na aula:** `a7b-rosbag` (contagem e duraçêo do `ros2 bag record`, que depende de quanto o contêiner gravou; o "pronto quando" usa `taxa média ≈ 200 Hz` e `saída: 0`).

## Desvios do CURRICULO (com motivo)
- Aula 3: o CURRICULO pede "temperatura máx."; o simulador manda 0 no campo `temperature` → o monitor diz "sem dado" em vez de inventar. Bateria nêo está no `LowState_` do G1 (é `BmsState_`); dito na aula.
- Aula 5: a queda nêo precisa de empurrêo: segurar a pose com PD nêo equilibra, e o G1 solto do elástico cai logo em seguida. O exercício prova a detecçêo e o amortecimento.
- Aula 6: "`ros2 topic hz <tópico>` → frequência dentro da faixa" virou duas práticas reais (topic hz a ≈ 200 Hz + nó de política a 50 Hz), porque o contêiner coube na máquina.
- Aula 7: além do `sessao.mcap` do kit (determinístico, 1200 mensagens), o `ros2 bag record -s mcap` no contêiner.
- Nada virou "mostrado" por falta de máquina. Mostrado por segurança: o MotionSwitcher (`ReleaseMode`) e o domínio 0 na placa de rede, que só existem com o robô real.

## Simulaçêo de ciclo
`simfila` na aula 8 nêo entra: a escada é um ciclo que para em cada degrau; ela vai no `mapa` + diagrama `escada`. Sem `simconversa`.

## Links fixos
- Formaçêo inteira (aula 8, `links` e `inicio.cursos`): formacao-fth-anatomia-v72 (publicado), -locomocao-v72, -sim2real-v72, -corpo-inteiro-v72 (em construçêo em 19/10/2026: 404 esperado no `validar --links` até publicarem).
- Donos externos: vla-v72 aula 8 (normas), robot trilha 4 (ROS 2 básico).
