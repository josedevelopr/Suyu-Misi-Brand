"""Emociones completas, partes de cara, piezas articuladas y poses T en archivos."""
from movs import *
from sprites import svg_c
import linea as _l, rig as _r, json, os, subprocess, sys
# --- emociones que faltaban para que los dos Misis tengan el mismo set ---
EXP.update({"llanto":dict(l=dict(kind="cerrado"),r=dict(kind="cerrado"),b="o"),"roche":dict(l=dict(px=-17,pr=13,lid=.12),r=dict(px=-17,pr=13,lid=.12),b="w")})
_cab0=cabeza
def cabeza(e="neutro",**k):
    if e=="llanto":
        F=Fig(); F.add(INK,craneo()); lim=craneo().buffer(-6)
        for x in (EL,ER):
            r=Polygon([(x-17,H-6),(x+17,H-6),(x+20,330),(x-20,330)]).intersection(lim); F.add(CYAN,r); F.add(WHITE,brush([(x+4,H+18),(x+4,H+48)],[6,5]))
        for x in (EL,ER): F.add(INK,brush([(x-32,H-6),(x,H+1),(x+32,H-6)],[14,16,14])); ojo(F,x,kind="cerrado")
        y=H+44; m=blob([(108,y+14),(113,y-7),(128,y-13),(143,y-7),(148,y+14),(138,y+10),(128,y+16),(118,y+10)]); F.add(WHITE,m.buffer(4)); F.add(RED,m); return F
    F=_cab0(e,**({"cach":False} if e=="roche" else k))
    if e=="roche":
        for x0 in (22,176):
            for i in range(6): x=x0+i*11; F.add(PINK,brush([(x+9,H+15),(x-1,H+35)],[5.4,4]))
        for x,s in ((EL,-1),(ER,1)): F.add(WHITE,brush([(x-20,H-62-(4 if s<0 else -4)),(x,H-68),(x+20,H-62+(4 if s<0 else -4))],[4,6.5,4]))
    return F
_r.cabeza=cabeza
_cb0=_l.cara_b
def cara_b(F,e):
    if e=="foco":
        for x in (XL,XR): punto(F,x,H,13); F.add(WHITE,box(x-40,H-60,x+40,H-11)); L(F,[(x-29,H-10),(x,H-11),(x+29,H-10)],8,amp=.4)
        y=H+36; L(F,[(106,y-3),(111,y+5),(120,y+6),(128,y-1),(136,y+6),(145,y+5),(150,y-3)],6,amp=.2); _l.bigotes(F); return
    _cb0(F,e)
_r.cara_b=cara_b; _l.cara_b=cara_b; _r.MAP_B.update(llanto="llanto",roche="roche",foco="foco")
EMO=[("neutro","Ajá","Ojo abierto + boca recta","? o ~"),("inocente","Yo no fui","Pupila arriba y afuera + boca en o","~"),("sospecha","Sospecha","Párpado a 45 % + sonrisa de lado","…"),("plan","Tiene un plan","Un párpado caído + dientes","~"),("burla","Burla","Un ojo apretado + lengua","~"),
 ("feliz","Contento","Ojos en arco + risa","!"),("fan","Fan","Estrellas del rótulo + risa","!"),("foco","Concentrado","Párpado recto a 35 % + boca en w","…"),("roche","Roche","Pupila afuera + rayado rosa","~"),("llanto","Llanto","Ojos cerrados + dos chorros","…"),
 ("lunes","Lunes","Párpado caído a 55 % + boca recta","~"),("furia","Furia","Párpados en V + boca en zigzag","!"),("susto","Susto","Ojos enteros + la mandíbula cae","!"),("ko","KO","Espirales o equis","…"),("sueno","Sueño","Ojos cerrados + boca mínima","Z")]
