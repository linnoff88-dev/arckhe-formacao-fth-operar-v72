F=${FTH:-$HOME/fth}; cd $F && . .venv/bin/activate
[ -d cyclonedds ] || git clone -q --depth 1 -b 0.10.2 https://github.com/eclipse-cyclonedds/cyclonedds 2>/dev/null
cmake -S cyclonedds -B cyclonedds/build -DCMAKE_INSTALL_PREFIX=$F/cyclonedds/install -DBUILD_EXAMPLES=OFF > /dev/null 2>&1
cmake --build cyclonedds/build --target install -j 4 > /dev/null 2>&1 && echo "cyclonedds C 0.10.2 instalado em $F/cyclonedds/install"
export CYCLONEDDS_HOME=$F/cyclonedds/install
pip install -q cyclonedds==0.10.2 && pip install -q -e unitree_sdk2_python
python3 -c "from importlib.metadata import version as v; import unitree_sdk2py; print('cyclonedds', v('cyclonedds'), '· unitree_sdk2py', v('unitree_sdk2py'), '· mujoco', v('mujoco'))"
