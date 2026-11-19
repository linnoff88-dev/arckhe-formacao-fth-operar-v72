F=${FTH:-$HOME/fth}; cd $F
[ -f plano.md ] || cp operar/kit/plano-modelo.md plano.md
python3 operar/kit/conferir_plano.py plano.md; echo "saída: $?"
