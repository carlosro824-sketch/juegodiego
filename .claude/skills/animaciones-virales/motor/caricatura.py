"""caricatura.py · Motor de escenas y muñequitos en 3D estilo caricatura con borde (Blender 5.x, EEVEE).
Hecho por SantIAgo (santiagovega-ia.vercel.app). Licencia MIT: úsalo gratis, también en tu negocio.
Ejes: x = derecha, y = arriba, z = hacia la cámara. Colores: hexadecimal sin «#». La guía de uso está en referencias/escenas.md."""
import bpy as b, math as m, os, random
from mathutils import Vector as Ve
AQUI=os.path.dirname(os.path.abspath(__file__));PX=720;N=48;BORDE=.045;PISO=-5.2;_nb=None;_cache={};AG=[]
X90=(m.pi/2,0,0);PI='F2B48C'
class _Escena:
 def __getattr__(o,n):return getattr(b.context.scene,n)
 def __setattr__(o,n,v):setattr(b.context.scene,n,v)
s=_Escena()
habla=lambda f,q=1:q*(.28+.62*abs(m.sin(f*.83))*(.55+.45*m.sin(f*.31+1)))
def borde(g):
 """grosor del borde negro de lo que se cree después"""
 global BORDE;BORDE=g
def lin(h):
 v=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in v)+(1,)
def nuevo():
 global cam
 b.ops.wm.read_factory_settings(use_empty=True);s.render.engine='BLENDER_EEVEE'
 for k,v in dict(taa_render_samples=48,use_raytracing=True,use_shadows=True).items():
  try:setattr(s.eevee,k,v)
  except Exception:pass
 s.render.resolution_x=PX;s.render.resolution_y=int(PX*1.2);s.render.film_transparent=True;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.view_settings.view_transform='Standard'
 w=b.data.worlds.new('W');s.world=w;w.use_nodes=True;n=w.node_tree.nodes['Background'];n.inputs[0].default_value=(1,.985,.96,1);n.inputs[1].default_value=.46
 luz((-5,7,8),760,4);luz((7,3,6),330,3,'FFF1C9');luz((0,-6,5),170,5);luz((3,6,-7),620,4)
 cam=b.data.objects.new('C',b.data.cameras.new('C'));s.collection.objects.link(cam);s.camera=cam;cam.location=(0,0,15);cam.data.lens=86;cam.data.sensor_fit='HORIZONTAL'
def luz(p,e,t,hexa='FFFFFF'):
 d=b.data.lights.new('L','AREA');d.energy=e;d.size=t;d.color=lin(hexa)[:3];o=b.data.objects.new('L',d);s.collection.objects.link(o);o.location=p;o.rotation_euler=(-o.location).to_track_quat('-Z','Y').to_euler()
def _fin(o,mt,bis=0,seg=6):
 o.data.materials.clear();o.data.materials.append(mt)
 if bis:q=o.modifiers.new('B','BEVEL');q.width=bis;q.segments=seg;q.limit_method='ANGLE'
 if hasattr(o.data,'polygons'):
  for f in o.data.polygons:f.use_smooth=True
  if bis:o.modifiers.new('N','WEIGHTED_NORMAL')
 return o
def caja(p,d,mt,r=.08,rot=(0,0,0)):
 b.ops.mesh.primitive_cube_add(location=p);o=b.context.object;o.dimensions=d;b.ops.object.transform_apply(location=False,rotation=False,scale=True);o.rotation_euler=rot;return fin(o,mt,r,10)
def bola(p,r,mt,esc=(1,1,1),rot=(0,0,0)):
 b.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=r,location=p,rotation=rot);o=b.context.object;o.scale=esc;return fin(o,mt)
def cil(p,r,h,mt,rot=(0,0,0),bis=.04,r2=None):
 if r2 is None:b.ops.mesh.primitive_cylinder_add(vertices=64,radius=r,depth=h,location=p,rotation=rot)
 else:b.ops.mesh.primitive_cone_add(vertices=64,radius1=r,radius2=r2,depth=h,location=p,rotation=rot)
 return fin(b.context.object,mt,bis,4)
def toro(p,R,r,mt,rot=(0,0,0),esc=(1,1,1)):
 b.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=64,minor_segments=20,location=p,rotation=rot);o=b.context.object;o.scale=esc;return fin(o,mt)
