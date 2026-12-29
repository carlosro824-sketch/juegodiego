"""Dibuja las escenas de un video.
Prueba rápida (3 cuadros por escena):  blender -b -P motor/render.py -- CARPETA_DEL_VIDEO --prueba [escena,escena]
Final:                                  blender -b -P motor/render.py -- CARPETA_DEL_VIDEO [escena,escena]
Lee video.json y escenas.py de la carpeta del video. Cada función de escenas.py recibe n (número de cuadros) y devuelve g(f)."""
import sys,os,json,time,glob,hashlib
AQUI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,AQUI);sys.dont_write_bytecode=True
import caricatura as K,objetos as O,bpy
a=sys.argv[sys.argv.index('--')+1:];P=os.path.abspath(a[0]);prueba='--prueba' in a;solo=[x for x in a[1:] if not x.startswith('--')];solo=solo[0].split(',') if solo else None
V=json.load(open(os.path.join(P,'video.json'),encoding='utf-8-sig'));sys.path.insert(0,P);import escenas as E
dibujo=b''.join(open(x,'rb').read() for x in sorted(glob.glob(os.path.join(P,'*.py'))))
fps=V.get('cuadros',12);K.PX=O.PX=360 if prueba else V.get('ancho',720);mal=0
for i,e in enumerate(V['escenas']):
 k=f"{i+1:02d}-{e['escena']}"
 if solo and e['escena'] not in solo and k not in solo:continue
 n=max(6,round(e.get('segundos',4)*fps));d=os.path.join(P,'prueba' if prueba else 'cuadros',k);os.makedirs(d,exist_ok=True);t=time.time()
 try:
  g=getattr(E,e['escena'])(n);fs=[int(n*.12),n//2,int(n*.88)] if prueba else range(n);hechos=0
  if prueba:
   for x in os.listdir(d):
    if x.endswith('.png'):os.remove(os.path.join(d,x))
  if not prueba:  # si cambió la escena, su duración o el tamaño, se dibuja de nuevo; si no, continúa donde quedó
   fr=os.path.join(d,'firma.txt');fa=hashlib.md5(dibujo+f'{n}|{K.PX}|{fps}'.encode()).hexdigest()
   if not os.path.exists(fr) or open(fr).read()!=fa:
    for x in os.listdir(d):
     if x.endswith('.png'):os.remove(os.path.join(d,x))
    open(fr,'w').write(fa)
  for f in fs:
   r=os.path.join(d,f'{f+1:04d}.png')
   if not prueba and os.path.exists(r):continue
   g(f);bpy.context.view_layer.update();bpy.context.scene.render.filepath=r;bpy.ops.render.render(write_still=True);hechos+=1
  if not prueba:
   for x in os.listdir(d):
    if x.endswith('.png') and int(x[:4])>n:os.remove(os.path.join(d,x))
  print(f'LISTA {k}: {hechos} cuadros, {(time.time()-t)/max(1,hechos):.1f} s cada uno',flush=True)
 except Exception as x:
  import traceback;mal+=1;print(f'ERROR en {k}: {x}');traceback.print_exc()
print('TERMINADO',f'con {mal} error(es)' if mal else 'sin errores',flush=True)
