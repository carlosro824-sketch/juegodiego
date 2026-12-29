"""Une cuadros, voz, subtítulos y efectos en un MP4 vertical 1080×1920:  python motor/unir.py CARPETA_DEL_VIDEO
Resultado: CARPETA_DEL_VIDEO/video-final.mp4 y revision.jpg (hoja con cuadros para revisar)."""
import sys,os,json,subprocess,shutil
AQUI=os.path.dirname(os.path.abspath(__file__));P=os.path.abspath(sys.argv[1]);V=json.load(open(os.path.join(P,'video.json'),encoding='utf-8-sig'));T=os.path.join(P,'partes');os.makedirs(T,exist_ok=True);fps=V.get('cuadros',12);ff=shutil.which('ffmpeg') or sys.exit('Falta FFmpeg: mira referencias/instalar.md')
shutil.copy(os.path.join(AQUI,'anton.ttf'),os.path.join(T,'anton.ttf'))
def corre(a):
 r=subprocess.run([ff,'-v','error','-y',*a],cwd=T,capture_output=True,text=True,encoding='utf8',errors='replace')
 if r.returncode:sys.exit('FFmpeg falló: '+r.stderr[-900:])
hms=lambda t:f'{int(t//3600)}:{int(t//60)%60:02d}:{t%60:05.2f}'
bgr=lambda h:'&H00'+h[4:6]+h[2:4]+h[0:2]
CLAVE=V.get('color_clave','FFD93B')
TAM=V.get('subtitulo_tam',152);TIT=V.get('titulo_tam',139)
cabe=lambda tam,largo:int(min(tam,152*22/max(1,largo)))  # achica solo las frases que no caben a lo ancho
CAB=f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Anton,152,&H00FFFFFF,&H00FFFFFF,&H00110D0C,&H64000000,0,0,0,0,100,100,1,0,1,9,4,5,70,70,0,1
Style: Tit,Anton,139,&H00FFFFFF,&H00FFFFFF,&H00110D0C,&H64000000,0,0,0,0,100,100,1,0,1,9,4,8,60,60,130,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
def subtitulos(e,i):
 """tres palabras a la vez; la que se dice va en color. El tiempo se reparte según el largo de cada palabra."""
 W=e['texto'].split();peso=[len(w.strip('.,;:¿?¡!«»'))+2.2+(3.2 if w[-1] in '.?!…' else 1.8 if w[-1] in ',;:' else 0) for w in W];s=e['voz_segundos'];tot=sum(peso);t=.05;I=[]
 for w,p in zip(W,peso):I.append((w,t,t+p/tot*(s-.08)));t+=p/tot*(s-.08)
 G=[];g=[]
 for x in I:
  g.append(x)
  if len(g)==3 or x[0][-1] in '.?!…,;:' or sum(len(q[0]) for q in g)>15:G.append(g);g=[]
 if g:G.append(g)
 L=[];y=e.get('subtitulo_y',V.get('subtitulo_y',1500))
 for a,g in enumerate(G):
  for b,(w,t0,t1) in enumerate(g):
   fin=g[b+1][1] if b+1<len(g) else (G[a+1][0][1] if a+1<len(G) else e['segundos']);tx=' '.join((f"{{\\c{bgr(CLAVE)}&\\fscx108\\fscy108}}{q[0]}{{\\c&HFFFFFF&\\fscx100\\fscy100}}" if c==b else q[0]) for c,q in enumerate(g))
   L.append(f'Dialogue: 1,{hms(t0)},{hms(fin)},Sub,,0,0,0,,{{\\fs{cabe(TAM,len(' '.join(q[0] for q in g)))}\\pos(540,{y})}}{tx}')
 if e.get('titulo'):
  a=e['titulo'].split('|');tx='\\N'.join([a[0]]+[f'{{\\c{bgr(CLAVE)}&}}{x}' for x in a[1:]]);L.append(f"Dialogue: 2,{hms(0)},{hms(e['segundos'])},Tit,,0,0,0,,{{\\fs{cabe(TIT,max(len(x) for x in a))}\\fad(120,0)\\fscx70\\fscy70\\t(0,160,\\fscx104\\fscy104)\\t(160,240,\\fscx100\\fscy100)}}{tx}")
 open(os.path.join(T,f'{i:02d}.ass'),'w',encoding='utf8').write(CAB+'\n'.join(L)+'\n')
N=[]
for i,e in enumerate(V['escenas'],1):
 k=f"{i:02d}-{e['escena']}";d=os.path.join(P,'cuadros',k);s=e['segundos']
 if not os.path.isdir(d):sys.exit(f'Faltan los cuadros de {k}: corre motor/render.py')
 subtitulos(e,i);c0,c1=e.get('fondo',V.get('fondo',['5FB9FF','DFF4FF']))
 # sonido de cambio (viento corto) y un «pop» para el título, hechos con FFmpeg: no llevan derechos de nadie
 fx=f"anoisesrc=d=0.42:c=pink:a=0.5:r=48000,bandpass=f=900:w=700,afade=t=in:d=0.12,afade=t=out:st=0.14:d=0.28,volume={.0 if i==1 else .55}[aire];sine=f=520:d=0.09:r=48000,asetrate=48000*1.0,afade=t=out:st=0.015:d=0.07,volume={.30 if e.get('titulo') else 0},adelay=60[pop]"
 corre(['-framerate',str(fps),'-i',os.path.join(d,'%04d.png'),'-i',os.path.join(P,'voz',f'{i:02d}.wav'),'-filter_complex',
  f"gradients=s=1080x1920:c0=0x{c0}:c1=0x{c1}:x0=540:y0=0:x1=540:y1=1500:speed=0.00001:r=30:d={s}[f];[0:v]fps=30,scale=1080:1920:flags=lanczos,tpad=stop_mode=clone:stop_duration=2[v];[f][v]overlay=0:0:shortest=0,trim=duration={s},ass={i:02d}.ass:fontsdir=.,format=yuv420p[o];{fx};[1:a]aresample=48000,aformat=channel_layouts=mono,apad=whole_dur={s}[z];[z][aire][pop]amix=inputs=3:duration=first:normalize=0,atrim=duration={s},aformat=channel_layouts=stereo[a]",
  '-map','[o]','-map','[a]','-r','30','-c:v','libx264','-preset','medium','-crf','18','-c:a','pcm_s16le',f'{i:02d}.mov']);N.append(f"file '{i:02d}.mov'");print('Unida',k,flush=True)
open(os.path.join(T,'lista.txt'),'w').write('\n'.join(N));F=os.path.join(P,'video-final.mp4')
corre(['-f','concat','-safe','0','-i','lista.txt','-c:v','copy','-af','loudnorm=I=-15:TP=-1.2:LRA=9,aresample=48000','-c:a','aac','-b:a','192k','-movflags','+faststart',F])
dur=sum(e['segundos'] for e in V['escenas']);corre(['-i',F,'-vf',f"fps={min(12,24/dur*1)}:round=down,scale=270:-1,tile=6x4:padding=6",'-frames:v','1','-q:v','3',os.path.join(P,'revision.jpg')])
print('VIDEO LISTO:',F,f'· {dur:.1f} segundos')
