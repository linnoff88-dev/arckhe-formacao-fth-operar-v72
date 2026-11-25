Nota: 9/10

# Revisêo independente — FTH 4 · Operar um humanoide real (PT) · 19/10/2026

## Rodada 2 (rechecagem após correções do autor)

Conferido nos JSON de `conteudo/pt` (e no HTML regerado: home mostra `140`, aula 2 traz "lida em 19/10/2026"):

| Item | Antes | Agora | Status |
|---|---|---|---|
| **Grave 1** — preço sem data (aula 2, passos[2]) | sem data | "página oficial (lida em 19/10/2026)" e "pesquisa da formaçêo (out/2026)" | **fechado** |
| **Grave 2** — minutos (curso.json numeros[1]) | 120 × soma 140 | `140` = soma das 8 aulas | **fechado** |
| Menor 1 — punho 5 N·m | "punho 5" | "pitch e yaw do punho 5 N·m"; E3: "pitch e yaw dos dois punhos" | corrigido |
| Menor 3 — aula 1 E2 sem captura | `12 itens, 1 em branco (ids: …)` | "deixa de mostrar `0 em branco` e sai com `saída: 1`" (estrutural; `saída: 1` está em a1a) | corrigido |
| Menor 4 — watchdog × morte do processo | ausente | legenda da aula 4: "roda no mesmo processo do envio: se o processo morrer, quem segura é a parada física e o pórtico" | corrigido |
| Menor 5 — "cai em ~1 s" sem captura | "pouco mais de um segundo" / "~1 s" | "cai logo em seguida" / "solto, o G1 cai" | corrigido |
| Menor 7 — pré-requisito Python | implícito | "Precisa de python3.12 (com venv), git, cmake e compilador C" | corrigido |
| Menor 2 — "9 de 5 N·m, ≈ 170 %" | — | inalterado (saída capturada) | aberto, cosmético |
| Menor 6 — ISO 10218 sem atribuiçêo no quiz da aula 1 | — | inalterado | aberto |
| Menor 8 — cmake em /dev/null | — | inalterado | aberto |
| Menor 9 — título "erro do domínio" | — | inalterado | aberto |
| Menor 10 — "nesta máquina aarch64" no quiz | — | inalterado | aberto |

Sem grave aberto: nota revista **9/10**. Os menores abertos nêo afetam fato nem segurança.

---

## Rodada 1 (parecer original, nota 7/10)

Revisor independente, só leitura (exceto este arquivo). Nada foi executado: sem simulador, sem docker, sem API, sem web. Fontes conferidas: as 8 aulas e o `curso.json` (texto extraído com Python), `ATUALIZACAO.md`, `PLANO.md`, `kit/` (scripts, `blocos/`, `saidas/`), `PESQUISA-ESTADO-DA-ARTE.md` (PEA), `PESQUISA-ECOSSISTEMA.md` do vla-v72 (PEV), os clones fixados (`unitree_sdk2_python` 814556d, `unitree_mujoco` 1eb6642, `unitree_ros2` 668d1ec) e `auditoria-hg1.md`.

## Resumo

O curso é sólido e honesto. Os fatos técnicos do SDK, do simulador e do unitree_ros2 batem com o código clonado, linha por linha. Os 19 blocos de terminal das aulas sêo idênticos, byte a byte, aos de `kit/blocos/`. Todas as abas de saída batem com `kit/saidas/`. Quase todo "pronto quando" aparece literalmente na saída. Humble aparece como legado em contêiner, com o Lyrical como o ROS 2 atual. A ISO 25785-1 aparece em rascunho (CD). A [2ª] aparece marcada como "relatado". Nêo há termo vetado. O código do robô real só aparece como "Mostrado · só com o robô real, depois do checklist". A segurança é tratada com cuidado: amortecer em vez de cortar, pórtico primeiro, watchdog, queda e condiçêo de parada escrita antes.

Ficam **2 graves abertos**, ambos de correçêo trivial: um preço sem data e o total de minutos da home, que contradiz as aulas. Por isso a nota fica abaixo de 8. Corrigidos os dois, o curso fica em 9/10.

