F=${FTH:-$HOME/fth}; cd $F/operar && . $F/.venv/bin/activate
python3 kit/sim.py --s 8 --soltar-em 2 &
python3 kit/gravar.py $F/sessao.mcap --n 1200; echo "saída: $?"
wait
python3 kit/ler_log.py $F/sessao.mcap; echo "saída: $?"