def tubo(P,g,mt):
 c=b.data.curves.new('T','CURVE');c.dimensions='3D';sp=c.splines.new('NURBS');sp.points.add(len(P)-1)
 for q,p in zip(sp.points,P):q.co=(*p,1)
 sp.use_endpoint_u=True;sp.order_u=min(4,len(P));c.resolution_u=24;c.bevel_depth=g;c.bevel_resolution=8;c.use_fill_caps=True
 o=b.data.objects.new('T',c);s.collection.objects.link(o);c.materials.append(mt);return o
def vacio(p=(0,0,0),pa=None):
 e=b.data.objects.new('E',None);s.collection.objects.link(e);e.location=p;e.parent=pa;return e
def pega(L,e):
 for o in L:o.parent=e
 return e
def cara(H,piel,ceja='2A1A14',ojo=1,zf=0,sep=.64,nariz=True,y=0):
 """ojos, cejas, boca, mejillas sobre la cabeza H; devuelve un control"""
 W=mat('FFFFFF',.12,.9,emi=.12);K=mat('07070A',.05,1,spec=.7);C=mat(ceja,.6,.1);R=mat('FF6B7E',.6,.1,emi=.1);BO=mat('5A0F1C',.4,.3);LE=mat('FF6F80',.4,.4,emi=.08)
 F={};F['ojos']=[];F['pup']=[]
 for x in(-1,1):
  e=vacio((x*sep,.24+y,1.42+zf),H);pega([bola((0,0,0),.5*ojo,W,(1,1.2,.52))],e);p=vacio((0,0,.2),e);pega([bola((0,0,0),.285*ojo,K,(1,1.15,.5)),bola((-.09*ojo,.13*ojo,.12),.085*ojo,W),bola((.09*ojo,-.09*ojo,.12),.042*ojo,W)],p);F['ojos'].append(e);F['pup'].append(p)
 F['cej']=[]
 for x in(-1,1):e=vacio((x*sep,1.02*ojo+y,1.5+zf),H);pega([tubo([(-.32,-.05,-.05),(-.1,.06,.05),(.12,.06,.05),(.33,-.05,-.05)],.085,C)],e);F['cej'].append(e)
 pega([bola((x*1.1,-.46+y,1.27+zf),.27,R,(1.15,.75,.4)) for x in(-1,1)],H)
 if nariz:pega([bola((0,-.18+y,1.78+zf),.19,mat(nariz if isinstance(nariz,str) else 'E89A74',.45,.3),(1.1,.95,.8))],H)
 bo=vacio((0,-.78+y,1.5+zf),H);pega([bola((0,0,0),.5,BO,(1,1,.42)),bola((0,-.2,.1),.3,LE,(1.1,.62,.42)),caja((0,.33,.12),(.56,.2,.16),W,.07)],bo)
 so=vacio((0,-.74+y,1.60+zf),H);pega([tubo([(-.36,.08,-.06),(-.16,-.09,.04),(.16,-.09,.04),(.36,.08,-.06)],.05,BO)],so)
 def ctl(boca=0,parp=1,mira=(0,0),cej=((0,0),(0,0)),ancho=1,triste=False):
  bo.hide_render=boca<=.06;so.hide_render=boca>.06
  for o in bo.children:o.hide_render=boca<=.06
  for o in so.children:o.hide_render=boca>.06
  bo.scale=(ancho,max(.02,boca),1);so.scale=(ancho,-1 if triste else 1,1)
  for e,p,c,(dy,r),x in zip(F['ojos'],F['pup'],F['cej'],cej,(-1,1)):e.scale=(1,parp,1);p.location=(mira[0]*.19,mira[1]*.2,.2);c.location.y=1.02*ojo+y+dy;c.rotation_euler.z=r
 return ctl
def brazo(pa,x,ropa,piel,g=.3,man=.42,h=(1.08,-1.62,.05)):
 c=b.data.curves.new('B','CURVE');c.dimensions='3D';sp=c.splines.new('NURBS');sp.points.add(3);sp.use_endpoint_u=True;sp.order_u=3;c.resolution_u=20;c.bevel_depth=g;c.bevel_resolution=8;c.use_fill_caps=True;o=b.data.objects.new('B',c);s.collection.objects.link(o);c.materials.append(ropa);o.parent=pa;ma=vacio((0,0,0),pa);pega([bola((0,0,0),man,piel,(1,1.05,.9))],ma);pu=bola((0,0,0),g*1.12,ropa);pu.parent=pa
 def ctl(co,mu):
  a=(x*h[0],h[1],h[2]);P=[a,((a[0]+co[0])/2,(a[1]+co[1])/2,(a[2]+co[2])/2),co,mu]
  for q,p in zip(sp.points,P):q.co=(*p,1)
  ma.location=mu;pu.location=mu
 ctl.mano=ma;return ctl
