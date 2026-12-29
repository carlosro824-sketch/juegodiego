"""objetos.py · Escenas profesionales SIN muñecos: objetos con acabado real, luz de estudio y cámara elevada (Blender 5.x, EEVEE).
Hecho por SantIAgo (santiagovega-ia.vercel.app). Licencia MIT: úsalo gratis, también en tu negocio.
Sirve para explicar trámites, dinero, productos, procesos o qué hay dentro de algo. La guía de uso está en referencias/objetos.md.
Ejes sobre la mesa: x = derecha, z = hacia la persona que mira, y = altura."""
import bpy as b, math as m, os, random, bmesh
from mathutils import Vector as Ve, Matrix
AQUI=os.path.dirname(os.path.abspath(__file__));PX=720;X90=(m.pi/2,0,0);Z90=(0,0,m.pi/2)
AZUL,AMARILLO,VERDE,ROJO,TINTA,GRIS,CLARO,BLANCO='1F55FF','FFC61A','12B886','FF4D5E','10131C','C3CADA','E6EAF3','FFFFFF'
class _E:
 def __getattr__(o,n):return getattr(b.context.scene,n)
s=_E()
def suave(u):u=max(0,min(1,u));return u*u*(3-2*u)
def salida(u):return 1-(1-max(0,min(1,u)))**4
def rebote(u):return 0 if u<=0 else 1-m.exp(-6.5*u)*m.cos(11*u)
def tramo(u,a,d):
 """0 antes de «a», 1 después de «a+d», suave en medio. u va de 0 a 1 durante la escena"""
 return suave((u-a)/d)
def lin(h):
 v=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in v)+(1,)
def mat(h,rug=.42,capa=.3,emi=0,met=0,alfa=1):
 """color hexadecimal; met=.9 y rug=.22 da metal; emi=.5 brilla; alfa=.4 transparente"""
 a=b.data.materials.new(h);a.use_nodes=True;I=a.node_tree.nodes['Principled BSDF'].inputs
 for k,v in(('Base Color',lin(h)),('Roughness',rug),('Coat Weight',capa),('Coat Roughness',.08),('Metallic',met)):I[k].default_value=v
 if emi:I['Emission Color'].default_value=lin(h);I['Emission Strength'].default_value=emi
 if alfa<1:I['Alpha'].default_value=alfa;a.surface_render_method='BLENDED'
 return a
METAL=lambda h='C9CED8':mat(h,.22,.6,met=.9)
ORO=lambda:mat('FFB800',.22,.6,met=.85)
def _nuevo(amb):
 b.ops.wm.read_factory_settings(use_empty=True);c=b.context.scene;c.render.engine='BLENDER_EEVEE'
 for k,v in dict(taa_render_samples=28,use_raytracing=True,use_shadows=True).items():
  try:setattr(c.eevee,k,v)
  except Exception:pass
 r=c.render;r.resolution_x=PX;r.resolution_y=int(PX*16/9/2)*2;r.film_transparent=True;r.image_settings.file_format='PNG';r.image_settings.color_mode='RGBA';c.view_settings.view_transform='Standard'
 w=b.data.worlds.new('W');c.world=w;w.use_nodes=True;n=w.node_tree.nodes['Background'];n.inputs[0].default_value=(1,.985,.96,1);n.inputs[1].default_value=amb
 k=b.data.objects.new('C',b.data.cameras.new('C'));c.collection.objects.link(k);c.camera=k;k.data.sensor_fit='VERTICAL';k.data.clip_end=300
def luz(p,e,t,h=BLANCO,q=(0,0,0)):
 d=b.data.lights.new('L','AREA');d.energy=e;d.size=t;d.color=lin(h)[:3];o=b.data.objects.new('L',d);s.collection.objects.link(o);o.location=p;o.rotation_euler=(Ve(p)-Ve(q)).to_track_quat('Z','Y').to_euler();return o
def _mira(p,q):
 w=(Ve(p)-Ve(q)).normalized();x=Ve((0,1,0)).cross(w).normalized();y=w.cross(x);s.camera.location=p;s.camera.rotation_euler=Matrix((x,y,w)).transposed().to_euler()
def camara_mesa(giro=-.2,alto=19,centro=(0,0,.2)):
 """giro: -.5 a .5. alto: cuánto entra en el cuadro (13 = cerca, 20 = todo)"""
 s.camera.data.ortho_scale=alto;_mira((centro[0]+22*m.sin(giro),19.5,centro[2]+22*m.cos(giro)),centro)
