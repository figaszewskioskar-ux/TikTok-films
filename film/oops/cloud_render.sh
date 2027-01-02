#!/usr/bin/env bash
# Oops Town: caly odcinek na wynajetej karcie NVIDIA (Vast.ai / RunPod, Ubuntu 22.04+, sterownik 550+).
# Ta sama jakosc co na PC: 1080x1920, 20 probek, kazda klatka liczona.  Mozna przerwac i uruchomic ponownie - ruszy od miejsca przerwania.
#
# INSTRUKCJA (5 krokow):
#  1. Wynajmij maszyne: obraz Ubuntu 22.04/24.04 z CUDA, 1 karta NVIDIA (np. RTX 4090, min. 12 GB), sterownik 550+, 8+ rdzeni, 32 GB RAM, 30 GB dysku.
#     WAZNE: w ustawieniach obrazu (Docker options) musi byc  -e NVIDIA_DRIVER_CAPABILITIES=all  - bez tego karta umie tylko liczyc, nie rysowac.
#  2. Zaloguj sie przez SSH i pobierz tylko potrzebny folder:
#       git clone --depth 1 --filter=blob:none --sparse -b claude/oops-szybko https://github.com/figaszewskioskar-ux/TikTok-films && cd TikTok-films && git sparse-checkout set film/oops
#  3. Uruchom (w tmux, zeby rozlaczenie SSH nic nie przerwalo):   EP=ep03 N=4 bash film/oops/cloud_render.sh
#  4. Gotowy film: /workspace/oops/EPISODE_03.mp4 - pobierz go na swoj komputer (scp albo przycisk pobierania w panelu).
#  5. Skasuj maszyne w panelu (Destroy/Terminate) - samo zatrzymanie dalej kosztuje.
set -euo pipefail
H="$(cd "$(dirname "$0")" && pwd)"; cd "$H"
export EP="${EP:-ep03}" BEZ_PYTANIA=1 PYTHONUTF8=1 OOPS_OUT="${OOPS_OUT:-/workspace/oops}"; N="${N:-4}"; BPY="${BPY:-4.5.10}"; V="$OOPS_OUT/venv"; mkdir -p "$OOPS_OUT"
SUDO=""; [ "$(id -u)" = 0 ] || SUDO=sudo

echo "[1/5] Biblioteki systemowe"
command -v nvidia-smi >/dev/null || { echo "Brak nvidia-smi: to nie jest maszyna z karta NVIDIA."; exit 1; }
nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv,noheader
D="$(nvidia-smi --query-gpu=driver_version --format=csv,noheader | head -1 | cut -d. -f1)"; [ "$D" -ge 550 ] || { echo "Sterownik $D jest za stary, potrzebny 550+."; exit 1; }
$SUDO apt-get update -qq; $SUDO env DEBIAN_FRONTEND=noninteractive apt-get install -y -qq curl ca-certificates libegl1 libgl1 libglx0 libopengl0 libx11-6 libxi6 libxrender1 libxxf86vm1 libxfixes3 libxkbcommon0 libsm6 libice6 >/dev/null

echo "[2/5] Karta do rysowania (EGL)"
ldconfig -p | grep -q libEGL_nvidia.so.0 || { echo "Brak libEGL_nvidia.so.0: wynajmij maszyne z opcja  -e NVIDIA_DRIVER_CAPABILITIES=all"; exit 1; }
J="$OOPS_OUT/10_nvidia.json"; printf '{"file_format_version":"1.0.0","ICD":{"library_path":"libEGL_nvidia.so.0"}}\n' > "$J"
export __EGL_VENDOR_LIBRARY_FILENAMES="$J" __GLX_VENDOR_LIBRARY_NAME=nvidia; unset DISPLAY

echo "[3/5] Blender (bpy $BPY)"
if [ ! -x "$V/bin/python" ]; then command -v uv >/dev/null || { curl -LsSf https://astral.sh/uv/install.sh | sh; export PATH="$HOME/.local/bin:$PATH"; }; uv venv -q --python 3.11 "$V"; fi
"$V/bin/python" -c "import bpy, scipy, PIL, skimage, soundfile, imageio_ffmpeg" 2>/dev/null || { export PATH="$HOME/.local/bin:$PATH"; uv pip install -q --python "$V/bin/python" numpy==1.26.4 scipy==1.13.1 pillow==11.3.0 scikit-image==0.24.0 soundfile==0.12.1 imageio-ffmpeg==0.6.0 "bpy==$BPY"; }
"$V/bin/python" egl_check.py
"$V/bin/python" sound.py "$EP"

echo "[4/5] Render: $N procesow naraz"
P=(); trap 'kill "${P[@]}" 2>/dev/null || true' INT TERM
for k in $(seq "$N"); do
  ( for t in 1 2 3; do CZESC="$k/$N" "$V/bin/python" render_en.py film && exit 0; echo "czesc $k: wznowienie $t"; sleep 5; done; exit 1 ) > "$OOPS_OUT/czesc_$k.log" 2>&1 & P+=($!)
done
( sleep 180; nvidia-smi --query-gpu=utilization.gpu,memory.used --format=csv,noheader | sed 's/^/Karta pracuje: /' ) &
while :; do
  sleep 30; z=0; for p in "${P[@]}"; do kill -0 "$p" 2>/dev/null && z=1; done
  echo "$(date +%H:%M) klatek: $(find "$OOPS_OUT" -path "*frames_${EP}_*" -name '?????.jpg' | wc -l)"; [ $z = 1 ] || break
done
for p in "${P[@]}"; do wait "$p" || { echo "Jedna z czesci sie nie udala, zobacz $OOPS_OUT/czesc_*.log, potem uruchom skrypt jeszcze raz."; exit 1; }; done

echo "[5/5] Skladanie filmu z dzwiekiem"
unset CZESC; "$V/bin/python" render_en.py zloz
ls -la "$OOPS_OUT"/EPISODE_*.mp4