def muneco(piel=PI,ropa='1F55FF',pant='22252E',zap='FFFFFF',ceja='2A1A14',nariz='E89A74',ojo=1):
 R=vacio();H=vacio((0,.75,0),R);S=mat(piel,.45,.25);T=mat(ropa,.55,.18);Q=mat(pant,.55,.15);Z=mat(zap,.3,.5)
 pega([bola((0,0,0),1.78,S,(1.07,.98,.97))]+[bola((x*1.86,-.12,-.1),.36,S,(.7,1,.8)) for x in(-1,1)],H)
 pega([caja((0,-2.35,0),(2.35,2.5,1.75),T,.82)]+[cil((x*.58,-3.75,0),.4,1.15,Q,X90,.1) for x in(-1,1)]+[bola((x*.66,-4.42,.26),.55,Z,(.95,.62,1.35)) for x in(-1,1)],R)
 return R,H,cara(H,piel,ceja,ojo,0,.64,nariz),brazo(R,-1,T,S),brazo(R,1,T,S),T
def parp(f,c=(30,)):return min([1]+[max(.08,abs(f-x)/2.2) for x in c])
def tonos(h,somb=(.50,.50,.70),luz=1.0):
 c=lin(h)[:3];return tuple(min(1,a*k) for a,k in zip(c,somb))+(1,),tuple(min(1,a*luz) for a in c)+(1,)
def toon(h,rug=.5,capa=0,emi=0,met=0,alfa=1,spec=0,pon=None):
 k=(h,emi>.3,alfa);
 if pon is None and k in _cache:return _cache[k]
 a=b.data.materials.new(h);a.use_nodes=True;t=a.node_tree;t.nodes.clear();ou=t.nodes.new('ShaderNodeOutputMaterial');em=t.nodes.new('ShaderNodeEmission')
 if emi>.3:em.inputs[0].default_value=lin(h);em.inputs[1].default_value=1.0
 else:
  d=t.nodes.new('ShaderNodeBsdfDiffuse');d.inputs[0].default_value=(1,1,1,1);sr=t.nodes.new('ShaderNodeShaderToRGB');bw=t.nodes.new('ShaderNodeRGBToBW');cr=t.nodes.new('ShaderNodeValToRGB');t.links.new(d.outputs[0],sr.inputs[0]);t.links.new(sr.outputs[0],bw.inputs[0]);t.links.new(bw.outputs[0],cr.inputs[0]);e=cr.color_ramp;e.elements[0].position=.20;e.elements[1].position=.34;e.elements[0].color=(0,0,0,1);e.elements[1].color=(.86,.86,.86,1);x=e.elements.new(.95);x.color=(1,1,1,1)
  mx=t.nodes.new('ShaderNodeMix');mx.data_type='RGBA';s0,l0=tonos(h);A,B_=mx.inputs[6],mx.inputs[7];A.default_value=s0;B_.default_value=l0;t.links.new(cr.outputs[0],mx.inputs[0]);t.links.new(mx.outputs[2],em.inputs[0])
  if pon:pon(t,A,B_,h)
 sal=em.outputs[0]
 if alfa<1:tr=t.nodes.new('ShaderNodeBsdfTransparent');ms=t.nodes.new('ShaderNodeMixShader');ms.inputs[0].default_value=alfa;t.links.new(tr.outputs[0],ms.inputs[1]);t.links.new(sal,ms.inputs[2]);sal=ms.outputs[0];a.surface_render_method='BLENDED'
 t.links.new(sal,ou.inputs[0]);a['al']=alfa
 if pon is None:_cache[k]=a
 return a
def negro():
 global _nb
 a=b.data.materials.new('borde');a.use_nodes=True;t=a.node_tree;t.nodes.clear();o=t.nodes.new('ShaderNodeOutputMaterial');e=t.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(.012,.010,.016,1);t.links.new(e.outputs[0],o.inputs[0]);a.use_backface_culling=True
 try:a.use_backface_culling_shadow=True
 except Exception:pass
 _nb=a
