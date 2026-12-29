"""Junta los cuadros de prueba con su fondo, título y subtítulo para aprobarlos:  python motor/hoja.py CARPETA_DEL_VIDEO [escena,escena]
Resultado: prueba/01-escena.jpg, prueba/02-escena.jpg…"""
import sys,os,json,subprocess,shutil
AQUI=os.path.dirname(os.path.abspath(__file__));P=os.path.abspath(sys.argv[1]);solo=sys.argv[2].split(',') if len(sys.argv)>2 else None;V=json.load(open(os.path.join(P,'video.json'),encoding='utf-8-sig'));D=os.path.join(P,'prueba');ff=shutil.which('ffmpeg') or sys.exit('Falta FFmpeg: mira referencias/instalar.md')
shutil.copy(os.path.join(AQUI,'anton.ttf'),os.path.join(D,'anton.ttf'));sys.stdout.reconfigure(encoding='utf-8',errors='replace')
for i,e in enumerate(V['escenas'],1):
 k=f"{i:02d}-{e['escena']}";d=os.path.join(D,k)
 if solo and e['escena'] not in solo:continue
 C=sorted(x for x in os.listdir(d) if x.endswith('.png') and x[:4].isdigit())[-3:] if os.path.isdir(d) else []
 if not C:print('Sin cuadros de prueba:',k);continue
 c0,c1=e.get('fondo',V.get('fondo',['5FB9FF','DFF4FF']));W=e['texto'].split();n=len(C);F=[];ent=[];sy=e.get('subtitulo_y',V.get('subtitulo_y',1500))/1920;px=lambda tam,largo:round(min(tam,152*22/max(1,largo))/1.733/3)  # mismo tamaño que en unir.py
 for a,c in enumerate(C):
  ent+=['-i',os.path.join(d,c)];w=' '.join(W[a*len(W)//n:][:3]);T=(e.get('titulo') or '').split('|')
  for z,(nom,tx) in enumerate([('s',w)]+[(f't{q}',x) for q,x in enumerate(T) if x]):open(os.path.join(D,f'{nom}{a}.txt'),'w',encoding='utf8').write(tx)
  est="fontfile=anton.ttf:borderw=4:bordercolor=0x0C0D11:x=(w-tw)/2";zt=px(V.get('titulo_tam',139),max([len(x) for x in T]));zs=px(V.get('subtitulo_tam',152),len(w));tit=''.join(f",drawtext=textfile=t{q}{a}.txt:{est}:fontsize={zt}:fontcolor={'0xFFD93B' if q else 'white'}:y={52+46*q}" for q,x in enumerate(T) if x)
  F.append(f"gradients=s=360x640:c0=0x{c0}:c1=0x{c1}:x0=180:y0=0:x1=180:y1=500:d=1:r=1[f{a}];[{a}:v]scale=360:640[v{a}];[f{a}][v{a}]overlay=0:0,drawtext=textfile=s{a}.txt:{est}:fontsize={zs}:fontcolor=white:y={int(640*sy)}-th/2{tit}[o{a}]")
 r=subprocess.run([ff,'-v','error','-y',*ent,'-filter_complex',';'.join(F)+';'+''.join(f'[o{a}]' for a in range(n))+(f'hstack=inputs={n}[z]' if n>1 else 'copy[z]'),'-map','[z]','-frames:v','1','-q:v','3',f'{k}.jpg'],cwd=D,capture_output=True,text=True,encoding='utf8',errors='replace')
 print('Lista:' if not r.returncode else 'FALLÓ '+r.stderr[-400:],os.path.join(D,k+'.jpg'))
for x in os.listdir(D):
 if x.endswith('.txt'):os.remove(os.path.join(D,x))
