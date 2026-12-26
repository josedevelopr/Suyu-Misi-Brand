"""Movimientos de Misi: cada uno es una funcion de t (0 a 1) que devuelve la pose del esqueleto."""
from rig import *
import linea as _l
from rig import _boil
S=lambda x:math.sin(2*math.pi*x); K=lambda x:math.cos(2*math.pi*x)
def mez(a,b,u):
    if isinstance(a,(tuple,list)): return tuple(mez(x,y,u) for x,y in zip(a,b))
    if isinstance(a,(int,float)) and not isinstance(a,bool): return a+(b-a)*u
    return a if u<.5 else b
def claves(L,t,base):
    """L: lista (t, pose). Interpola con suavizado."""
    L=[(x,{**base,**p}) for x,p in L]
    if t<=L[0][0]: return L[0][1]
    for (t0,a),(t1,b) in zip(L,L[1:]):
        if t<=t1: u=(t-t0)/(t1-t0); u=u*u*(3-2*u); return {k:mez(a[k],b[k],u) for k in a}
    return L[-1][1]
def _ciclo_pie(f,paso,alto,apoyo=.5,talon=16,punta=34):
    f%=1
    if f<apoyo: u=f/apoyo; return (paso*(1-2*u),0,talon*max(0,1-u*4) - (punta*max(0,(u-.72)/.28)))
    u=(f-apoyo)/(1-apoyo); return (-paso*math.cos(math.pi*u),alto*math.sin(math.pi*u)**.9,-punta*(1-u)**1.5+talon*u**2)
def respirar(E,t):
    b=(1-K(t))/2; return frente(E,sx=1+.018*b,sy=1-.026*b,hdy=2.5*b,al=(22+5*b,4),ar=(22+5*b,4),ta=8+10*S(t),tc=(24,34+8*S(t-.1),20,-22-12*S(t-.2),-30-14*S(t-.3)),blink=.60<t<.70)
def caminar(E,t):
    n=_ciclo_pie(t,34,22); fa=_ciclo_pie(t+.5,34,22); bob=4.5*K(2*t); s=K(t)
    return lado(E,hy=bob*.9,lean=3,hd=-2+2.2*K(2*t-.15),hdy=-1.5*K(2*t-.2),n=n,f=fa,an=(-34*s+4,-22*s+22),af=(34*s+4,30*s+20),ta=196+6*S(2*t),tc=(-26,-34+8*S(2*t-.1),-22,14+14*S(2*t-.25),26+16*S(2*t-.35)))
def correr(E,t):
    n=_ciclo_pie(t,50,46,.36,10,62); fa=_ciclo_pie(t+.5,50,46,.36,10,62); s=K(t); y=13*max(0,-K(2*t+.10))
    return lado(E,y=y+2,hy=3*K(2*t),lean=17,hd=-13+3*K(2*t-.2),n=n,f=fa,an=(-58*s+6,-30*s+72),af=(58*s+6,34*s+72),ta=178+10*S(2*t),tc=(-12,-16+12*S(2*t-.1),4,16*S(2*t-.3),20*S(2*t-.4)),e="foco")
def saltar(E,t):
    L=[(0,{}),(.16,dict(sx=1.12,sy=.80,hy=10,lean=12,an=(-62,-40),af=(-62,-40),ta=214,tc=(-10,-14,-10,8,12),e="foco")),
       (.28,dict(sx=.90,sy=1.12,y=34,lean=6,n=(-16,0,-46),f=(-22,0,-52),an=(96,98),af=(100,104),ta=212,tc=(-4,-6,-2,8,10),e="feliz")),
       (.42,dict(sx=.95,sy=1.06,y=118,lean=3,n=(6,14,-20),f=(-14,6,-34),an=(92,88),af=(98,100),ta=222,tc=(-14,-18,-10,8,10),e="feliz")),
       (.55,dict(y=142,lean=0,n=(12,26,4),f=(-8,22,-14),an=(74,80),af=(82,90),ta=200,tc=(-22,-26,-16,10,18),e="feliz")),
       (.70,dict(sx=.96,sy=1.05,y=84,lean=-3,n=(12,2,10),f=(-6,0,-4),an=(-96,-112),af=(84,96),ta=150,tc=(-16,-22,-10,10,14),e="foco")),
       (.80,dict(sx=1.16,sy=.76,y=0,hy=12,lean=8,n=(10,0,0),f=(-12,0,0),an=(66,84),af=(60,80),ta=170,tc=(-26,-34,-22,14,26),e="burla")),
       (.90,dict(sx=.97,sy=1.03,an=(16,24),af=(4,14))),(1,{})]
    return lado(E,**claves(L,t,LADO0))
def zarpazo(E,t):
    L=[(0,dict(e="sospecha")),(.22,dict(e="plan",hx=-9,lean=-13,n=(20,0,0),f=(-22,0,0),an=(-120,-158),af=(48,86),hd=5,ta=214,tc=(-34,-40,-24,16,28))),
       (.34,dict(e="furia",hx=-10,lean=-15,n=(22,0,0),f=(-22,0,0),an=(-128,-166),af=(50,90),hd=6,garra=1,ta=216,tc=(-34,-40,-24,16,28))),
       (.44,dict(e="furia",hx=20,lean=19,n=(40,0,0),f=(-30,0,-24),an=(84,92),af=(-46,-30),hd=-8,garra=1,ta=184,tc=(-6,-8,0,8,10))),
       (.58,dict(e="furia",hx=22,lean=21,n=(40,0,0),f=(-30,0,-26),an=(58,40),af=(-50,-34),hd=-9,garra=1,ta=176,tc=(-8,-12,-4,10,14))),
       (.76,dict(e="plan",hx=8,lean=7,n=(26,0,0),f=(-18,0,-6),an=(24,30),af=(-14,0))),(1,dict(e="sospecha"))]
    return lado(E,**claves(L,t,LADO0))
