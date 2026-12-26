"""Esqueleto de Misi. Un mismo juego de articulaciones dibuja a Misi (tinta) y a Nalay (linea)."""
from linea import *
import linea as _l
PISO=491; CX=128
HOMBRO=(128,340); CADERA=(126,434); CUELLO=(128,300)
BR=(46,44); PI=(23,21.5)          # largos: brazo (superior, antebrazo) y pierna (muslo, canilla)
_boil=[0]
def rad(a): return math.radians(a)
def rot(p,a,o): c,s=math.cos(rad(a)),math.sin(rad(a)); x,y=p[0]-o[0],p[1]-o[1]; return (o[0]+c*x-s*y,o[1]+s*x+c*y)

class Est:
    """estilo de dibujo: 'misi' (tinta) o 'nalay' (linea)"""
    def __init__(s,k): s.b=(k=="nalay")
    def fig(s): return Fig()
    def limb(s,F,pts,w,front=True,ab=True):
        g=brush(pts,w,n=10)
        if s.b:
            if front and ab: hombro(F,g,pts[0],w[0]*.72,True) if 0 else s._hueco(F,g,pts[0],w[0])
            else: F.add(INK,g.buffer(1.5)); F.add(WHITE,g.buffer(-5.6))
        elif front: F.add(INK,g,gap=5)
        else: F.add(INK,g)
    def _hueco(s,F,g,p,w):
        """brazo hueco: borra la linea del cuerpo dentro del hombro, sin tocar el collar"""
        o=g.buffer(1.5); i=g.buffer(-5.6); c=circ(p[0],p[1],w/2+3.5); a=o.difference(i).difference(c).buffer(-2.4).buffer(2.4)
        rojo=[h for k,h in F.L if k in(RED,GREEN)]; h=circ(p[0],p[1],w/2-.5)
        if rojo: h=h.difference(U(*rojo).buffer(6))
        F.L=[(k,g2.difference(h) if k==INK else g2) for k,g2 in F.L]; F.add(WHITE,U(i,h.intersection(F.sil().buffer(-8)))); F.add(INK,a)
    def masa(s,F,g,gap=True):
        """cuerpo o pie: g es el poligono"""
        if s.b: F.add(INK,g.buffer(1.5)); F.add(WHITE,g.buffer(-5.8))
        else: F.add(INK,g,gap=5 if gap and F.L else 0)
    def raya(s,F,g): F.add(INK if s.b else WHITE,g)
    def cola(s,F,pts,w): F.add(INK,brush(pts,w,n=10),gap=0)
def raya2(E,F,x,y,r=0,n=2,L_=11,sp=11):
    for i in range(n): o=(i-(n-1)/2)*sp; E.raya(F,af.rotate(brush([(x+o,y-L_/2),(x+o,y+L_/2)],[4,3]),r,origin=(x,y)))

# ---------- cabezas por vista ----------
def snout(sk): return U(sk,circ(214,262,32,30)).buffer(9).buffer(-9)
MAP_B={"neutro":"aja","sospecha":"sospecha","plan":"plan","inocente":"eh","burla":"burla","feliz":"contento","fan":"fan","lunes":"harto","furia":"furia","susto":"susto","ko":"ko","sueno":"sueno","foco":"sospecha"}
def _craneo_b(sk=1,hoc=False,jaw=0,flip=False):
    F=Fig(); cab_b(F,jaw); w,k=F.L[0][1],F.L[1][1]
    if sk!=1: w,k=[af.scale(g,sk,1,origin=(128,300)) for g in (w,k)]
    if hoc:
        b=circ(212,262,30,28); n=U(w,b).buffer(9).buffer(-9); k=U(k.difference(n.buffer(-6).intersection(b.buffer(3))),n.buffer(4).difference(n.buffer(-4)).intersection(b.buffer(7).difference(box(0,0,196,400)))); w=n
    if flip: w,k=[af.scale(g,-1,1,origin=(128,0)) for g in (w,k)]
    return w,k
