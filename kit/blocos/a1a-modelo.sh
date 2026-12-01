F=${FTH:-$HOME/fth}; mkdir -p $F && cd $F
[ -d operar ] || git clone -q --depth 1 https://github.com/linnoff88-dev/arckhe-formacao-fth-operar-v72 operar
[ -f checklist.yaml ] || cp operar/kit/checklist-modelo.yaml checklist.yaml
python3 operar/kit/conferir_checklist.py checklist.yaml; echo "saída: $?"