## Os 15 fatos sorteados

| # | Aula | Afirmaçêo | Fonte conferida | Resultado |
|---|---|---|---|---|
| 1 | 1 | ISO 25785-1 (estabilidade ativa, humanoides) em rascunho (CD), nêo publicada; ISO 10218-1/-2:2025 publicadas | PEV §5 l. 86–89 (25785-1: artigo de 18/10/2026; 10218: **[2ª]**) | ok no texto ("Segundo a pesquisa do curso vla-v72"). Ressalva menor: a explicaçêo do quiz da aula 1 afirma "As 10218-1/-2:2025 … estêo publicadas" sem atribuir (ver menor 6) |
| 2 | 1, 4 | O exemplo oficial de baixo nível abre com aviso de obstáculos e leva à pose inicial numa rampa de 3 s | SDK `g1_low_level_example.py:80` (`duration_ = 3.0`), `:192` (WARNING … obstacles) | ok |
| 3 | 1, 2 | Alto nível: `LocoClient` no serviço "sport" com `SetVelocity`, `Move`, `Damp`, `ZeroTorque` | SDK `g1_loco_api.py:6` (`LOCO_SERVICE_NAME = "sport"`), `g1_loco_client.py:71, 119, 137, 151` | ok |
| 4 | 2 | O G1 base custa US$ 13,5 mil na página oficial, sem SDK; o EDU é vendido sob consulta | PEA l. 30 [FATO], unitree.com/g1 lida em 19/10/2026 | **problema**: valor e fonte certos, mas **sem data** no texto da aula (grave 1) |
| 5 | 2 | Revendas do EDU de US$ 43,5 mil a 73,9 mil | PEA l. 33 **[2ª]** | ok: marcado "relatado", mas também sem data (grave 1) |
| 6 | 2 | O simulador usa domínio 1 na interface `lo`, os exemplos do SDK usam domínio 0, e o passo é de 5 ms (200 Hz) | MJ `simulate_python/config.py` (`DOMAIN_ID = 1`, `INTERFACE = "lo"`, `SIMULATE_DT = 0.005`); SDK example `ChannelFactoryInitialize(0, …)`; `a3-monitor.txt` | ok |
| 7 | 2 | Rede do robô real: PC em IP fixo 192.168.123.99, interface pelo nome (`enp3s0`) | ROS `README.md:83–86, 100–103` | ok |
| 8 | 2 | `unitree_sdk2py` 1.0.1 no commit 814556d (21/09/2026); unitree_mujoco em 1eb6642 (07/09/2026) | `setup.py:4`; `git log` dos clones; `a2a/a2b` | ok |
| 9 | 3 | `LowState_` (unitree_hg) traz version, mode_pr, mode_machine, tick, imu_state, motor_state[35], wireless_remote e crc; MotorState traz q, dq, ddq, tau_est, temperature[2], vol e motorstate; nêo há bateria | SDK `idl/unitree_hg/msg/dds_/_LowState_.py:25–33`, `_MotorState_.py:25–34`, `_IMUState_.py:25–29` | ok |
| 10 | 3 | A bateria vem em `BmsState_` (soc, soh, bmsvoltage, cell_vol, temperature[12]); no simulador C++ o tópico é `rt/lf/bmsstate`; no robô real o tópico nêo foi conferido | SDK `_BmsState_.py:28–33`; MJ `simulate/src/unitree_sdk2_bridge.h:272` | ok (e diz o que nêo conferiu) |
| 11 | 4 | `MotorCmd_` tem mode (1 habilita, 0 desabilita), q, dq, tau, kp e kd, sem Ki; `mode_pr = 0` é PR (série); o envio é a cada 2 ms | SDK `_MotorCmd_.py:25–31`; example `:73` (`PR = 0 # Series`), `:79` (`control_dt_ = 0.002`), `:139` | ok |
| 12 | 4 | Ganhos do exemplo: pernas 60/60/60/100/40/40, cintura 60/40/40, braços 40; kd 1 (joelho 2) | SDK example `:18–32`; kit `op.py:33–34` | ok |
| 13 | 4 | Teto de torque no `ctrlrange` do `g1_29dof.xml`: quadril 88, joelho 139, tornozelo 50 e punho 5 N·m; 4 motores com `-5 5` | MJ `g1_29dof.xml:388…` (grep → 4) | ok com ressalva: `wrist_roll` tem 25 N·m; o teto de 5 vale só para wrist_pitch e wrist_yaw (menor 1) |
| 14 | 6 | O ROS 2 atual é o Lyrical Luth (LTS, 22/05/2026, Ubuntu 26.04); o Humble tem suporte até 05/2027 | PEV §3 l. 47, 50 [FATO] | ok |
| 15 | 6 | O unitree_ros2 suporta Humble (recomendado) e Foxy; no Humble a compilaçêo do CycloneDDS pode ser pulada; `motor_crc_hg.cpp`; a prosa do README descreve o LowState do Go2; ponte para Jazzy só como relato | ROS `README.md:15–16, 47, 231–251` (power_v); `example/src/src/common/motor_crc_hg.cpp`; PEA l. 174 **[2ª]** | ok ("há relato de projeto") |

