F=${FTH:-$HOME/fth}; cd $F/operar && . $F/.venv/bin/activate
python3 kit/sim.py --s 10 --suspenso &
python3 kit/monitor.py --s 5; echo "saída: $?"
wait