def fin(o,mt,bis=0,seg=6,borde=None):
 _fin(o,mt,bis,min(seg,4))
 g=BORDE if borde is None else borde
 if g and o.type=='MESH' and mt.get('al',1)>=1:
  o.data.materials.append(_nb);q=o.modifiers.new('S','SOLIDIFY');q.thickness=g;q.offset=1;q.use_flip_normals=True;q.material_offset=1;q.use_rim=False
 return o
def plano(o):
 for p in o.data.polygons:p.use_smooth=False
 return o
def roca(p,r,mt,sem=0,esc=(1,1,1),sub=1,ru=.22):
 random.seed(sem);b.ops.mesh.primitive_ico_sphere_add(subdivisions=sub,radius=r,location=p);o=b.context.object
 for v in o.data.vertices:v.co*=1+random.uniform(-ru,ru)
 o.scale=esc;fin(o,mt);return plano(o)
def arbol(x,y,zz,e=1,sem=0,cols=('4CB944','7BD34F','2F9E44')):
 L=[cil((x,y+.7*e,zz),.16*e,1.5*e,mat('8A5A2B'),X90,.02,.11*e)];random.seed(sem)
 for i,(dx,dy,dz,r) in enumerate(((0,1.9,0,.85),(-.55,1.55,.2,.62),(.55,1.6,.1,.66),(.1,2.45,.05,.6))):L.append(roca((x+dx*e,y+dy*e,zz+dz*e),r*e,mat(cols[i%3]),sem+i,(1,.9,1),2,.09))
 return L
def suelo(P,y0,y1,arriba,lado):
 me=b.data.meshes.new('T');n=len(P);v=[(x,y1,zz) for x,zz in P]+[(x,y0,zz) for x,zz in P];f=[tuple(range(n))[::-1]]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)];me.from_pydata(v,[],f);me.update();o=b.data.objects.new('T',me);s.collection.objects.link(o);o.data.materials.append(arriba);o.data.materials.append(lado)
 for i,p in enumerate(o.data.polygons):p.material_index=0 if i==0 else 1
 import bmesh;bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free();return o
def ruidoso(h2,esc=1.2,det=2,lo=.45,hi=.55):
 def pon(t,A,B_,h):
  tc=t.nodes.new('ShaderNodeTexCoord');nt=t.nodes.new('ShaderNodeTexNoise');nt.inputs['Scale'].default_value=esc;nt.inputs['Detail'].default_value=det;t.links.new(tc.outputs['Object'],nt.inputs['Vector']);cr=t.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=lo;cr.color_ramp.elements[1].position=hi;t.links.new(nt.outputs[0],cr.inputs[0])
  for S,(c1,c2) in zip((A,B_),zip(tonos(h),tonos(h2))):
   mx=t.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=c1;mx.inputs[7].default_value=c2;t.links.new(cr.outputs[0],mx.inputs[0]);t.links.new(mx.outputs[2],S)
 return pon
def montar(px=None,alto=16/9,sol=(-.55,1.0,.62),lente=50,pos=(0,3,18),mira=(0,0,0)):
 global _cache,PX
 _cache={};px=px or PX;PX=px;nuevo()
 for o in list(s.collection.objects):
  if o.type=='LIGHT':b.data.objects.remove(o)
 s.render.resolution_x=px;s.render.resolution_y=int(px*alto/2)*2;s.eevee.taa_render_samples=20;s.view_settings.exposure=0;s.world.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.10
 l=b.data.lights.new('Sol','SUN');l.energy=3.3;l.angle=.02;o=b.data.objects.new('Sol',l);s.collection.objects.link(o);o.rotation_euler=Ve(sol).to_track_quat('Z','Y').to_euler();cam.data.lens=lente;cam.data.sensor_fit='VERTICAL';cam.data.clip_end=400;camara(pos,mira);negro()
def camara(p,q):
 z_=(Ve(p)-Ve(q)).normalized();x_=Ve((0,1,0)).cross(z_).normalized();y_=z_.cross(x_)
 from mathutils import Matrix
 cam.location=p;cam.rotation_euler=Matrix((x_,y_,z_)).transposed().to_euler()