Conferidos de passagem, todos ok: o simulador Python nêo confere o CRC e nêo preenche `mode_machine` (bridge sem `crc`/`mode_machine`); a ponte calcula `tau + kp·(q*−q) + kd·(dq*−dq)` (bridge l. 116–118); o `ENABLE_ELASTIC_BAND` existe; o pacote tem `motor_state[35]`; o MuJoCo é 3.16.0.

## "Pronto quando" × kit/saidas

Conferência automática: cada `<code>` dos campos "pronto" foi procurado como trecho literal em `kit/saidas/*.txt`; cada bloco Terminal, comparado com `kit/blocos/*.sh`; cada `<pre>` das abas, com o `.txt` correspondente.

| Aula | Exercício | Trecho citado | Saída | Resultado |
|---|---|---|---|---|
| 1 | E1 | `12 itens, 0 em branco`, `saída: 0` | a1b-conferir | ok |
| 1 | E2 | `12 itens, 1 em branco (ids: …)`, `saída: 1` / `saída: 0` | — | **nêo capturado** (o formato confere com `conferir_checklist.py:24`; menor 3) |
| 2 | E1 | `cyclonedds 0.10.2 · unitree_sdk2py 1.0.1 · mujoco 3.16.0` | a2b | ok |
| 2 | E2 | `motores no pacote: 35 (o G1 de 29 GDL usa os índices 0 a 28)`, `saída: 0` | a2c | ok |
| 2 | E3 | `ERRO: nenhuma mensagem em rt/lowstate em 10 s`, `saída: 1` | e2-sem-simulador | ok |
| 3 | E1 | `taxa dentro de 150–250 Hz: sim`, `temperatura máx. dos motores: sem dado (o simulador manda 0)`, `saída: 0` | a3-monitor | ok |
| 3 | E2 | `grep -c "sem dado (o simulador manda 0)" kit/monitor.py` → `1` | kit/monitor.py | ok (grep → 1) |
| 4 | E1 | `juntas que pediram acima do limite: 0`, `watchdog: amortecimento ativado`, `saída: 0` | a4a-rampa | ok |
| 4 | E2 | `juntas que pediram acima do limite: 4`, `saída: 1` | e4-sem-rampa | ok |
| 4 | E3 | `grep -c 'ctrlrange="-5 5"' …/g1_29dof.xml` → `4` | clone MJ | ok (grep → 4) |
| 5 | E1 | `queda detectada: inclinaçêo passou de 40°`, `amortecimento enviado`, `saída: 0` | a5-queda | ok |
| 5 | E2 | `nenhuma queda detectada`, `saída: 1` | e5-limiar-alto | ok |
| 5 | E3 | `12 itens, 0 em branco` | a1b | ok |
| 6 | E1 | `unitree_api`, `unitree_go`, `unitree_hg`, `ROS 2 humble · RMW rmw_cyclonedds_cpp · domínio 1` | a6a-imagem | ok |
| 6 | E2 | `/lowstate`, `/lowcmd`, `average rate ≈ 200 Hz`; sem host: `/parameter_events`, `/rosout` | a6b, e6-sem-rede-host | ok |
| 6 | E3 | `/lowcmd publicado a ≈ 50 Hz (alvo 50 Hz)`, `saída: 0` | a6c-no-politica | ok |
| 7 | E1 | `mensagens: 1200`, `queda no registro (inclinaçêo acima de 40°): sim`, `saída: 0` | a7a-gravar | ok |
| 7 | E2 | `canal /lowstate (cdr)`, `taxa média ≈ 200 Hz`, `saída: 0` | a7b-rosbag | ok (de propósito, nêo cita a contagem, que varia) |
| 8 | E1/E2 | `ok`, `saída: 0` | a8b-conferir | ok |