OJOS=[("neutro","Abierto"),("inocente","Desvío"),("sospecha","Sospecha"),("lunes","Caído"),("foco","Foco"),("plan","Disparejo"),("furia","En V"),("feliz","Arco"),("sueno","Cerrado"),("burla","Guiño"),("fan","Estrella"),("ko","Espiral"),("susto","Entero")]
BOCAS=[("recta","Recta"),("lado","De lado"),("w","En w"),("o","En o"),("z","Mínima"),("dientes","Dientes"),("risa","Risa"),("lengua","Lengua"),("zig","Zigzag"),("grito","Grito")]
VB="-14 -14 284 400"
def capa(F): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{VB}" width="284" height="400">{F.paths()}</svg>'
def solo_ojos(e,base=False):
    F=Fig(); x=EXP[e]
    if base: F.add(INK,craneo())
    ojo(F,EL,**{**dict(side=-1),**x["l"]}); ojo(F,ER,**{**dict(side=1),**x["r"]}); return F
def solo_boca(k,base=False):
    F=Fig(); 
    if base: F.add(INK,craneo(44 if k=="grito" else 0))
    if base: nariz(F)
    boca(F,k); return F
# --- piezas articuladas ---
def piezas(E,v):
    """piezas sueltas con su pivote (en las mismas coordenadas del personaje)"""
    P={}; f=lambda:E.fig()
    def add(n,F,pv,z,papa): P[n]=dict(F=F,pivot=pv,z=z,parent=papa)
    if v=="frente":
        F=f(); F.L=cab(E,"frente").L; add("cabeza",F,(128,300),60,"torso")
        F=f(); pon_collar(E,F,[(84,317),(128,337),(172,317)],128,350); add("collar",F,(128,318),50,"torso")
        F=f(); E.masa(F,blob([(104,300),(152,300),(168,340),(179,388),(180,424),(164,448),(128,454),(92,448),(76,424),(77,388),(88,340)])); add("torso",F,(128,434),20,"raiz")
        for s,n in ((-1,"brazo-izq-dibujo"),(1,"brazo-der-dibujo")):
            F=f(); S_=(128+s*33,340); g=brush(brazo_pts(S_,0,0),[17,22,30] if not E.b else [19,22,27],n=10); F.add(INK,g.buffer(1.5 if E.b else 0)); 
            if E.b: F.add(WHITE,g.buffer(-5.6)); 
            add(n,F,S_,40,"torso")
            F=f(); c=(128+s*26,426); t=(128+s*36,PISO-15); o=5*s; ft=rpoly([(t[0]-25+o,t[1]+14,9),(t[0]-23+o,t[1]-10,13),(t[0]+23+o,t[1]-10,13),(t[0]+25+o,t[1]+14,9)]); g=U(brush([c,((c[0]+t[0])/2+1.5*s,(c[1]+t[1])/2),t],[44,42,40],n=8),ft).buffer(5).buffer(-5)
            E.masa(F,g); raya2(E,F,t[0]+o*1.2,t[1]+5,-o,2,11,12); add(n.replace("brazo","pierna"),F,c,10,"torso")
        F=f(); E.cola(F,cola_pts((180,436),8,(24,34,20,-22,-30)),WT); add("cola",F,(180,436),5,"torso")
    else:
        F=f(); F.L=cab(E,"perfil").L; add("cabeza",F,(128,300),60,"torso")
        F=f(); pon_collar(E,F,[(90,318),(132,337),(172,321)],158,346); add("collar",F,(128,318),50,"torso")
        F=f(); E.masa(F,blob([(106,298),(150,298),(168,344),(174,394),(168,432),(140,452),(108,450),(86,424),(88,352)])); add("torso",F,(126,434),20,"raiz")
        for n,dx,z in (("brazo-cerca",-4,70),("brazo-lejos",6,2)):
            F=f(); S_=(128+dx,340); g=brush(brazo_pts(S_,0,0),[19,24,31] if not E.b else [20,22,27],n=10); F.add(INK,g.buffer(1.5 if E.b else 0)); 
            if E.b: F.add(WHITE,g.buffer(-5.6))
            add(n,F,S_,z,"torso")
        for n,dx,z in (("pierna-cerca",-5,25),("pierna-lejos",9,8)):
            F=f(); c=(126+dx,434); t=(126+dx,PISO-13); g=U(brush([c,(c[0]+1,(c[1]+t[1])/2),t],[38,36,32],n=10),pie_lado(E,F,t,0,True)).buffer(5).buffer(-5); E.masa(F,g); raya2(E,F,t[0]+25,t[1]+3,8,2,9,8); add(n,F,c,z,"torso")
        F=f(); E.cola(F,cola_pts((92,436),200,(-28,-34,-22,14,26)),WT); add("cola",F,(92,436),5,"torso")
    return P
