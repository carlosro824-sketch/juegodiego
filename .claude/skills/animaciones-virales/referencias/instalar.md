# Instalar todo lo necesario

Primero revisa qué hay. Instala solo lo que falta, con permiso, y comprueba después de cada paso.

| Programa | Para qué sirve | Comprobar | Windows | Mac |
|---|---|---|---|---|
| Python 3.11 o superior | Une todo | `python --version` | `winget install -e --id Python.Python.3.13` | `brew install python` |
| FFmpeg | Arma el video final | `ffmpeg -version` | `winget install -e --id Gyan.FFmpeg` | `brew install ffmpeg` |
| Blender 5 | Dibuja las escenas | `blender --version` | `winget install -e --id BlenderFoundation.Blender` | `brew install --cask blender` |

- Si `winget` o `brew` no existen, dale a la persona el enlace oficial: python.org, nodejs.org, ffmpeg.org, blender.org.
- Después de instalar abre una terminal nueva, o el programa no aparecerá.
- En Windows, Blender no se agrega solo a la terminal: búscalo en `C:\Program Files\Blender Foundation\Blender 5.x\blender.exe` y usa esa ruta entre comillas.

## Voz

Voz gratuita en español, funciona sin internet después de la primera vez:

```
python -m venv .voz
```
Windows: `.voz\Scripts\python -m pip install kokoro-onnx soundfile`. Mac: `.voz/bin/python -m pip install kokoro-onnx soundfile`.

Corre `motor/voz.py` con el Python de esa carpeta `.voz`. La primera vez descarga la voz (unos 340 MB). Voces: `em_alex` (masculina) y `ef_dora` (femenina).

**Con su propia voz (opcional):** Voicebox, gratuito y de código abierto (voicebox.sh). La persona graba su voz, genera las frases y guarda los audios como `voz/01.wav`, `voz/02.wav`… en el orden de las escenas. `voz.py` los respeta y solo mide cuánto duran.

## HyperFrames y Three.js (opcional)

Para letras animadas, gráficos o mapas. Los muñequitos no lo necesitan. Primero Node.js 22.19 o superior (`node --version`; Windows: `winget install -e --id OpenJS.NodeJS.LTS`; Mac: `brew install node`) y después `npx --yes skills add heygen-com/hyperframes`. HyperFrames ya sabe usar Three.js.

## Prueba final

Copia `motor/ejemplos.py` como guía, haz una escena de prueba de 3 segundos y ábrela. Si se ve, está todo listo.