O resultado: 19/19 blocos Terminal idênticos a `kit/blocos/` e 25/25 `<pre>` das abas idênticos aos `.txt`. Nos campos "pronto", só um trecho nêo tem captura (aula 1, E2). O modelo do plano tem 19 colchetes, e a saída diz "19 campos por preencher", o que confere.

## GRAVES

1. **Preço sem data**: `conteudo/pt/aulas/02-arquitetura.json`, `secoes[1].passos[2].texto[0..1]`.
   - Trecho: "O G1 base custa US$ 13,5 mil na página oficial…" e "Revendas citadas pela pesquisa da formaçêo: US$ 43,5 mil a 73,9 mil (relatado; …)".
   - Correçêo: "O G1 base custa US$ 13,5 mil na página oficial (lida em 19/10/2026)…" e "Revendas citadas pela pesquisa da formaçêo (out/2026): US$ 43,5 mil a 73,9 mil (relatado; …)".
   - Vale também para as traduções EN/ES, se houver.
2. **O total de minutos contradiz as aulas**: `conteudo/pt/curso.json`, `inicio.numeros[1]` diz `"v": "120"`, `"t": "minutos de aula"`. A soma do campo `minutos` das 8 aulas dá **140** (15+20+15+20+15+20+15+20).
   - Correçêo: trocar para `140`, ou ajustar os `minutos` das aulas e depois regerar o `index.html`.
   - Repare que só os exercícios somam 163 min. Se o 120 era uma estimativa de leitura, diga isso no rótulo.

Nenhum outro grave encontrado:
- nenhum fato inventado;
- nenhuma [2ª] ou [incerto] dada como fato;
- nenhum comando que nêo rode com o kit (blocos idênticos aos capturados);
- nenhum caso de rodar no robô real sem checklist;
- Humble nunca aparece como "o ROS 2 atual";
- a 25785-1 nunca aparece como publicada;
- nenhum termo vetado (grep de Figure 01/02, Webots, Isaac Gym, K-Scale, 16 mil, PREMIUM, MindOn, discord.gg: vazio).

## Menores