def mesa(color='EAF0FF'):
 """superficie de estudio vista desde arriba, para poner objetos encima. Se ve de x=-4.3 a 4.3 y de z=-11 a 11 con alto=19"""
 _nuevo(.5);s.camera.data.type='ORTHO';s.view_settings.exposure=-.12;luz((-9,16,7),1750,6);luz((10,9,8),520,8,'FFF1D6');luz((0,10,-10),700,6);losa((0,-.55,0),60,60,.3,mat(color,.8,0),.1,0);camara_mesa()
def camara_aire(pos=(0,0,34),mira=(0,0,0)):_mira(pos,mira)
def aire():
 """objeto que flota, para girarlo o desarmarlo. Deja ver el color de «fondo» de video.json: usa colores oscuros. Se ve unos 13 de alto por 7 de ancho"""
 _nuevo(.35);s.camera.data.lens=60;s.view_settings.exposure=.02;luz((-7,9,9),1500,5);luz((8,3,7),650,4,'CFE0FF');luz((0,-7,6),260,6,'FFE3B0');luz((4,8,-8),1500,4,'9FC3FF');camara_aire()
# ---------------------------------------------------------------- piezas
def _fin(o,mt,bis=0,seg=4):
 o.data.materials.clear();o.data.materials.append(mt)
 if bis:q=o.modifiers.new('B','BEVEL');q.width=bis;q.segments=seg;q.limit_method='ANGLE'
 for f in o.data.polygons:f.use_smooth=True
 if bis:o.modifiers.new('N','WEIGHTED_NORMAL')
 return o
def vacio(p=(0,0,0),dentro=None):
 e=b.data.objects.new('E',None);s.collection.objects.link(e);e.location=p;e.parent=dentro;return e
def pega(L,e):
 for o in L:o.parent=e
 return e
def losa(p,ancho,largo,grueso,mt,radio=.2,bis=.03):
 """placa acostada con esquinas redondas: hojas, celulares, botones, tarjetas"""
 b.ops.mesh.primitive_cube_add(location=p);o=b.context.object;o.dimensions=(ancho,grueso,largo);b.ops.object.transform_apply(location=False,rotation=False,scale=True);bm=bmesh.new();bm.from_mesh(o.data);ed=[e for e in bm.edges if abs((e.verts[0].co-e.verts[1].co).normalized().y)>.9];bmesh.ops.bevel(bm,geom=ed,offset=min(radio,ancho*.49,largo*.49),segments=10,affect='EDGES',profile=.5);bm.to_mesh(o.data);bm.free();return _fin(o,mt,bis)
def caja(p,d,mt,r=.08,rot=(0,0,0)):
 b.ops.mesh.primitive_cube_add(location=p);o=b.context.object;o.dimensions=d;b.ops.object.transform_apply(location=False,rotation=False,scale=True);o.rotation_euler=rot;return _fin(o,mt,r,8)
def bola(p,r,mt,esc=(1,1,1)):
 b.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=r,location=p);o=b.context.object;o.scale=esc;return _fin(o,mt)
def cil(p,r,h,mt,rot=X90,bis=.04,r2=None):
 """de pie sobre la mesa por defecto; rot=(0,0,0) lo acuesta mirando a la cámara"""
 if r2 is None:b.ops.mesh.primitive_cylinder_add(vertices=64,radius=r,depth=h,location=p,rotation=rot)
 else:b.ops.mesh.primitive_cone_add(vertices=64,radius1=r,radius2=r2,depth=h,location=p,rotation=rot)
 return _fin(b.context.object,mt,bis)
def toro(p,R,r,mt,rot=X90):
 b.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=64,minor_segments=20,location=p,rotation=rot);return _fin(b.context.object,mt)
def tubo(P,g,mt):
 c=b.data.curves.new('T','CURVE');c.dimensions='3D';q=c.splines.new('NURBS');q.points.add(len(P)-1)
 for a,p in zip(q.points,P):a.co=(*p,1)
 q.use_endpoint_u=True;q.order_u=min(4,len(P));c.resolution_u=24;c.bevel_depth=g;c.bevel_resolution=8;c.use_fill_caps=True;o=b.data.objects.new('T',c);s.collection.objects.link(o);c.materials.append(mt);return o