def cab(E,v="frente",e="neutro",blink=False):
    """v: frente | tres4 | perfil | tres4b | espalda"""
    if not E.b:
        if v in("espalda","tres4b"):
            F=Fig(); k=af.scale(craneo(),-1,1,origin=(128,0)); F.add(INK,k)
            if v=="tres4b":
                for i in (0,1): F.add(WHITE,brush([(232-i*13,H+18),(223-i*13,H+34)],[6,4.4]).intersection(k.buffer(-4)))
            return F
        h=cabeza("sueno" if blink else e)
        if v=="frente": return h
        if v=="tres4": return gira(h,24,.93)
        h=gira(h,70,.86,.9); h.L[0]=(INK,snout(h.L[0][1])); return h
    be="sueno" if blink else MAP_B.get(e,e); _l.semilla(sum(map(ord,be))%50*20+3+_boil[0]*5000); jaw=44 if be=="susto" else 0; F=Fig()
    if v in("espalda","tres4b"):
        w,k=_craneo_b(flip=True); F.add(WHITE,w); F.add(INK,k); lados=((222,254,264,249),(220,270,258,281)) if v=="tres4b" else ()
        for a,b,c,d in lados: F.add(INK,brush([(a,b),((a+c)/2,(b+d)/2-1.5),(c,d)],[4,6.4,3]))
        return F
    w,k=_craneo_b(.9 if v=="perfil" else 1,v=="perfil",jaw); F.add(WHITE,w); F.add(INK,k); G=Fig(); _big=_l.bigotes; _l.bigotes=lambda *a,**q:None
    try: cara_b(G,be)
    finally: _l.bigotes=_big
    dx,sx={"frente":(0,1),"tres4":(24,.93),"perfil":(64,.84)}[v]; lim=w.buffer(-4)
    for c,g in G.L:
        q0=af.translate(af.scale(g,sx,1,origin=(128,0)),dx,0); q=U(*[r.intersection(lim) for r in (q0.geoms if hasattr(q0,'geoms') else [q0]) if r.intersection(lim).area>.55*r.area]); F.add(c,q)
    if be!="susto":
        if v=="frente": bigotes(F)
        elif v=="tres4":
            for a,b,c,d in ((52,254,8,250),(52,270,14,281),(228,254,266,249),(226,270,260,281)): F.add(INK,brush([(a,b),((a+c)/2,(b+d)/2-1.5),(c,d)],[4,6.4,3]))
        else:
            for a,b,c,d in ((112,256,70,252),(114,271,76,282)): F.add(INK,brush([(a,b),((a+c)/2,(b+d)/2-1.5),(c,d)],[4,6.4,3]))
    return F
def pon_cab(E,F,h,**k):
    h=h.tf(**k)
    if not E.b: F.L.append((WHITE,h.L[0][1].buffer(5).intersection(F.sil())))
    F.put(h); return h
def pon_collar(E,F,pts,x,y):
    if E.b: collar_b(F,pts,x,y-2)
    else: collar(F,pts,x,y,20,20)

# ---------- cinematica ----------
def brazo_pts(s,a1,a2,l=BR,k=1):
    """angulos en grados: 0 cuelga, 90 adelante (+x), 180 arriba"""
    e=(s[0]+k*l[0]*math.sin(rad(a1)),s[1]+l[0]*math.cos(rad(a1))); m=(e[0]+k*l[1]*math.sin(rad(a2)),e[1]+l[1]*math.cos(rad(a2))); return [s,e,m]
def pierna_pts(c,t,l=PI,dob=1):
    """IK de dos huesos: de la cadera c al tobillo t; la rodilla dobla hacia adelante"""
    dx,dy=t[0]-c[0],t[1]-c[1]; d=math.hypot(dx,dy); a=math.atan2(dy,dx); z=max(1,d/(sum(l)*.985)); L1,L2=l[0]*z,l[1]*z  # estira si hace falta
    if d<1: d=1
    k=max(-1,min(1,(L1*L1+d*d-L2*L2)/(2*L1*d))); b=a-dob*math.acos(k); r=(c[0]+L1*math.cos(b),c[1]+L1*math.sin(b)); t2=(c[0]+d*math.cos(a),c[1]+d*math.sin(a)); return [c,r,t2]
def pie_lado(E,F,t,ang,front):
    x,y=t; g=blob([(x-17,y+3),(x-15,y-9),(x+4,y-13),(x+25,y-7),(x+37,y+4),(x+34,y+12),(x+8,y+13),(x-13,y+12)]); g=af.rotate(g,ang,origin=(x,y)); return g
def cola_pts(b,a0,cur,seg=31):
    """b: base; a0: angulo inicial (180 = hacia atras, 90 = arriba); cur: giro por tramo"""
    p=[b]; a=a0
    for c in cur: p.append((p[-1][0]+seg*math.cos(rad(a)),p[-1][1]-seg*math.sin(rad(a)))); a+=c
    return p
WT=[24,26,26,24,20,14]

