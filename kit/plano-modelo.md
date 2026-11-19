# Plano de implantação — [nome do laboratório] · [robô e versão]

Responsável: [nome] · Data: [dd/mm/aaaa] · Checklist da aula 1: [caminho do checklist.yaml]

## Degrau 1 · Simulador do fabricante
- Ensaio: [o que roda no unitree_mujoco ou equivalente]
- Critério para passar: [comando → saída esperada]
- Parar se: [o que reprova o degrau]

## Degrau 2 · Sim2sim
- Ensaio: [a mesma política num segundo simulador]
- Critério para passar: [comando → saída esperada]
- Parar se: [o que reprova o degrau]

## Degrau 3 · Suspenso no pórtico
- Ensaio: [robô real pendurado, pés fora do chão]
- Critério para passar: [o que você mede e o limite]
- Parar se: [o que reprova o degrau]

## Degrau 4 · No chão, com elástico folgado
- Ensaio: [primeiros passos no chão, zona isolada]
- Critério para passar: [o que você mede e o limite]
- Parar se: [o que reprova o degrau]

## Registro e revisão
- Onde ficam os registros (MCAP): [pasta]
- Quem revisa antes do próximo degrau: [nome]
