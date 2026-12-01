F=${FTH:-$HOME/fth}; mkdir -p $F && cd $F
[ -d .venv ] || python3.12 -m venv .venv; . .venv/bin/activate
pip install -q mujoco==3.16.0 numpy pygame==2.6.1 mcap==1.6.0
[ -d operar ] || git clone -q --depth 1 https://github.com/linnoff88-dev/arckhe-formacao-fth-operar-v72 operar
[ -d unitree_mujoco ] || git clone -q --filter=blob:none --sparse https://github.com/unitreerobotics/unitree_mujoco
(cd unitree_mujoco && git sparse-checkout set simulate_python unitree_robots/g1 && git checkout -q 1eb6642)
[ -d unitree_sdk2_python ] || git clone -q https://github.com/unitreerobotics/unitree_sdk2_python
(cd unitree_sdk2_python && git checkout -q 814556d)
for r in unitree_mujoco unitree_sdk2_python; do git -C $r log -1 --format="$r %h (%ad)" --date=short; done