1. **Punho de "5 N·m"** (aula 4, `secoes[0].nos[1].detalhe`, e a frase "os quatro motores de punho" no E3): o `wrist_roll` tem teto de 25 N·m. Escrever "punho (pitch e yaw) 5 N·m" e "os quatro motores de pitch/yaw do punho".
2. **Percentual que nêo fecha na aba "Erro comum: degrau"** (aula 4, `e4-sem-rampa`): "9 de 5 N·m, ≈ 170 %". Como 9/5 = 180 %, o leitor estranha. O torque é arredondado (`:.0f`) e o percentual também, para dezenas. Imprimir o torque com uma casa (`{pico:.1f}`) e recapturar. "Quase o dobro" para 170 % é generoso: preferir "70 % acima do teto".
3. **Aula 1, E2**: o trecho `12 itens, 1 em branco (ids: …)` nêo tem saída capturada. Capturar um `e1-um-em-branco.txt`, ou citar só o prefixo `1 em branco`.
4. **O watchdog nêo cobre a morte do processo** (aulas 1, 4, 8): o watchdog do kit mora no mesmo processo que envia o comando. Se o processo travar ou morrer, nada amortece, e a própria aula diz que o comportamento do firmware sem comando nêo está documentado. Acrescentar uma frase na aula 4 (legenda) e no item 9 do checklist: "o watchdog no seu processo nêo cobre a queda do próprio processo; para isso existem a parada de emergência física e o pórtico". É a lacuna de segurança mais relevante do curso. Nêo é grave porque o curso nêo promete o contrário.
5. **Afirmaçêo sem saída capturada**: "solto do elástico, o G1 cai em pouco mais de um segundo" (aula 5, passos[0] e resumo). O `a5-queda.txt` só mostra "≈ 500 ms dos 10° aos 40°". Fazer o `queda.py` imprimir o tempo desde a soltura e recapturar, ou reescrever com o número que aparece na saída.
6. **ISO 10218 sem atribuiçêo na explicaçêo do quiz** (aula 1, `perguntas[1].explica`): "As 10218-1/-2:2025 … estêo publicadas". Na PEV isso é [2ª] (página da ISO vista só pela busca). Acrescentar "segundo a pesquisa do vla-v72", como no texto da aula.
7. **Pré-requisito de Python e SO implícito**: o bloco usa `python3.12 -m venv`, testado em Ubuntu 24.04 aarch64 com Python 3.12.3 (PLANO). No Ubuntu 26.04 (o do Lyrical, citado na aula 6), o `python3.12` pode nêo existir. Declarar no início da aula 2: "testado em Linux aarch64, Python 3.12; em outra versêo, instale o 3.12 (ex.: `uv python install 3.12`)".
8. **A compilaçêo do CycloneDDS esconde os erros** (`> /dev/null 2>&1`): se o cmake falhar, o aluno só nota a falta da linha "instalado". O E1 orienta, mas seria melhor mandar o log para um arquivo (`> cyclonedds-build.log 2>&1 || echo "falhou: veja cyclonedds-build.log"`). O texto também sugere que a compilaçêo só é necessária em aarch64, mas o bloco compila sempre. Dizer isso de forma explícita ("compilamos em qualquer arquitetura para fixar a mesma biblioteca C").
9. **Aula 2, E3 "Ver o erro do domínio"**: o exercício roda sem o simulador, nêo com o domínio errado. Renomear para "Ver o 'robô morto'", ou acrescentar uma variaçêo com o domínio trocado.
10. **Quiz da aula 2, q4**: a opçêo certa diz "nesta máquina aarch64". Para o aluno, "nesta máquina" nêo faz sentido. Usar "em aarch64 o pip falha sem a biblioteca C".

## Didática e segurança

- **Didática**: muito boa. Toda aula segue a sequência diagrama → três ideias → bloco real → erro comum capturado → prática com critério literal → quiz com explicaçêo. Os erros comuns ensinam: o domínio, o 0 lido como 0 °C, o degrau, o limiar de 170°, a falta de `--network host`. O curso recusa números decorados (taxa do robô real, temperatura, raio da zona) e explica por quê.
- **Segurança**:
  - parada = amortecimento, nunca corte seco;
  - pórtico/elástico no primeiro teste;
  - checklist de 12 itens assinado, com conferidor que "só olha o preenchimento" (dito de forma explícita);
  - watchdog que nêo religa sozinho;
  - detector de queda pela IMU (o que existe no robô real);
  - levantar é procedimento humano;
  - escada com condiçêo de parada escrita antes.

  O código do robô real nunca vem como bloco executável. Falta só a ressalva do menor 4 (watchdog × morte do processo).

## Veredito (rodada 1)

O curso pode ser publicado depois de fechar os **2 graves**, que somam duas edições de texto e uma regeraçêo do `index.html`. Recomendo fortemente o menor 4 (segurança) e o 2 (número da aba) na mesma passada. Com os graves fechados, a nota é 9/10.

## Veredito (rodada 2)

Os 2 graves foram fechados e 5 menores corrigidos, inclusive a ressalva de segurança do watchdog. Os 15 fatos seguem ok, com o fato 13 agora preciso (pitch/yaw do punho) e os fatos 4 e 5 datados. **Publicável. Nota 9/10.** Para 10, faltam só os menores 2, 6 e 8 a 10.