def texto(t,p,tam,mt,dentro=None,al='LEFT',rot=(-m.pi/2,0,0)):
 """acostado sobre la mesa; rot=(0,0,0) lo pone de frente. al: LEFT, CENTER o RIGHT"""
 c=b.data.curves.new('Tx','FONT');c.body=str(t);c.size=tam;c.align_x=al;c.align_y='CENTER';c.extrude=.012;c.font=b.data.fonts.load(os.path.join(AQUI,'letra.ttf'));o=b.data.objects.new('Tx',c);s.collection.objects.link(o);o.location=p;o.rotation_euler=rot;c.materials.append(mt);o.parent=dentro;return o
def visible(o,k):
 """k de 0 a 1: aparece creciendo. Úsalo en lugar de hide_render cuando el objeto tiene piezas dentro"""
 o.scale=(max(.0001,k),)*3
def caer(o,u,a,d=.2,desde=3):
 """baja hasta su sitio. Guarda su altura la primera vez"""
 if 'y0' not in o:o['y0']=o.location.y
 k=salida((u-a)/d);o.location.y=o['y0']+desde*(1-k)
# ---------------------------------------------------------------- objetos listos (cada uno devuelve su control)
class Hoja:
 """documento con título y filas que se llenan solas. filas = número de 2 a 5, o una lista de palabras cortas"""
 def __init__(o,titulo,sub='',filas=4,color=AZUL,pos=(0,0,0),giro=0):
  T=o.e=vacio(pos);T.rotation_euler.y=giro;F=filas if isinstance(filas,(list,tuple)) else [None]*filas;NE=mat(TINTA,.75,.08);o.f=[];ic=(AMARILLO,VERDE,ROJO,AZUL,'8B5CF6')
  pega([losa((0,-.22,0),7.6,9.6,.34,mat(color,.35,.4),.45,.05),losa((0,.02,.1),6.7,8.6,.12,mat(BLANCO,.55,.15),.18,.02),losa((0,.16,-4.35),2.6,.95,.34,NE,.2,.05),losa((0,.30,-4.55),1.2,.5,.3,mat(GRIS,.6,.1),.16,.05)],T)
  t=min(.74,8.2/max(1,len(titulo)));texto(titulo,(-2.95,.10,-3.15),t,NE,T)
  if sub:texto(sub,(-2.95,.10,-2.45),min(.5,8.4/len(sub)),mat(color,.6,.1),T)
  for i,n in enumerate(F):
   y=-1.45+4.9/max(3.2,len(F))*i;L=[losa((-2.62,.11,y),.62,.62,.06,mat(ic[i%5]),.16,.01),losa((1.75,.10,y),2.2,.62,.05,mat(CLARO,.6,.1),.14,.01)]
   if n:texto(n,(-2.12,.10,y),min(.40,4.4/len(n)),NE,T)
   else:L+=[losa((-1.15,.11,y-.14),1.75,.18,.05,mat(GRIS,.6,.1),.08,0),losa((-1.40,.11,y+.18),1.25,.14,.05,mat(CLARO,.6,.1),.06,0)]
   pega(L,T);v=losa((0,.15,y),1.7,.24,.06,NE,.1,0);v.parent=T;c=vacio((3.05,.15,y),T);pega([tubo([(-.20,0,0),(-.05,0,.17),(.26,0,-.20)],.055,mat(VERDE,.35,.4))],c);o.f.append((v,c))
 def llenar(o,u,a=.14,paso=.11):
  """llena las filas una por una y pone su visto"""
  for i,(v,c) in enumerate(o.f):k=max(.001,tramo(u,a+paso*i,.13));v.scale=(k,1,1);v.location.x=.90+.85*k;visible(c,rebote((u-a-.12-paso*i)*3.2))
