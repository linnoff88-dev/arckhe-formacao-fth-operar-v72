F=${FTH:-$HOME/fth}; cd $F/operar && . $F/.venv/bin/activate
python3 kit/sim.py --s 8 --suspenso &
python3 kit/ler_estado.py; echo "saída: $?"
wait
