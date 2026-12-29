"""Crea la voz de cada escena y mide cuánto dura:  python motor/voz.py CARPETA_DEL_VIDEO [--rehacer]
Usa el Python de la carpeta .voz (mira referencias/instalar.md). Voz gratuita Kokoro: se descarga una sola vez (unos 340 MB) y después funciona sin internet.
En video.json: "voz": "em_alex" o "em_santa" (masculinas), "ef_dora" (femenina); "velocidad": 1.0.
Si ya existen voz/01.wav, voz/02.wav… grabadas o hechas con tu propia voz, las respeta y solo mide su duración."""
import sys,os,json,wave,urllib.request
P=os.path.abspath(sys.argv[1]);rehacer='--rehacer' in sys.argv;J=os.path.join(P,'video.json');V=json.load(open(J,encoding='utf-8-sig'));D=os.path.join(P,'voz');os.makedirs(D,exist_ok=True)
sys.stdout.reconfigure(encoding='utf-8',errors='replace');_k=None
SITIO='https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'
def modelo(nombre,mb):
 """busca el archivo de la voz; si no está, lo descarga junto a este programa"""
 for c in(os.path.join(os.path.dirname(os.path.abspath(__file__)),'voces'),os.path.join(os.getcwd(),'.voz','voces'),os.path.expanduser('~/.cache/hyperframes/tts/models'),os.path.expanduser('~/.cache/hyperframes/tts/voices')):
  if os.path.exists(os.path.join(c,nombre)):return os.path.join(c,nombre)
 d=os.path.join(os.getcwd(),'.voz','voces');os.makedirs(d,exist_ok=True);r=os.path.join(d,nombre);print(f'Descargando la voz gratuita ({mb} MB)…',flush=True);urllib.request.urlretrieve(SITIO+nombre,r+'.parte');os.replace(r+'.parte',r);return r
def hablar(texto,salida):
 global _k
 if _k is None:
  try:from kokoro_onnx import Kokoro
  except ImportError:sys.exit('Falta la voz. Corre este programa con el Python de la carpeta .voz: mira «Voz» en referencias/instalar.md')
  _k=Kokoro(modelo('kokoro-v1.0.onnx',310),modelo('voices-v1.0.bin',27))
 import numpy as np
 y,r=_k.create(texto,voice=V.get('voz','em_alex'),speed=float(V.get('velocidad',1.0)),lang='es');y=(np.clip(y,-1,1)*32767).astype('<i2')
 with wave.open(salida,'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(r);w.writeframes(y.tobytes())
for i,e in enumerate(V['escenas']):
 w=os.path.join(D,f'{i+1:02d}.wav');marca=w[:-4]+'.txt';clave=f"{V.get('voz','em_alex')}|{V.get('velocidad',1.0)}|{e['texto']}"
 if not os.path.exists(w) or rehacer or (os.path.exists(marca) and open(marca,encoding='utf8').read()!=clave):
  hablar(e['texto'],w);open(marca,'w',encoding='utf8').write(clave)
 with wave.open(w) as q:s=q.getnframes()/q.getframerate()
 e['voz_segundos']=round(s,3);e['segundos']=round(s+e.get('pausa',.35),3);print(f"{i+1:02d} {e['escena']}: {s:.1f} s",flush=True)
json.dump(V,open(J,'w',encoding='utf8'),ensure_ascii=False,indent=1);print('Duración total:',round(sum(e['segundos'] for e in V['escenas']),1),'segundos')
