"""Cuatro escenas de ejemplo hechas con caricatura.py. Cópialas y cámbialas. Cada una arma la escena y devuelve g(f), que la mueve cuadro a cuadro."""
from caricatura import *
import caricatura as K
def torre(n=60):
 total=n
 borde(.045)
 montar(pos=(0,1.6,21),mira=(0,1.4,0),lente=31,sol=(-.6,.9,.75));Y0=-4.95
 pi=toon('D9CDB8',pon=lambda t,A,B_,h:losas(t,A,B_,h));o=b.data.meshes.new('P');o.from_pydata([(-60,Y0,-70),(60,Y0,-70),(60,Y0,25),(-60,Y0,25)],[],[(3,2,1,0)]);q=b.data.objects.new('P',o);s.collection.objects.link(q);q.data.materials.append(pi)
 suelo([(-60,-26),(60,-26),(60,-80),(-60,-80)],Y0-.2,Y0+.12,mat('7CCB4E'),mat('4E9E36'))
 # torre: cuatro patas curvas con celosía
 F=mat('B8793A');F2=mat('9A5F2A');borde(.05);T0=-21;E=1.0
 perf=lambda v:(6.6*(1-v)**2.3+.32)*E
 H=25.0;L=[]
 def barra(a,c,g,mt):
  a,c=Ve(a),Ve(c);d=c-a;o=caja(tuple((a+c)/2),(g,d.length,g),mt,.0);o.rotation_euler=d.to_track_quat('Y','Z').to_euler();return o
 K=[0,.055,.11,.165,.22,.29,.36,.43,.51,.6,.7,.8,.9]
 for sx in(-1,1):
  for sz in(-1,1):
   for i in range(len(K)-1):
    a,c=K[i],K[i+1];ra,rc=perf(a),perf(c);wa,wc=max(.0,1.15*(1-a*2.1)),max(.0,1.15*(1-c*2.1));ya,yc=Y0+H*a,Y0+H*c
    P=lambda r,w,y,dx,dz:(sx*(r-dx*w),y,T0+sz*(r-dz*w))
    for dx,dz in((0,0),(1,0),(0,1)):
     if wa<=.02 and (dx or dz):continue
     barra(P(ra,wa,ya,dx,dz),P(rc,wc,yc,dx,dz),.22 if a<.5 else .17,F)
    if wa>.1 and sz>0:barra(P(ra,wa,ya,0,0),P(rc,wc,yc,1,0),.12,F2);barra(P(ra,wa,ya,1,0),P(rc,wc,yc,0,0),.12,F2)
    if wa<=.1 and sx>0 and sz>0:
     barra((-ra,ya,T0+ra),(rc,yc,T0+rc),.1,F2);barra((ra,ya,T0+ra),(-rc,yc,T0+rc),.1,F2)
 for v,h,ex in((.22,.75,.35),(.43,.55,.28),(.9,.4,.32)):r=perf(v)+ex;caja((0,Y0+H*v,T0),(2*r,h,2*r),F,.06);caja((0,Y0+H*v+h*.6,T0),(2*r+.3,.14,2*r+.3),F2,.03)
 for i in range(15):
  a=m.pi*i/14;a2=m.pi*(i+1)/14
  if i<14:R=perf(.055)-1.0;barra((-R*m.cos(a),Y0+H*.055+2.7*m.sin(a),T0+perf(.12)),(-R*m.cos(a2),Y0+H*.055+2.7*m.sin(a2),T0+perf(.12)),.2,F)
 cil((0,Y0+H*.985,T0),.22,2.0,F,X90,.02,.08);bola((0,Y0+H*.94,T0),.42,F)
 borde(.045)
 for i,(x,zz,e) in enumerate(((-9.5,-15,1.5),(9.6,-14,1.6),(-6.6,-9,1.05),(6.9,-8.5,1.1),(-13,-19,1.6),(13,-20,1.7))):arbol(x,Y0,zz,e,i*7)
 for x in(-4.6,4.7):cil((x,Y0+1.7,-6),.09,3.4,mat('2B2F3A'),X90,.02);bola((x,Y0+3.55,-6),.34,mat('FFF1B0',emi=.5));cil((x,Y0+.15,-6),.26,.3,mat('2B2F3A'),X90,.04)
 # el vendedor
 R,Hh,C,A1,A2,T=muneco(piel='F3BE94',ropa='2F3A5F',pant='252B40',zap='15161C',ceja='2A1A14');BI=mat('2A1A14');S1=mat('15161D');RO=mat('E3202C');BL=mat('FFFFFF')
 pega([cil((0,1.35,-.1),2.25,.16,S1,X90,.05),cil((0,2.5,-.15),1.42,2.3,S1,X90,.12,1.55),cil((0,1.68,-.15),1.50,.42,RO,X90,.02)]+[tubo([(0,-.42,1.74),(x*.35,-.36,1.78),(x*.72,-.50,1.62),(x*.98,-.22,1.42)],.11,BI) for x in(-1,1)]+[toro((.64,.24,1.72),.60,.05,mat('FFC61A')),tubo([(1.2,.1,1.6),(1.5,-.6,1.3),(1.35,-1.3,1.1)],.025,mat('FFC61A'))],Hh)
 pega([caja((0,-1.8,.80),(1.0,1.1,.2),BL,.08)]+[caja((x*.24,-1.42,.98),(.42,.30,.18),RO,.07,(0,0,x*.35)) for x in(-1,1)]+[bola((0,-1.42,1.05),.12,RO)]+[bola((0,-2.35-.4*i,.93),.08,mat('FFC61A')) for i in range(3)],R)
 R.scale=(.80,)*3
 # cartel
 V=vacio((2.35,-3.0,1.6));V.scale=(.84,)*3;pega([caja((0,-.9,-.1),(.22,3.6,.22),mat('8A5A2B'),.03),caja((0,.7,.05),(3.5,1.75,.2),BL,.1),caja((0,.7,.0),(3.75,2.0,.16),RO,.12)],V);texto('SE',(0,1.08,.18),.72,mat('15161D'),pa=V);texto('VENDE',(0,.40,.18),.80,RO,pa=V);V.rotation_euler=(0,-.22,-.05)
 VB=mat('8ED89A');VO=mat('2E8B4A');BB=[];random.seed(11)
 for i in range(30):
  me=b.data.meshes.new('B');n=8;v=[(1.0*(j/n-.5),.48*(k-.5),.10*m.sin(j*1.1+i)) for k in(0,1) for j in range(n+1)];me.from_pydata(v,[],[(j,j+1,n+2+j,n+1+j) for j in range(n)]);o=b.data.objects.new('B',me);s.collection.objects.link(o);o.data.materials.append(VB);so=o.modifiers.new('S','SOLIDIFY');so.thickness=.03;e=vacio();o.parent=e;c=cil((0,0,.0),.15,.09,VO);c.parent=e;d=[caja((x*.38,0,0),(.10,.30,.09),VO,.02) for x in(-1,1)]
  for x in d:x.parent=e
  BB.append((e,random.uniform(-4.6,4.6),random.uniform(-6,9),random.uniform(-3.5,3.2),random.uniform(0,6),random.uniform(1.6,3.2)))
 def g(f):
  u=f/total;camara((-.5+1.0*u,1.9-.5*u,20.6-2.6*u),(0,1.55,0));R.location=(-1.15,-1.45+.10*abs(m.sin(f*.33)),1.6);R.rotation_euler=(0,.16*m.sin(f*.13),.03*m.sin(f*.33));Hh.rotation_euler=(-.03,.10*m.sin(f*.13+1),.07*m.sin(f*.33))
  C(.35+.45*abs(m.sin(f*.55)),parp(f,(26,)),(.2,.1),((.10,.12),(.10,-.12)),1.05);A1((-2.05,-1.35,.4),(-2.55,.05+.2*m.sin(f*.33),.9));A2((2.05,-1.35,.4),(2.55,.15-.2*m.sin(f*.33),.9));V.rotation_euler.z=-.05+.04*m.sin(f*.33)
  for e,x,y,zz,p,v in BB:e.location=(x+.7*m.sin(f*.06+p),((y-v*f/30*1.5+6)%15)-6,zz);e.rotation_euler=(.6+.8*m.sin(f*.11+p),p+f*.05,.7*m.sin(f*.09+p))
 return g
