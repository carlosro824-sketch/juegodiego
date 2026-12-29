#!/bin/bash
# Instala lo necesario para la skill en Linux / Claude Code en la nube. Se puede repetir sin problema.
# Uso, desde la raíz del proyecto:  bash .claude/skills/animaciones-virales/instalar-nube.sh
set -euo pipefail
RAIZ=$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd); cd "$RAIZ"

# FFmpeg y gráficos por software (Blender los necesita sin tarjeta gráfica)
if ! command -v ffmpeg >/dev/null || ! ldconfig -p | grep -q libEGL.so.1 || ! ls /usr/share/vulkan/icd.d/lvp* >/dev/null 2>&1; then
  apt-get update -qq
  DEBIAN_FRONTEND=noninteractive apt-get install -y -qq ffmpeg libegl1 libgl1 libegl-mesa0 libgl1-mesa-dri mesa-vulkan-drivers
fi

# Voz (el modelo, unos 340 MB, lo descarga motor/voz.py la primera vez)
[ -x .voz/bin/python ] || python3 -m venv .voz
.voz/bin/python -c 'import kokoro_onnx, soundfile' 2>/dev/null || .voz/bin/python -m pip install -q kokoro-onnx soundfile

# Blender 5 como módulo oficial de PyPI (requiere Python 3.13)
[ -x .blender/bin/python ] || python3.13 -m venv .blender
.blender/bin/python -c 'import bpy' 2>/dev/null || .blender/bin/python -m pip install -q bpy==5.2.6

cat > /usr/local/bin/blender <<FIN
#!/bin/bash
# "blender" sobre el módulo oficial bpy: admite  -b -P script.py -- args  y  --version
PY=$RAIZ/.blender/bin/python
script=
while [ \$# -gt 0 ]; do case "\$1" in
 --version|-v) exec "\$PY" -c 'import bpy;print("Blender",bpy.app.version_string)';;
 -b|--background) shift;;
 -P|--python) script=\$2; shift 2;;
 --) break;;
 *) echo "blender (bpy): opción no admitida: \$1" >&2; exit 2;;
esac; done
[ -n "\$script" ] || { echo "Uso: blender -b -P script.py -- args" >&2; exit 2; }
exec "\$PY" "\$script" "\$@"
FIN
chmod +x /usr/local/bin/blender
blender --version; ffmpeg -version | head -1
echo "Todo listo."
