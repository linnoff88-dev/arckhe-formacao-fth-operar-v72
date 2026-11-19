F=${FTH:-$HOME/fth}; cd $F/operar && . $F/.venv/bin/activate
python3 kit/sim.py --s 9 --suspenso &
python3 kit/rampa.py --sem-rampa; echo "saída: $?"
wait