def puente(n=60):
 total=n
 borde(.045)
 AG.clear();montar(pos=(7,15,19),mira=(0,0,0),lente=33,sol=(-.7,1.0,.35));borde(.05)
 RA=3.25;n=72;me=b.data.meshes.new('A');v=[(r*m.cos(2*m.pi*i/n),0,r*m.sin(2*m.pi*i/n)) for r in(RA,60) for i in range(n)];me.from_pydata(v,[],[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)]);o=b.data.objects.new('A',me);s.collection.objects.link(o);W=toon('1C7FE0',pon=agua);o.data.materials.append(W)
 PA=mat('6CC644');PS=toon('6CC644',pon=ruidoso('57B437',.9,3));TI=mat('A9713A');random.seed(2)
 ond=lambda a,c,k:[(a+.55*m.sin(i*.9+k)+.25*m.sin(i*2.1),c+i*1.6) for i in range(26)]
 iz=ond(-8.4,-26,0);suelo(iz+[(-60,14),(-60,-26)],-3,.95,PS,TI);de=ond(9.4,-26,2);suelo(de+[(60,14),(60,-26)],-3,.95,PS,TI);suelo([(-60,-24),(60,-24),(60,-60),(-60,-60)],-3,1.2,PS,TI)
 for i in range(26):
  for q,sg in((iz,1),(de,-1)):
   if random.random()<.75:x,zz=q[i];roca((x+sg*random.uniform(.1,.8),-.05,zz),random.uniform(.25,.55),mat(random.choice(('B9B4A8','9C968A','CFC7B4'))),i*3+sg)
 for i,(x,zz,e) in enumerate(((-11,-9,1.25),(-13.5,-4,1.5),(-10.6,2,1.05),(12.2,-11,1.4),(14.5,-5,1.5),(-15,-14,1.7),(12.5,4.5,1.1),(-4,-27,1.6),(3,-28,1.8),(8,-26,1.5))):arbol(x,.95,zz,e,i*5)
 # ataguía: anillo de tablestacas
 AC=[mat('8C99AD'),mat('A9B5C6')];NT=44
 for i in range(NT):
  a=2*m.pi*i/NT;r=RA+(.10 if i%2 else -.06);o=caja((r*m.cos(a),-.35,r*m.sin(a)),(.16,4.3,.50),AC[i%2],.02);o.rotation_euler=(0,-a,0)
 toro((0,1.05,0),RA+.12,.13,mat('E3202C'),X90);toro((0,.35,0),RA-.22,.12,mat('E3202C'),X90)
 fo=cil((0,-2.55,0),RA,.3,toon('A9713A',pon=ruidoso('8C5A2B',1.6,3)),X90,0);AD=cil((0,0,0),RA-.05,.06,W,X90,0)
 GR=mat('CFD2D8');co=caja((0,0,0),(1.9,1,1.9),GR,.10);za=caja((0,-2.15,0),(3.0,.7,3.0),mat('B9BDC6'),.08);VR=mat('B4552D');va=[cil((x*.62,0,zz*.62),.05,2.0,VR,X90,0) for x in(-1,0,1) for zz in(-1,0,1)]
 OB=[obrero((1.7,-2.0,1.5)),obrero((-1.9,-2.0,1.2),'FFFFFF','1F55FF'),obrero((-10.0,1.2,.5),e=.62),obrero((-1.6,1.55,3.3),'FFFFFF',e=.55)]
 caja((-1.6,1.18,3.45),(3.0,.14,1.0),mat('D9A05B'),.02)
 # bomba y chorro
 BZ=mat('FFC61A');bo=caja((3.9,1.2,1.4),(1.5,.9,1.0),BZ,.12);caja((3.9,.72,1.4),(1.9,.16,1.4),mat('2B2F3A'),.03);tubo([(1.6,-2.0,1.2),(1.7,.4,1.2),(2.2,2.0,1.3),(3.3,1.8,1.4),(3.7,1.3,1.4)],.20,mat('23262F'));tubo([(4.5,1.35,1.5),(5.2,1.8,1.7),(5.8,1.55,1.9)],.20,mat('23262F'));CH=[bola((0,0,0),.22,mat('BFEBFF',emi=.5)) for _ in range(14)]
 # tramo terminado
 for x,zz in((6.9,-8.2),(1.2,-10.8)):caja((x,1.4,zz),(1.5,5.6,1.5),GR,.1);caja((x,4.1,zz),(3.4,.7,2.0),GR,.1)
 tb=caja((8.4,4.85,-7.55),(17.5,.8,3.4),mat('E4E6EB'),.06);tb.rotation_euler=(0,.43,0);tb2=caja((8.4,5.28,-7.55),(17.5,.1,3.0),mat('3B3F4B'),0);tb2.rotation_euler=(0,.43,0)
 for k in range(9):l=caja((8.4+(k-4)*1.9*m.cos(.43),5.36,-7.55-(k-4)*1.9*m.sin(.43)),(.95,.04,.16),mat('FFD93B'),0);l.rotation_euler=(0,.43,0)
 # grúa
 GX,GZ=-7.2,-4.6;GY=mat('FFC61A');borde(.04);caja((GX,.9,GZ),(2.4,.6,2.4),GR,.06)
 for sx in(-1,1):
  for sz in(-1,1):caja((GX+sx*.42,5.7,GZ+sz*.42),(.15,9.6,.15),GY,0)
 for k in range(10):
  for sx,rz in((1,.72),(-1,-.72)):o=caja((GX,1.55+k*.92,GZ+.42),(.10,1.22,.10),GY,0);o.rotation_euler=(0,0,rz if k%2 else -rz);break
  caja((GX,1.1+k*.92,GZ+.42),(.95,.1,.1),GY,0)
 J=vacio((GX,10.6,GZ));pega([caja((0,-.1,0),(1.1,1.1,1.1),GY,.08),caja((0,.0,.62),(.75,.6,.3),mat('BFE6FF'),.05),caja((4.6,.5,0),(9.6,.16,.16),GY,0),caja((4.6,1.15,0),(9.0,.12,.12),GY,0),caja((-1.9,.5,0),(3.2,.2,.5),GY,0),caja((-3.0,.0,0),(1.1,1.1,.9),mat('8C99AD'),.08)]+[caja((.6+k*.9,.82,0),(.09,.85,.09),GY,0,(0,0,.6 if k%2 else -.6)) for k in range(10)],J)
 cb=cil((0,0,0),.035,1,mat('15161D'),X90,0);JA=vacio();pega([cil((x*.55,0,zz*.55),.05,2.2,VR,X90,0) for x in(-1,0,1) for zz in(-1,0,1)]+[caja((0,y,0),(1.3,.07,1.3),VR,0) for y in(-.8,0,.8)],JA)
 B0=vacio();pega([caja((0,.25,0),(1.5,.6,3.4),RJ:=mat('E3202C'),.25),caja((0,.55,0),(1.2,.2,3.0),mat('F3E7DA'),.08),caja((0,1.05,-.5),(1.0,.9,1.1),mat('FFFFFF'),.12),caja((0,1.15,.08),(.8,.4,.06),mat('6EC6FF'),.02)],B0);B0.scale=(1.05,)*3
 def g(f):
  u=f/total;q=min(1,u/.42);q=q*q*(3-2*q);k=max(0,min(1,(u-.40)/.52));k=k*k*(3-2*k)
  camara((6.4-2.2*u,15.4-1.4*u,18.6-2.2*u),(-.1,.45*u,-.6));AD.location.y=-.02-2.42*q;AD.hide_render=q>.985
  h=.05+4.6*k;co.scale=(1,h,1);co.location.y=-1.85+h/2;co.hide_render=k<.01;za.hide_render=q<.7;za.location.y=-2.15
  for i in va:i.location.y=-1.85+h+.55;i.hide_render=q<.8
  for w,l in AG:w.default_value=f*.035;l.default_value=(0,0,f*.03)
  for i,c in enumerate(CH):t=(f/20+i/14)%1;c.location=(5.8+1.9*t,1.55+1.3*t-3.4*t*t,1.95+.35*t+.08*m.sin(i*5));c.scale=((.6+.8*t),)*3;c.hide_render=u>.55
  a=-.36+.46*u;J.rotation_euler=(0,-a,0);x=GX+8.3*m.cos(a);zz=GZ+8.3*m.sin(a);yy=5.6-1.0*u+.05*m.sin(f*.3);JA.location=(x+.10*m.sin(f*.16),yy,zz);JA.rotation_euler=(0,.5*u,.05*m.sin(f*.16));cb.location=(x,(11.0+yy+1.1)/2,zz);cb.scale=(1,1,(11.0-yy-1.1))
  for i,o in enumerate(OB):o.rotation_euler=(0,.5*m.sin(f*.12+i*2)+(.4 if i else -.7),0);o.location.y=(-2.05 if i<2 else (1.2 if i==2 else 1.5))+.10*abs(m.sin(f*.4+i));
  for o in OB[:2]:o.scale=((.5 if q>.93 else .001),)*3
  B0.location=(4.3-.2*u,-.05+.07*m.sin(f*.2),8.6-3.2*u);B0.rotation_euler=(.03*m.sin(f*.2),.35,.04*m.sin(f*.17))
 return g