def texto(t,p,tam,mt,rot=(0,0,0),pa=None,ex=.03):
 c=b.data.curves.new('Tx','FONT');c.body=t;c.size=tam;c.align_x='CENTER';c.align_y='CENTER';c.extrude=ex;c.font=b.data.fonts.load(os.path.join(AQUI,'anton.ttf'));o=b.data.objects.new('Tx',c);s.collection.objects.link(o);o.location=p;o.rotation_euler=rot;c.materials.append(mt)
 if pa:o.parent=pa
 return o
def losas(t,A,B_,h):
 tc=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.42,1,.42);vo=t.nodes.new('ShaderNodeTexVoronoi');vo.feature='DISTANCE_TO_EDGE';vo.inputs['Scale'].default_value=1;t.links.new(tc.outputs['Object'],mp.inputs[0]);t.links.new(mp.outputs[0],vo.inputs['Vector']);cr=t.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.018;cr.color_ramp.elements[1].position=.03;t.links.new(vo.outputs[0],cr.inputs[0])
 for S,(c1,c2) in zip((A,B_),zip(tonos('8E8069'),tonos(h))):mx=t.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=c1;mx.inputs[7].default_value=c2;t.links.new(cr.outputs[0],mx.inputs[0]);t.links.new(mx.outputs[2],S)
def agua(t,A,B_,h):
 tc=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.55,1,1.1);vo=t.nodes.new('ShaderNodeTexVoronoi');vo.voronoi_dimensions='4D';vo.feature='SMOOTH_F1';vo.inputs['Scale'].default_value=.75;t.links.new(tc.outputs['Object'],mp.inputs[0]);t.links.new(mp.outputs[0],vo.inputs['Vector']);cr=t.nodes.new('ShaderNodeValToRGB');e=cr.color_ramp;e.elements[0].position=.50;e.elements[1].position=.60;t.links.new(vo.outputs['Distance'],cr.inputs[0]);AG.append((vo.inputs['W'],mp.inputs['Location']))
 for S,(c1,c2) in zip((A,B_),zip(tonos(h),tonos('8FD8FF'))):mx=t.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=c1;mx.inputs[7].default_value=c2;t.links.new(cr.outputs[0],mx.inputs[0]);t.links.new(mx.outputs[2],S)
def obrero(p,cas='FFC61A',ro='FF7A1A',e=.5):
 R=vacio(p);S=mat('F2B48C');pega([bola((0,1.35,0),.52,S),cil((0,1.62,0),.56,.34,mat(cas),X90,.08,.44),cil((0,1.50,.12),.70,.08,mat(cas),X90,.02),caja((0,.45,0),(.86,1.0,.6),mat(ro),.2),caja((0,.45,.02),(.90,.16,.62),mat('FFF27A'),.05)]+[cil((x*.22,-.3,0),.16,.6,mat('2A3A66'),X90,.03) for x in(-1,1)]+[bola((x*.19,1.38,.47),.07,mat('111218')) for x in(-1,1)],R);R.scale=(e,)*3;return R