def susto_m(E,t):
    L=[(0,{}),(.14,dict(sx=1.10,sy=.84,hdy=6,al=(30,20),ar=(30,20),e="neutro")),
       (.28,dict(sx=.92,sy=1.10,y=96,al=(128,146),ar=(128,146),pl=(-16,-2),pr=(16,-2),e="susto",cola="!",hd=3)),
       (.46,dict(sx=.96,sy=1.04,y=112,al=(118,134),ar=(118,134),pl=(-20,-2),pr=(20,-2),e="susto",cola="!",hd=-3)),
       (.62,dict(sx=.97,sy=1.05,y=50,al=(134,152),ar=(134,152),pl=(-14,0),pr=(14,0),e="susto",cola="!",hd=2)),
       (.74,dict(sx=1.16,sy=.78,al=(62,80),ar=(62,80),e="ko")),(.86,dict(sx=.98,sy=1.02,e="lunes")),(1,dict(e="lunes"))]
    return frente(E,**claves(L,t,FRENTE0))
def asomarse(E,t):
    """sube desde un borde, mira a los lados y se esconde: es el gesto del logo"""
    A=[(0,190),(.10,150),(.24,0),(.34,-6),(.40,0),(.80,0),(.86,-16),(1,190)]; y=claves([(a,dict(h=b)) for a,b in A],t,dict(h=0))["h"]
    e="neutro"; h=cabeza(e) if not E.b else None; F=E.fig(); mira=0 if t<.40 or t>.72 else (-15 if t<.56 else 15)
    if not E.b:
        F.add(INK,craneo()); [ojo(F,x,px=mira,pr=16) if not (.72<t<.79) else ojo(F,x,kind="cerrado") for x in (EL,ER)]
    else:
        _l.semilla(77+_boil[0]*5000); cab_b(F); [punto(F,x+mira,H-1,15) if not (.72<t<.79) else L(F,[(x-26,H-10),(x,H-4),(x+26,H-10)],8) for x in (_l.XL,_l.XR)]
    F.L=[(c,af.translate(g,0,y).intersection(box(-300,-300,600,H))) for c,g in F.L]; F.L=[(c,g) for c,g in F.L if not g.is_empty]
    b=Fig(); b.add(INK,brush([(-96,H+5),(352,H+5)],[11,11])); 
    G=E.fig(); G.put(F); G.put(b)
    if .16<t<.93:
        u=min(1,(t-.16)/.08) if t<.5 else min(1,(.93-t)/.07)
        for s in (-1,1):
            x=128+s*146; g=blob([(x-23,H+16),(x-23,H-10),(x-10,H-21),(x+10,H-21),(x+23,H-10),(x+23,H+16),(x+10,H+25),(x-10,H+25)]); g=af.scale(g,1,max(.55,u),origin=(x,H+6))
            if E.b: G.add(INK,g.buffer(1.5)); G.add(WHITE,g.buffer(-5.8))
            else: G.add(INK,g,gap=5)
            raya2(E,G,x,H+12,0,2,13,14)
    G.L=[(c,af.translate(g,0,150)) for c,g in G.L]; G.huesos={}; return G
# nombre: (funcion, cuadros, fps, bucle, claves: (t, nombre))
MOV={
 "respirar":(respirar,12,8,True,[(0,"Reposo"),(.25,"Infla"),(.5,"Lleno"),(.66,"Parpadeo"),(.8,"Suelta")]),
 "caminar":(caminar,8,12,True,[(0,"Contacto"),(.125,"Baja"),(.25,"Paso"),(.375,"Sube"),(.5,"Contacto"),(.625,"Baja"),(.75,"Paso"),(.875,"Sube")]),
 "correr":(correr,8,14,True,[(0,"Contacto"),(.125,"Empuje"),(.25,"Impulso"),(.375,"Vuelo"),(.5,"Contacto"),(.625,"Empuje"),(.75,"Impulso"),(.875,"Vuelo")]),
 "saltar":(saltar,14,14,False,[(0,"Reposo"),(.16,"Anticipa"),(.28,"Despega"),(.42,"Sube"),(.55,"Cima"),(.70,"Cae"),(.80,"Aplasta"),(1,"Reposo")]),
 "zarpazo":(zarpazo,12,14,False,[(0,"Guardia"),(.22,"Anticipa"),(.34,"Garras"),(.44,"Golpe"),(.58,"Arrastre"),(.76,"Recupera")]),
 "susto":(susto_m,14,14,False,[(0,"Reposo"),(.14,"Encoge"),(.28,"Salta"),(.46,"Cuelga"),(.62,"Cae"),(.74,"Aplasta"),(1,"Lunes")]),
 "asomarse":(asomarse,18,12,True,[(.10,"Orejas"),(.17,"Ojos"),(.36,"Llega"),(.48,"Mira a un lado"),(.64,"Mira al otro"),(.75,"Parpadea"),(.94,"Se esconde")]),
}