def tierra(n=60):
 total=n
 borde(.045)
 montar(pos=(0,0,22),mira=(0,0,0),lente=31,sol=(-.6,.75,.95));borde(.05);R0=4.15;G=vacio()
 CO=toon('2C86E8',pon=ruidoso('58BF45',.42,3,.50,.53));es=bola((0,0,0),R0,CO)
 me=es.data;import bmesh;bm=bmesh.new();bm.from_mesh(me);bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,0),plane_no=(0,0,1),clear_outer=True);bm.to_mesh(me);bm.free();pega([es],G)
 for r,h,zz,em in((4.13,'7A4A24',0,0),(3.86,'B0522A',.03,0),(3.35,'E8622A',.06,0),(2.55,'FF8A1F',.09,.5),(1.62,'FFC21A',.12,.5),(.86,'FFF3B0',.15,.5)):pega([cil((0,0,zz),r,.05,mat(h,emi=em) if em else toon(h,pon=ruidoso(dict([('7A4A24','8C5A30'),('B0522A','C4622F'),('E8622A','F2772E')])[h],.9,3)),(0,0,0),.0)],G)
 random.seed(5)
 for i in range(26):a=random.uniform(0,6.28);r=random.uniform(2.7,3.7);pega([roca((r*m.cos(a),r*m.sin(a),.10),random.uniform(.07,.16),mat(random.choice(('5E3418','D9824A','8C3F1E'))),i,(1,1,.4))],G)
 TU=[caja((0,0,.17),(1.15,2*R0+.1,.05),mat('1B1420'),0),caja((-.62,0,.24),(.14,2*R0+.5,.22),mat('C9CED8'),.02),caja((.62,0,.24),(.14,2*R0+.5,.22),mat('C9CED8'),.02)];pega(TU+[caja((x*.62,y*(R0+.18),.26),(.42,.26,.42),mat('FFC61A'),.05) for x in(-1,1) for y in(-1,1)],G)
 LU=[caja((x*.50,y,.24),(.06,.34,.06),mat('7DF0FF',emi=.5),0) for x in(-1,1) for y in(-3.4,-2.5,-1.6,1.6,2.5,3.4)];pega(LU,G)
 def sobre(a,L):e=vacio((R0*m.sin(a),R0*m.cos(a),-.35),G);e.rotation_euler=(0,0,-a);pega(L,e);return e
 def casa(c,t):return [caja((0,.36,0),(.95,.8,.8),mat(c),.04),cil((0,1.05,0),.86,.65,mat(t),(-m.pi/2,m.pi/4,0),0,.02),caja((0,.24,.42),(.24,.46,.05),mat('6B3F1E'),.02),caja((.28,.48,.42),(.2,.2,.05),mat('BFE6FF'),.02)]
 def pino():return [cil((0,.2,0),.09,.5,mat('8A5A2B'),X90,0)]+[cil((0,.55+.38*i,0),.48-.11*i,.6,mat(('2F9E44','3DB554','55C968')[i]),(-m.pi/2,0,0),0,.03) for i in range(3)]
 def palma():return [tubo([(0,0,0),(.08,.5,0),(.22,1.05,0)],.07,mat('A9713A'))]+[tubo([(.22,1.05,0),(.22+.42*m.cos(q),1.28,.3*m.sin(q)),(.22+.78*m.cos(q),.98,.5*m.sin(q))],.07,mat('4CB944')) for q in(0,1.05,2.1,3.14,4.2,5.25)]
 def edif(h,c):return [caja((0,h/2,0),(.62,h,.6),mat(c),.03)]+[caja((x*.15,.25+.28*k,.31),(.13,.15,.04),mat('FFF1B0',emi=.5),0) for k in range(int(h/.28)-1) for x in(-1,1)]
 for a,L in((.40,casa('FFF3E2','E3202C')),(.66,pino()),(.86,pino()),(1.12,edif(1.5,'6C7BD9')),(1.30,edif(1.1,'FF8AA8')),(1.48,edif(1.9,'36B5C9')),(1.75,pino()),(2.05,casa('BFE6FF','1F55FF')),(2.35,palma()),(2.65,palma()),(-.42,pino()),(-.62,casa('FFE08A','8B3DFF')),(-.90,pino()),(-1.15,palma()),(-1.5,edif(1.3,'FFB45A')),(-1.68,edif(1.8,'8C99AD')),(-1.95,pino()),(-2.2,pino()),(-2.5,casa('FFF3E2','10A37F')),(-2.78,pino())):sobre(a,L)
 K=vacio();S=mat('F2B48C');AM=mat('1F9BFF');DD=vacio((0,0,0),K);pega([bola((0,.50,-.07),.37,mat('3A1F12')),bola((0,.40,.08),.32,S)]+[bola((x*.16,.74,.16),.13,mat('3A1F12')) for x in(-1,0,1)]+[bola((x*.10,.46,.38),.055,mat('111218')) for x in(-1,1)]+[bola((0,.33,.39),.07,mat('5A0F1C')),caja((0,-.10,0),(.42,.48,.32),AM,.12)]+[tubo([(x*.18,.02,0),(x*.42,.30,.05),(x*.50,.66,.05)],.075,AM) for x in(-1,1)]+[bola((x*.50,.70,.05),.10,S) for x in(-1,1)]+[tubo([(x*.12,-.32,0),(x*.20,-.52,0),(x*.26,-.72,.08)],.08,mat('22252E')) for x in(-1,1)]+[bola((x*.27,-.76,.12),.12,mat('FFFFFF')) for x in(-1,1)],DD);K.scale=(1.12,)*3
 ST=[caja((0,0,0),(.05,1,.05),mat('FFFFFF',emi=.5,alfa=.7),0) for _ in range(6)];LN=vacio((0,0,-9));pega([roca((5.2,6.6,0),.85,mat('D9DCE4'),4,(1,1,1),3,.03)]+[bola((5.2+x,6.6+y,.72),r,mat('B4B9C6'),(1,1,.3)) for x,y,r in((-.25,.2,.2),(.3,-.15,.26),(.05,.45,.12))],LN)
 def g(f):
  u=f/total;camara((-3.2+4.6*u,1.8-.8*u,21.6-2.2*u),(0,.15,0));G.rotation_euler=(0,0,0)
  t=max(0,(u-.10)/.90);y=(R0+1.0)*m.cos(min(1,t*1.02)*m.pi) if t>0 else R0+1.0+.35*m.sin(u/.10*m.pi);K.location=(0,y,.62);DD.rotation_euler=(0,.4*m.sin(f*.2),(.25*m.sin(f*.45)));v=m.sin(min(1,t)*m.pi)
  for i,o in enumerate(ST):o.hide_render=v<.25;o.location=((-1)**i*(.16+.10*(i//2)),y+1.0+.5*v+.22*i,.5);o.scale=(1,.4+1.5*v,1)
 return g
def gato(n=60):
 """«¿Por qué los gatos caen de pie?»: cae de cabeza, gira en el aire y aterriza"""
 montar(pos=(0,1.2,21),mira=(0,.6,0),lente=34);piso('7CCB4E');nb=nubes();g_=Animal(tam=.86)
 for x,zz,e in((-6,-7,1.4),(6.2,-8,1.6),(-9,-12,1.8),(9.5,-13,1.9)):arbol(x,-5.2,zz,e,int(x*3))
 def g(f):
  u=f/n;gi=suave((u-.10)/.38);ca=suave((u-.05)/.50)
  g_.ir(0,7.0*(1-ca),0,.4*m.sin(gi*m.pi),m.pi*(1-gi));g_.pose(f,'cae' if ca<1 else 'feliz')
  for i,o in enumerate(nb):o.location.y+=.05*(1-ca)
 return g