class Calculadora:
 def __init__(o,pos=(2.15,0,7.9),giro=-.16,numero='128000'):
  E=o.e=vacio(pos);E.rotation_euler.y=giro;pega([losa((0,0,0),3.1,4.2,.5,mat(TINTA,.6,.2),.34,.07),losa((0,.27,-1.32),2.5,.95,.08,mat('BFE9D8',.25,.6),.12,.01)],E);o.n=[texto(d,(-.98+.39*i,.33,-1.30),.60,mat('0E3B2C',.5,.1),E,'CENTER') for i,d in enumerate(str(numero)[:6])];o.t=[]
  for i in range(16):c=losa((-.96+.64*(i%4),.32,-.42+.62*(i//4)),.50,.46,.22,mat(AMARILLO if i%4==3 else BLANCO if i%2 else CLARO),.12,.03);c.parent=E;o.t.append(c)
 def escribir(o,u,a=.18,paso=.05,f=0):
  for i,t in enumerate(o.n):visible(t,1 if u>=a+paso*i else 0)
  for i,t in enumerate(o.t):t.location.y=.32-.14*max(0,m.sin(f*.9+i*2.4))*(1 if (i*7+int(f)//4)%5==0 else 0)
class Monedas:
 """pilas = [(x,z,cantidad),…]"""
 def __init__(o,pilas=((-2.6,7.2,8),(-1.1,8,4),(-2.5,8.9,11))):
  OR=ORO();o.m=[]
  for k,(x,z,n) in enumerate(pilas):
   for i in range(n):e=vacio((x,-.31+.18*i,z));pega([cil((0,0,0),.62,.17,OR,X90,.035),toro((0,.088,0),.46,.03,OR)],e);o.m.append((e,-.31+.18*i,.015*i+.07*k))
 def caer(o,u,a=.10):
  for e,y,t in o.m:k=tramo(u,a+t*.9,.16);e.location.y=y+6*(1-k);visible(e,1 if k>.01 else 0)
class Calendario:
 def __init__(o,pos=(-1.5,-.1,-7.9),giro=.16,color=ROJO):
  E=o.e=vacio(pos);E.rotation_euler.y=giro;pega([losa((0,0,0),2.7,2.9,.34,mat(BLANCO,.55,.15),.26,.05),losa((0,.05,-1.05),2.7,.80,.34,mat(color),.26,.05)]+[losa((-.85+.57*(i%4),.21,-.32+.52*(i//4)),.36,.34,.06,mat(CLARO,.6,.1),.09,.01) for i in range(12)]+[cil((x,.25,-1.42),.10,.5,mat(TINTA),X90,.03) for x in(-.7,.7)]+[losa((.29,.27,.72),.44,.42,.10,mat(AZUL),.1,.02)],E);o.a=toro((.29,.30,.72),.46,.055,mat(ROJO),X90);o.a.parent=E
 def marcar(o,u,a=.45):visible(o.a,rebote((u-a)*3))
class Sello:
 """un sello que baja y deja una palabra marcada. Ponlo en el lugar de la palabra"""
 def __init__(o,palabra='LISTO',pos=(1.55,.12,3.55),color=VERDE):
  M=mat('8A4B22',.35,.6);o.p=pos;o.e=vacio(pos);pega([cil((0,.95,0),.30,1.5,M,X90,.08,.24),bola((0,1.85,0),.46,M),losa((0,.12,0),2.3,1.25,.24,mat(TINTA),.16,.04)],o.e);o.w=vacio(pos);o.w.rotation_euler.y=.18;C=mat(color,.5,.2);w=.34*len(palabra)+.65;pega([texto(palabra,(0,.03,0),.92*min(1,5/len(palabra)),C,al='CENTER'),losa((0,.02,-.52),w,.08,.03,C,.03,0),losa((0,.02,.52),w,.08,.03,C,.03,0)],o.w)
 def sellar(o,u,a=.66):
  d=tramo(u,a,.10) if u<a+.12 else 1-tramo(u,a+.13,.12);x,y,z=o.p;o.e.location=(x+3.4*(1-d),y+3.6*(1-d),z-.6*(1-d));visible(o.e,1 if a-.05<=u<a+.24 else 0);visible(o.w,1 if u>=a+.115 else 0)
class Capas:
 """desarma un objeto en capas que suben: Capas([lista de piezas, …]) de abajo hacia arriba. Arma cada capa acostada y centrada en (0,0,0). Con aire()"""
 def __init__(o,capas,grueso=.12):
  o.r=vacio();o.r.rotation_mode='YXZ';o.r.rotation_euler=(.52,.5,0);o.c=[]
  for i,L in enumerate(capas):e=vacio((0,0,0),o.r);pega(L,e);o.c.append(e)
  o.g=grueso
 def abrir(o,u,a=.10,d=.40,sep=1.55,giro=.24):
  """las separa y gira todo despacio"""
  n=len(o.c)
  for i,e in enumerate(o.c):h=i-(n-1)/2;e.location.y=h*(o.g+sep*tramo(u,a+.03*(n-1-i),d));e.scale.y=1 if i in(0,n-1) else .2+.8*tramo(u,a+.02,.16)
  o.r.rotation_euler=(.52,.46+giro*u,0)
