#!/bin/bash
# Programas para la skill animaciones-virales (Linux / Claude Code en la nube). Se puede repetir.
cat > /tmp/instalar-animaciones.sh <<'FIN'
set -euo pipefail
D=/opt/animaciones; C=$HOME/.cache/hyperframes/tts/models; mkdir -p $D $C
U=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
baja() { [ -s "$C/$1" ] || { curl -fsSL --retry 3 -o "$C/$1.parte" "$U/$1" && mv "$C/$1.parte" "$C/$1"; }; }
venv() { [ -x "$D/$1/bin/python" ] || python3.13 -m venv "$D/$1"; "$D/$1/bin/python" -m pip install -q "${@:2}"; }
apt-get update -qq || true
DEBIAN_FRONTEND=noninteractive apt-get install -y -qq ffmpeg libegl1 libgl1 \
  libegl-mesa0 libgl1-mesa-dri mesa-vulkan-drivers >/dev/null
venv voz kokoro-onnx soundfile & a=$!
venv blender bpy==5.2.6 & b=$!
baja kokoro-v1.0.onnx & c=$!
baja voices-v1.0.bin & d=$!
wait $a; wait $b; wait $c; wait $d
cat > /usr/local/bin/blender <<'BL'
#!/bin/bash
# Blender (modulo oficial bpy). Uso: blender -b -P script.py -- args | --version
PY=/opt/animaciones/blender/bin/python; script=
while [ $# -gt 0 ]; do case "$1" in
  --version|-v) exec $PY -c 'import bpy;print("Blender",bpy.app.version_string)';;
  -b|--background) shift;;
  -P|--python) script=$2; shift 2;;
  --) break;;
  *) echo "blender (bpy): opcion no admitida: $1" >&2; exit 2;;
esac; done
[ -n "$script" ] || { echo "Uso: blender -b -P script.py -- args" >&2; exit 2; }
exec $PY "$script" "$@"
BL
chmod +x /usr/local/bin/blender
blender --version
echo "Animaciones: todo listo"
FIN
bash /tmp/instalar-animaciones.sh || echo "Animaciones: la instalacion fallo; la sesion sigue sin ella"