mat=toon
SOL=(-.55,1,.62)
class Persona:
 """Persona(ropa='1F55FF',piel='F2B48C',pantalon='22252E',zapatos='FFFFFF',cejas='2A1A14',extras={'pelo':'3A241A'},tam=.8,pos=(0,0,0))
 pos: x, altura sobre el piso, z (los pies se apoyan solos).
 extras: pelo, pelo_largo, copete, monio, capucha, gorra, casco, sombrero, gafas, bigote, barba, delantal, corbata (cada uno con su color)"""
 def __init__(s,ropa='1F55FF',piel=PI,pantalon='22252E',zapatos='FFFFFF',cejas='2A1A14',extras=None,tam=.8,pos=(0,0,0)):
  s.R,s.H,s.C,s.A1,s.A2,_=muneco(piel,ropa,pantalon,zapatos,cejas);s.pos=Ve(pos)+Ve((0,PISO+4.76*tam,0));s.R.scale=(tam,)*3;s.R.location=s.pos;s.tam=tam
  for k,c in (extras or {}).items():s._extra(k,mat(c),c,ropa)
 def _extra(s,k,T,c,ropa):
  H,R=s.H,s.R
  if k in('pelo','pelo_largo','copete','monio'):
   pega([bola((0,.34,-.42),1.90,T,(1.06,1,.95))]+[bola((x*1.42,.98,.66),.46,T) for x in(-1,1)]+[bola((x*.55,1.60,.76),.50,T,(1.2,.75,.9)) for x in(-1,0,1)],H)
   if k=='pelo_largo':pega([bola((x*1.62,-1.0,-.35),.80,T,(.62,1.6,.95)) for x in(-1,1)],H)
   if k=='copete':pega([bola((x*.42,2.0+.12*(1-abs(x)),.55),.46,T,(1,1.1,1)) for x in(-1,0,1)],H)
   if k=='monio':pega([bola((0,2.3,-.35),.74,T)],H)
  elif k=='capucha':pega([bola((0,.10,-.42),2.06,T,(1.05,1.02,.98)),toro((0,-.02,.52),1.80,.27,T,(0,0,0),(1.05,1.0,1.2)),bola((0,2.02,-.75),.5,T,(.8,.9,1.1))],H)
  elif k=='gorra':pega([bola((0,.75,-.12),1.86,T,(1.04,.86,1)),cil((0,1.05,1.75),1.05,.16,T,X90,.05)],H)
  elif k=='casco':pega([bola((0,.85,-.05),1.95,T,(1.04,.84,1.02)),cil((0,.98,.22),2.15,.18,T,X90,.05),caja((0,2.1,0),(.5,.5,2.6),T,.15)],H)
  elif k=='sombrero':pega([cil((0,1.35,-.1),2.25,.16,T,X90,.05),cil((0,2.5,-.15),1.42,2.3,T,X90,.12,1.55),cil((0,1.68,-.15),1.50,.42,mat('E3202C'),X90,.02)],H)
  elif k=='gafas':pega([toro((x*.64,.24,1.74),.62,.06,T) for x in(-1,1)]+[tubo([(-.1,.26,1.88),(0,.32,1.92),(.1,.26,1.88)],.05,T)],H)
  elif k=='bigote':pega([bola((x*.30,-.46,1.76),.34,T,(1.25,.55,.5),(0,0,-x*.25)) for x in(-1,1)],H)
  elif k=='barba':pega([bola((x*.55,-1.15,1.05),.72,T,(1.1,.8,.8)) for x in(-1,0,1)]+[bola((x*1.45,-.65,.6),.55,T,(.6,1.2,1)) for x in(-1,1)],H)
  elif k=='delantal':pega([caja((0,-2.45,.62),(1.85,2.0,.75),T,.3)],R)
  elif k=='corbata':pega([cil((0,-1.55,.98),.2,.26,T,X90,.04,.16),caja((0,-2.25,.95),(.40,1.2,.14),T,.06)],R)
 def ir(s,x,y=0,z=0,giro=0):
  """mueve a la persona desde su lugar; giro en radianes (positivo = mira a la derecha)"""
  s.R.location=s.pos+Ve((x,y,z));s.R.rotation_euler.y=giro
 def pose(s,f,que='habla',mirar=(0,0)):
  """que: habla, duda, feliz, senala, saluda, camina, sorpresa, triste, enojo, trabaja"""
  w=m.sin(f*.33);v=m.sin(f*.66);p=parp(f%50,(22,));H=s.H;y=.06*abs(w)
  if que=='duda':s.C(0,p,(mirar[0] or .6*w,.75),((.16,.10),(.30,-.22)),.62,True);H.rotation_euler=(-.10,.08*w,.16);s.A1((-1.95,-2.2,.95),(-.62,-.62,2.02));s.A2((1.95,-2.55,.35),(2.7,-1.35+.12*v,.75))
  elif que=='feliz':y=.7*abs(m.sin(f*.30));s.C(.9,1,mirar,((.12,0),(.12,0)),1.15);H.rotation_euler=(0,.06*w,.06*v);s.A1((-1.95,-1.0,.3),(-2.35,.7+.2*v,.5));s.A2((1.95,-1.0,.3),(2.35,.7-.2*v,.5))
  elif que=='senala':s.C(habla(f,.9),p,mirar if any(mirar) else(.7,.4),((.08,0),(.08,0)));H.rotation_euler=(.04,.12,-.05+.03*w);s.A1((-1.75,-2.5,.5),(-1.35,-3.0,1.05));s.A2((1.95,-1.35,.7),(2.75+.08*v,.35+.12*v,1.0))
  elif que=='saluda':s.C(habla(f,.9),p,mirar,((.10,0),(.10,0)),1.1);H.rotation_euler=(0,.05*w,.06*w);s.A1((-1.85,-2.5,.5),(-1.6,-3.1,.9));s.A2((2.05,-.9,.4),(2.5+.35*m.sin(f*.8),.85,.7))
  elif que=='camina':y=.16*abs(v);s.C(habla(f,.7),p,mirar);H.rotation_euler=(0,0,.05*v);s.A1((-1.9,-2.3,.4+.5*v),(-2.0,-3.0,.7+.9*v));s.A2((1.9,-2.3,.4-.5*v),(2.0,-3.0,.7-.9*v))
  elif que=='sorpresa':s.C(1.0,1,mirar,((.30,.1),(.30,-.1)),.8);H.rotation_euler=(-.06,0,.02*m.sin(f*2.3));s.A1((-2.2,-1.4,.6),(-2.4,.15+.05*m.sin(f*2.1),1.0));s.A2((2.2,-1.4,.6),(2.4,.15+.05*m.sin(f*2.5),1.0))
  elif que=='triste':s.C(0,.8*p,(0,-.6),((.05,.36),(.05,-.36)),.8,True);H.rotation_euler=(.18,.04*w,.05*w);s.A1((-1.75,-2.6,.4),(-1.6,-3.3,.6));s.A2((1.75,-2.6,.4),(1.6,-3.3,.6))
  elif que=='enojo':s.C(.5+.5*abs(v),1,mirar,((-.2,-.44),(-.2,.44)),1.2);H.rotation_euler=(.08,.04*m.sin(f*2.9),.03*m.sin(f*3.3));s.A1((-2.05,-2.3,.4),(-1.45,-2.95,1.1));s.A2((1.95,-1.4,.8),(2.05+.12*m.sin(f*1.4),.3+.25*m.sin(f*1.4),1.7))
  elif que=='trabaja':s.C(0,p,(0,-.7),((.02,0),(.02,0)),.8);H.rotation_euler=(.16,.05*w,0);s.A1((-1.8,-2.0,1.1),(-.9,-2.0+.25*v,2.0));s.A2((1.8,-2.0,1.1),(.9,-2.0-.25*v,2.0))
  else:s.C(habla(f,1),p,mirar,((.06,.0),(.06,0)));H.rotation_euler=(.02,.08*w,.05*w);s.A1((-1.95,-2.2,.6),(-2.1,-1.5+.25*v,1.3));s.A2((1.95,-2.2,.6),(2.1,-1.5-.25*v,1.3))
  s.R.location.y=s.pos.y+y*s.tam