LADO0=dict(hx=0,hy=0,lean=0,hd=0,hdx=0,hdy=0,n=(0,0,0),f=(0,0,0),an=(6,14),af=(-6,4),ta=200,tc=(-28,-34,-22,14,26),sx=1,sy=1,e="neutro",y=0,x=0,garra=0,blink=False)
def lado(E,**p):
    """vista de perfil, mirando a la derecha. n/f: pie cercano y lejano (x, altura, angulo)"""
    p={**LADO0,**p}; F=E.fig(); C=(CADERA[0]+p["hx"],CADERA[1]+p["hy"]); T=lambda q: rot((q[0]+p["hx"],q[1]+p["hy"]),p["lean"],C)
    S=T(HOMBRO); 
    wl=[38,36,32] if not E.b else [30,29,27]; wa=[19,24,31] if not E.b else [20,22,27]
    def pierna(q,dx):
        c=(C[0]+dx,C[1]+2); t=(CADERA[0]+dx+q[0],PISO-13-q[1]); P_=pierna_pts(c,t); t=P_[2]; pie=pie_lado(E,F,t,-q[2],True)
        return U(brush(P_,wl,n=10),pie).buffer(5).buffer(-5),t
    def marca(t,a): k=rot((t[0]+25,t[1]+3),-a,t); raya2(E,F,k[0],k[1],-a+8,2,9,8)
    af_=brazo_pts((S[0]+6,S[1]),*p["af"]); E.limb(F,af_,wa,False)
    E.cola(F,cola_pts(T((92,436)),p["ta"]-p["lean"],p["tc"]),WT)
    gl,tl=pierna(p["f"],9)
    if E.b: F.add(INK,gl.buffer(1.5)); F.add(WHITE,gl.buffer(-5.8))
    else: F.add(INK,gl)
    marca(tl,p["f"][2])
    tor=blob([(106,298),(150,298),(168,344),(174,394),(168,432),(140,452),(108,450),(86,424),(88,352)]); tor=af.rotate(af.translate(tor,p["hx"],p["hy"]),p["lean"],origin=C)
    gc,tc_=pierna(p["n"],-5); cu=U(tor,gc).buffer(7).buffer(-12).buffer(5)
    if E.b: E.masa(F,cu)
    else: F.add(INK,cu,gap=5)
    marca(tc_,p["n"][2])
    pon_collar(E,F,[T(q) for q in ((90,318),(132,337),(172,321))],*T((158,346)))
    cu=T(CUELLO); h=cab(E,"perfil",p["e"],p["blink"]); pon_cab(E,F,h,rot=p["hd"]+p["lean"]*.55,o=CUELLO,dx=cu[0]-CUELLO[0]+p["hdx"],dy=cu[1]-CUELLO[1]+p["hdy"])
    an_=brazo_pts((S[0]-4,S[1]),*p["an"]); 
    if p["garra"]:
        m=an_[2]; d=math.atan2(m[1]-an_[1][1],m[0]-an_[1][0])
        for o in (-.55,0,.55): F.add(INK,brush([(m[0]+9*math.cos(d+o),m[1]+9*math.sin(d+o)),(m[0]+33*math.cos(d+o*.8),m[1]+33*math.sin(d+o*.8))],[13,4])); F.add(WHITE,brush([(m[0]+13*math.cos(d+o),m[1]+13*math.sin(d+o)),(m[0]+29*math.cos(d+o*.8),m[1]+29*math.sin(d+o*.8))],[6,1.5]))
    E.limb(F,an_,wa,True)
    F.huesos=dict(cabeza=(cu[0],cu[1]-110),cuello=cu,hombro=S,cadera=C,mano=an_[2])
    return cierre(F,p)
def cierre(F,p):
    h=getattr(F,"huesos",{}); o=(CX,PISO); A=lambda q:(o[0]+(q[0]-o[0])*p["sx"]+p["x"],o[1]+(q[1]-o[1])*p["sy"]-p["y"])
    if p["sx"]!=1 or p["sy"]!=1 or p["x"] or p["y"]: F.L=[(c,af.translate(af.scale(g,p["sx"],p["sy"],origin=o),p["x"],-p["y"])) for c,g in F.L]
    F.huesos={k:A(v) for k,v in h.items()}; return F

