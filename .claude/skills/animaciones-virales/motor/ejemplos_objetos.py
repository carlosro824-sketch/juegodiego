"""Dos escenas completas sin muñecos. Úsalas como modelo: cada función recibe n (cuadros) y devuelve g(f)."""
from objetos import *
def impuestos(n):
 """un trámite: la hoja se llena, caen monedas, se marca la fecha y se sella"""
 mesa('EAF0FF');h=Hoja('DECLARACIÓN','DE IMPUESTOS',4);k=Calculadora();q=Monedas();c=Calendario();z=Sello('LISTO')
 def g(f):
  u=f/n;camara_mesa(-.22+.16*suave(u),21.6-.9*suave(u),(0,0,-.9));h.llenar(u);k.escribir(u,f=f);caer(k.e,u,.04,.25);caer(c.e,u,.08,.25);q.caer(u);c.marcar(u);z.sellar(u)
 return g
def celular(n):
 """qué hay adentro: un celular que se abre en capas. En video.json usa un fondo oscuro: "fondo": ["0E1220", "1B2140"]"""
 aire();random.seed(4);PC=mat('0F5B46');NE=mat(TINTA);PL=METAL();OR=mat('E8B34A',.22,.6,met=.9);CO=mat('C9743A',.25,.6,met=.9)
 tapa=[losa((0,0,0),3.6,7.4,.22,mat('3A4254',.24,.7,met=.9),.5,.07)]
 carga=[toro((0,0,.7),.42+.115*i,.05,CO) for i in range(8)]+[losa((-.78,0,-2.5),1.55,1.75,.3,NE,.36,.05)]+[cil((x,.2,z),.30,.26,PL) for x,z in((-1.12,-2.95),(-1.12,-2.1),(-.46,-2.5))]
 placa=[losa((0,0,-2.2),3.1,2.4,.12,PC,.18,.02),losa((1.1,0,1.1),.95,4.3,.12,PC,.16,.02),losa((-.55,.05,1.15),2,4.1,.3,mat('F4F6FA'),.2,.05),losa((-.55,.06,-.62),2.02,.55,.32,mat(AMARILLO),.1,.03),texto('BATERÍA',(-.55,.22,2.75),.40,NE,al='CENTER')]+[losa((x,.13,z),w,h,.14,mt,.05,.02) for x,z,w,h,mt in((-.75,-2.45,.95,.95,NE),(.45,-2.55,.8,.7,PL),(.45,-1.65,.62,.62,NE),(1.1,-.2,.55,.7,NE),(1.1,1,.6,.5,PL),(1.1,2.2,.52,.75,NE))]+[caja((random.uniform(-1.4,1.4),.10,-random.uniform(1.15,3.3)),(.10,.07,.06),OR,.01) for _ in range(40)]
 lamina=[losa((0,0,0),3.35,7.1,.05,mat('B9C3D6',.25,.7,met=.8),.42,.01)]+[tubo([(-1.2,.04,-2.6+.35*i),(1.2,.04,-2.6+.35*i)],.018,OR) for i in range(16)]
 cols=(BLANCO,AMARILLO,VERDE,AZUL,ROJO,BLANCO,AZUL,AMARILLO);pantalla=[losa((0,0,0),3.5,7.3,.1,mat('0A0C12',.05,1),.46,.03),losa((0,.06,0),3.28,7.08,.03,mat('FF3D8B',.3,.6,emi=.55),.38,0)]+[losa((-1.05+.7*(i%4),.10,1.9+.75*(i//4)),.56,.56,.05,mat(c,.3,.6,emi=.2),.15,.01) for i,c in enumerate(cols)]
 k=Capas([tapa,carga,placa,lamina,pantalla])
 def g(f):
  u=f/n;camara_aire((0,.6,43-2*suave(u)),(0,-.2,0));k.abrir(u,.10,.42)
 return g