class Animal:
 """Animal(color='FF8A1F',panza='FFF3E2',orejas='punta'|'caida'|'redonda'|'larga',bigotes=True,cola='larga'|'corta',tam=.8,pos=(0,0,0)): pos = x, altura sobre el piso, z"""
 def __init__(s,color='FF8A1F',panza='FFF3E2',orejas='punta',bigotes=True,cola='larga',tam=.8,pos=(0,0,0)):
  A,P,RS=mat(color),mat(panza),mat('FF8FA8');R=s.R=vacio();H=s.H=vacio((0,1.2,.5),R);s.pos=Ve(pos)+Ve((0,PISO+4.21*tam,0));s.tam=tam;R.location=s.pos;R.scale=(tam,)*3
  L=[bola((0,0,0),1.72,A,(1.12,.94,.94)),bola((0,-.62,1.12),.82,P,(1.15,.72,.72))]
  for x in(-1,1):
   if orejas=='punta':L+=[cil((x*1.08,1.52,-.05),.66,1.15,A,(-m.pi/2,0,-x*.32),0,.06),cil((x*1.06,1.46,.17),.40,.85,RS,(-m.pi/2,0,-x*.32),0,.04)]
   elif orejas=='caida':L+=[bola((x*1.75,.15,.15),.62,A,(.55,1.55,.75),(0,0,x*.18))]
   elif orejas=='larga':L+=[bola((x*.72,2.35,-.1),.5,A,(.72,2.2,.6),(0,0,-x*.12)),bola((x*.72,2.30,.14),.34,RS,(.65,2.1,.5),(0,0,-x*.12))]
   else:L+=[bola((x*1.30,1.35,-.1),.66,A,(1,1,.5)),bola((x*1.30,1.35,.14),.42,RS,(1,1,.4))]
   if bigotes:L+=[tubo([(x*.9,-.52+d,1.62),(x*1.7,-.42+d*2.2,1.5),(x*2.35,-.45+d*3.6,1.2)],.026,P) for d in(-.1,.06,.2)]
  pega(L,H);s.C=cara(H,color,'2A1A14',1.08,-.02,.72,'3A241A' if orejas=='caida' else 'FF8FA8',.04);pega([bola((0,-1.75,0),1.35,A,(1,1.25,.95)),bola((0,-1.7,.45),1.02,P,(.9,1.2,.95))],R)
  s.P=[brazo(R,x,A,P,.33,.42,(.85,-1.0,.45)) for x in(-1,1)];s.Q=[brazo(R,x,A,P,.36,.46,(.75,-2.75,.2)) for x in(-1,1)];s.k=1 if cola=='larga' else .4
  c=b.data.curves.new('Q','CURVE');c.dimensions='3D';sp=s.sp=c.splines.new('NURBS');sp.points.add(4);sp.use_endpoint_u=True;c.bevel_depth=.24;c.bevel_resolution=6;c.use_fill_caps=True;o=b.data.objects.new('Q',c);globals()['s'].collection.objects.link(o);c.materials.append(A);o.parent=R
 def ir(s,x,y=0,z=0,giro=0,vuelta=0):
  """vuelta: gira de cabeza (3.1416 = patas arriba)"""
  s.R.location=s.pos+Ve((x,y,z));s.R.rotation_euler=(0,giro,vuelta)
 def pose(s,f,que='parado',mirar=(0,0)):
  """que: parado, habla, feliz, cae, camina, susto"""
  w=m.sin(f*.33);v=m.sin(f*.66);t=m.sin(f*1.7);p=parp(f%50,(22,));a=1 if que in('cae','susto') else 0;s.H.rotation_euler=(.03,.08*w,.05*w+.10*t*a)
  s.C(.95 if a else habla(f,.9) if que=='habla' else .7 if que=='feliz' else 0,1 if a else p,mirar,((.2*a,.2*a),(.2*a,-.2*a)));d=.35*t*a+(.5*v if que=='camina' else 0);j=.5*abs(m.sin(f*.3)) if que=='feliz' else 0
  for x,P,Q in zip((-1,1),s.P,s.Q):P((x*(1.5+.5*a),-1.3+.2*a+d*x,.9+d*x*.4),(x*(.8+1.6*a+j),-2.6+2.6*a+2.6*j-d,1.2-.3*a));Q((x*(1.3+.3*a),-3.1+d*.6,.5),(x*(1.0+1.1*a),-3.75-.1*a+d*x*.5,.65+d*x*.5))
  for i,pt in enumerate(s.sp.points):pt.co=(.2+.75*i*s.k,-2.6+(-.1*i+.19*i*i)*s.k+.18*m.sin(f*.5+i),-.7-.1*i,1)
  if j:s.R.location.y=s.pos.y+j
def nubes(L=((-3.4,4.6,-8,1),(3.2,5.6,-9,1.2),(.4,6.8,-10,.8))):
 """nubes de caricatura: (x,y,z,tamaño); devuelve sus controles para moverlas"""
 W=mat('FFFFFF',emi=.5);R=[]
 for x,y,zz,k in L:e=vacio((x,y,zz));pega([bola((dx*k,dy*k,0),r*k,W,(1,.8,.5)) for dx,dy,r in((-.9,0,.55),(-.2,.3,.75),(.6,.2,.62),(1.2,-.05,.42),(.1,-.1,.7))],e);R.append(e)
 return R
def piso(color='7CCB4E',y=None,lado='4E9E36'):
 """suelo plano hasta el horizonte"""
 y=PISO if y is None else y
 return suelo([(-60,-60),(60,-60),(60,30),(-60,30)][::-1],y-.4,y,mat(color),mat(lado))
def suave(u):
 """0→1 con arranque y frenada suaves"""
 u=max(0,min(1,u));return u*u*(3-2*u)
def rebote(u):
 """0→1 con un rebote al llegar"""
 return 0 if u<=0 else 1-m.exp(-6*u)*m.cos(11*u)