FRENTE0=dict(vista="frente",hy=0,hd=0,hdx=0,hdy=0,al=(24,6),ar=(24,6),cola=None,ta=8,tc=(24,34,20,-22,-30),sx=1,sy=1,e="neutro",y=0,x=0,pl=(0,0),pr=(0,0),blink=False,wk=(1,1))
def frente(E,**p):
    """vista de frente, tres cuartos o espalda. al/ar: brazo a la izquierda y derecha del dibujo (0 cuelga, 90 horizontal, 180 arriba)"""
    p={**FRENTE0,**p}; v=p["vista"]; F=E.fig(); atras=v in("espalda","tres4b"); q=v in("tres4","tres4b"); dy=p["hy"]
    esp=v in("tres4b",)
    tw=[24,26,26,24,20,14]; bs=(180,436+dy) if not q else (92,438+dy)
    def cola_():
        if p["cola"]: 
            g=Fig(); cola(g,p["cola"],222,462+dy,1.08); F.put(g)
        else:
            pts=cola_pts(bs,p["ta"] if not q else 180-p["ta"],p["tc"] if not q else [-c for c in p["tc"]]); E.cola(F,pts,tw)
    if not atras: cola_()
    kx=.94 if q else 1
    sh=blob([(104,296),(152,296),(168,340),(179,388),(182,430),(160,456),(128,452),(96,456),(74,430),(77,388),(88,340)]); sh=af.scale(sh,kx,1,origin=(128,0))
    wl=[52,44,41] if not E.b else [48,42,39]; pies_=[]
    for s,(px,py),dx in ((-1,p["pl"],-32),(1,p["pr"],32)):
        c=(128+dx*.80*kx,426+dy); t=(128+dx*1.13+px,PISO-15-py); o=5*s if not q else (7 if not atras else 5)
        ft=rpoly([(t[0]-25+o,t[1]+14,9),(t[0]-23+o,t[1]-10,13),(t[0]+23+o,t[1]-10,13),(t[0]+25+o,t[1]+14,9)]); pies_.append((brush([c,((c[0]+t[0])/2+1.5*s,(c[1]+t[1])/2),t],wl,n=8),ft,t,o))
    cu=U(af.translate(sh,0,dy),*[U(a,b) for a,b,_,_ in pies_]).buffer(4).buffer(-10).buffer(6); E.masa(F,cu,gap=False)
    if not atras:
        for _,_,t,o in pies_: raya2(E,F,t[0]+o*1.2,t[1]+5,-o,2,11,12)
    wa=[17,22,30] if not E.b else [19,22,27]
    def brz(s,a,k):
        S=(128+s*33*kx,340+dy); l=(BR[0]*k,BR[1]*k); return brazo_pts(S,a[0],a[1],l,s)
    A_=[(brz(-1,p["al"],p["wk"][0]),p["wk"][0]),(brz(1,p["ar"],p["wk"][1]),p["wk"][1])]
    def br(i): pts,k=A_[i]; w=[x*(1.06 if q and i==(0) else (.92 if q else 1)) for x in wa]; E.limb(F,pts,w,True)
    alto=lambda a:a[1]>120 or a[0]>120
    for i,a in enumerate((p["al"],p["ar"])):
        if not alto(a): br(i)
    if atras: 
        RB=[(84,317+dy),(128,334+dy),(172,317+dy)]
        if E.b: F.add(INK,brush(RB,[22,24,22])); F.add(RED,brush(RB,[13,14,13]))
        else: F.add(RED,brush(RB,[20,22,20]),gap=5)
    else:
        o=16 if q else 0; pon_collar(E,F,[(84+o*.2,317+dy),(128+o*.5,337+dy),(172,317+dy)],128+o,350+dy)
    pon_cab(E,F,cab(E,v,p["e"],p["blink"]),rot=p["hd"],o=CUELLO,dx=p["hdx"],dy=p["hdy"]+dy)
    for i,a in enumerate((p["al"],p["ar"])):
        if alto(a): br(i)
    if atras:
        base=(128 if v=="espalda" else 118,432+dy); pts=cola_pts(base,p["ta"]-20,p["tc"]); g=brush(pts,tw,n=10)
        F.L.append((WHITE,g.buffer(5).intersection(F.sil()))); F.add(INK,g)
    F.huesos=dict(cabeza=(128+p["hdx"],190+dy+p["hdy"]),cuello=(128,310+dy),cadera=(128,436+dy)); return cierre(F,p)

def perfil_T(E,e="neutro"):
    S=(114,366)
    # sin brazo colgando: se rehace con la pata hacia camara
    q=lado_sin_brazos(E,e); c=circ(S[0],S[1]+4,18.5,18.5)
    if E.b: q.add(INK,c.buffer(1.5)); q.add(WHITE,c.buffer(-5.6))
    else: q.add(INK,c,gap=5)
    raya2(E,q,S[0],S[1]-4,0,3,9,8); return q
def lado_sin_brazos(E,e):
    old=E.limb; E.limb=lambda *a,**k:None
    try: return lado(E,e=e)
    finally: E.limb=old
def vistas_T(E,e="neutro"):
    T=(90,90); K=dict(al=T,ar=T,ta=4,tc=(14,26,18,-34,-44))
    return [("frente",frente(E,**K,e=e)),("tres-cuartos",frente(E,vista="tres4",**K,wk=(.92,.80),e=e)),("perfil",perfil_T(E,e)),("tres-cuartos-espalda",frente(E,vista="tres4b",**K,wk=(.92,.80))),("espalda",frente(E,vista="espalda",**K))]
MISI=Est("misi"); NALAY=Est("nalay")