def escribe(p,s): os.makedirs(os.path.dirname(p),exist_ok=True); open(p,"w").write(s)
def exportar(out):
    rj={}
    for E,en in ((MISI,"mascota"),(NALAY,"nalay")):
        for k,F in vistas_T(E): escribe(f"{out}/poses-t/suyu-misi-{en}-t-{k}.svg",F.svg(title=("Nalay" if E.b else "Misi")+", pose T"))
        for k,*_ in EMO:
            F=(cabeza(k) if not E.b else cabeza_b(MAP_B.get(k,k))); escribe(f"{out}/emociones/suyu-misi-{en}-emocion-{k}.svg",F.svg(title="Nalay" if E.b else "Misi"))
        for v in ("frente","perfil"):
            PZ=piezas(E,v)
            if not E.b:   # linea blanca de separacion: misma pieza, 5 px mas grande y en blanco
                for n in [q for q in PZ if q in("cabeza","collar") or (q.startswith("brazo") and q!="brazo-lejos")]:
                    d=PZ[n]; F=Fig(); F.add(WHITE,d["F"].sil().buffer(5)); PZ[n+"-separacion"]=dict(F=F,pivot=d["pivot"],z=d["z"]-1,parent=d["parent"])
            for n,d in PZ.items():
                x0,y0,x1,y1=d["F"].sil().bounds; x0-=4;y0-=4;x1+=4;y1+=4; pv=d["pivot"]; fn=f"piezas/{en}-{v}/{n}.svg"
                escribe(f"{out}/{fn}",f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{f(x0)} {f(y0)} {f(x1-x0)} {f(y1-y0)}" width="{f(x1-x0)}" height="{f(y1-y0)}">{d["F"].paths()}</svg>')
                rj.setdefault(f"{en}-{v}",{})[n]=dict(archivo=fn,posicion=[round(x0,1),round(y0,1)],tamano=[round(x1-x0,1),round(y1-y0,1)],pivote=[round(pv[0]-x0,1),round(pv[1]-y0,1)],articulacion=[pv[0],pv[1]],z=d["z"],padre=d["parent"])
    for k,_ in OJOS: escribe(f"{out}/cara-por-partes/ojos-{k}.svg",capa(solo_ojos(k)))
    for k,_ in BOCAS: escribe(f"{out}/cara-por-partes/boca-{k}.svg",capa(solo_boca(k)))
    F=Fig(); F.add(INK,craneo()); escribe(f"{out}/cara-por-partes/base-cabeza.svg",capa(F)); F=Fig(); F.add(INK,craneo(44)); escribe(f"{out}/cara-por-partes/base-cabeza-susto.svg",capa(F))
    F=Fig(); cachetes(F); nariz(F); escribe(f"{out}/cara-por-partes/cachetes-y-nariz.svg",capa(F))
    escribe(f"{out}/piezas/rig.json",json.dumps(dict(unidad="px del dibujo; piso en y=491, eje en x=128",huesos=dict(brazo=list(BR),pierna=list(PI)),vistas=rj),ensure_ascii=False,indent=1))
if __name__=="__main__": exportar(sys.argv[1])
