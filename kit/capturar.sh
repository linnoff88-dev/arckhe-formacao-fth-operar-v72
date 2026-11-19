#!/usr/bin/env bash
# capturar.sh — roda cada bloco "Terminal" do curso (kit/blocos/*.sh) e grava a saída em kit/saidas/.
# É daqui que saem as abas "Saída capturada" das aulas.
# Uso: FTH=<pasta de ensaio> bash kit/capturar.sh [bloco...]
#   A pasta de ensaio faz o papel de ~/fth: recebe .venv, unitree_mujoco, unitree_sdk2_python, cyclonedds
#   e o link "operar" para este repo. O caminho dela é trocado por ~/fth nas saídas, para a aba mostrar
#   o que o aluno vê. Blocos com simulador (a2c…a7, e*) sobem o simulador em segundo plano e esperam por ele.
#   Ordem usada na captura de 19/10/2026: a1a e a8a com $FTH sem checklist.yaml/plano.md (saem em branco);
#   depois copie versões preenchidas para $FTH/checklist.yaml e $FTH/plano.md e capture a1b, a8b e o resto.
#   Rode tudo duas vezes e compare (diff -r): só o a7b-rosbag varia (contagem do ros2 bag), de propósito.
set -uo pipefail
K=$(cd "$(dirname "$0")" && pwd)
: "${FTH:?defina FTH=<pasta de ensaio>}"
mkdir -p "$FTH" "$K/saidas"
[ -e "$FTH/operar" ] || ln -s "$(dirname "$K")" "$FTH/operar"
alvos=("$@"); [ ${#alvos[@]} -eq 0 ] && alvos=($(cd "$K/blocos" && ls *.sh | sed 's/\.sh$//'))
for b in "${alvos[@]}"; do
  ( cd /tmp && FTH="$FTH" timeout 600 bash "$K/blocos/$b.sh" ) 2>&1 | sed "s#$FTH#~/fth#g" > "$K/saidas/$b.txt"
  echo "$b: $(wc -l < "$K/saidas/$b.txt") linhas"
done
