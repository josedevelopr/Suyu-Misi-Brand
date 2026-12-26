"""Misi Boceto: el mismo Misi dibujado a plumon. Linea a mano, ojos de punto, cola a tinta."""
from misi import *
import random
class Fig(Fig): trap=.7
_n=[0]
def semilla(k): _n[0]=k
def mano(pts,w=8,amp=1.3,smooth=True,punta=.72,cerr=False):
    """linea de plumon: tiembla un poco y varia de grosor"""
    _n[0]+=1; r=random.Random(_n[0]*7919)
    P=spl(pts,14,cerr) if smooth and len(pts)>2 else np.vstack([np.linspace(np.array(a,float),np.array(b,float),max(6,int(math.dist(a,b)/7)),endpoint=False) for a,b in zip(pts,pts[1:])]+[np.array([pts[-1]],float)])
    if cerr: P=np.vstack([P,P[:1]])
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; L=s[-1]
    T=np.gradient(P,axis=0); T/=np.maximum(np.linalg.norm(T,axis=1),1e-6)[:,None]; N=np.c_[-T[:,1],T[:,0]]
    f1,f2,f3=[r.uniform(0,6.28) for _ in range(3)]; l1,l2=r.uniform(70,110),r.uniform(30,46)
    if cerr: l1=L/max(1,round(L/l1)); l2=L/max(1,round(L/l2))
    a=amp*min(1,L/60); d=a*(.75*np.sin(6.283*s/l1+f1)+.35*np.sin(6.283*s/l2+f2))
    Q=P+N*d[:,None]; W=w*(1+.10*np.sin(6.283*s/(l1*.8)+f3))
    if not cerr: e=min(26,L*.25); W=W*(punta+(1-punta)*np.clip(np.minimum(s,L-s)/e,0,1))
    cs=[Point(*p).buffer(q/2,quad_segs=10) for p,q in zip(Q,W)]
    return unary_union([unary_union([x,y]).convex_hull for x,y in zip(cs,cs[1:])])
def L(F,pts,w=8,c=INK,**k): F.add(c,mano(pts,w,**k)); return F
def forma(F,pts,w=8,cerr=False,fill=WHITE,smooth=True,**k):
    """rellena de blanco y traza el borde (abierto o cerrado)"""
    P=spl(pts,14,cerr) if smooth else pts
    F.add(fill,Polygon(P).buffer(0)); F.add(INK,mano(pts,w,smooth=smooth,cerr=cerr,**k)); return F

# ---- cabeza ----
OI,OD=(39,2),(217,6)
def cab_b(F,jaw=0):
    izq=[(24,296),(9,262),(16,216),(27,120),OI]; der=[OD,(222,40)]; der2=[(226,80),(236,160),(240,216),(248,260),(234,294)]
    men=[(236,290),(200,312),(128,317),(56,312),(20,290)] if not jaw else [(236,290),(214,318),(190,352),(128,368),(66,352),(42,318),(20,290)]
    V=[(39,2),(88,74),(127,122)]; V2=[(127,122),(168,72),(217,6)]
    pol=Polygon(list(spl(izq,14))+list(spl(V,10))+list(spl(V2,10))+[OD,(222,40),(205,62),(226,80)]+list(spl(der2,14))+list(spl(men,14))).buffer(0)
    F.add(WHITE,pol)
    F.add(INK,U(mano(izq,8.4),mano(V,8.4,amp=1),mano(V2,8.4,amp=1),mano(der,8,amp=.4),mano([(222,40),(204,61),(227,80)],7.4,amp=.3,smooth=False),mano(der2,8.4),mano(men,8.8)))
    return F
def bigotes(F,dy=0):
    for a,b in (((34,254),(-8,250)),((36,270),(-2,281)),((222,254),(264,249)),((220,270),(258,281))): L(F,[a,((a[0]+b[0])/2,(a[1]+b[1])/2-1),b],5.6,amp=1,punta=.45) if 0 else F.add(INK,brush([(a[0],a[1]+dy),((a[0]+b[0])/2,(a[1]+b[1])/2-1.5+dy),(b[0],b[1]+dy)],[4,6.4,3]))
def punto(F,x,y=H,r=13,k=1.12):
    """la pupila de Misi: media luna con base recta"""
    F.add(INK,circ(x,y,r,r*k*1.25).intersection(box(x-99,y-99,x+99,y+1)).buffer(1.6))
XL,XR=78,178
def sombra_raya(F,x,y,n=5,sp=8,h=15,w=3.6,c=INK):
    for i in range(n): F.add(c,brush([(x+i*sp+h*.35,y-h/2),(x+i*sp-h*.35,y+h/2)],[w,w*.7]))
def cara_b(F,e):
    y=H+38; big=True
    if e=="aja": punto(F,XL); punto(F,XR); L(F,[(112,y+1),(128,y-2),(146,y+2)],6.6,amp=.6)
    elif e=="eh":
        punto(F,XL,H-4,13); punto(F,XR,H-4,13); F.add(INK,rpoly([(114,y+9,3),(128,y-10,3),(145,y+8,3)]))
        L(F,[(58,H-46),(76,H-54),(94,H-50)],6,amp=.5); L(F,[(164,H-34),(180,H-38),(198,H-32)],6,amp=.5)
    elif e=="sospecha":
        for x in (XL,XR): punto(F,x+12,H,12); F.add(WHITE,box(x-40,H-60,x+44,H-10)); L(F,[(x-30,H-7),(x+2,H-10),(x+36,H-8)],7.4,amp=.7)
        L(F,[(116,y+4),(138,y+5),(160,y-6)],6.6,amp=.5)
    elif e=="plan":
        punto(F,XL+4); punto(F,XR-2); L(F,[(48,H-40),(76,H-30),(104,H-18)],8,amp=.6); L(F,[(152,H-44),(178,H-54),(206,H-46)],7,amp=.6)
        m=blob([(76,y-11),(128,y+1),(182,y-18),(187,y-10),(166,y+20),(126,y+27),(88,y+13)]); F.add(WHITE,m); F.add(INK,m.buffer(3).difference(m.buffer(-3)))
        for a,b in ((100,104),(122,123),(144,142),(164,160)): F.add(INK,brush([(a,y-22),(b,y+36)],[3.6,3.4]).intersection(m))
    elif e in("contento","fan"):
        if e=="contento":
            for x in (XL,XR): L(F,[(x-24,H-2),(x-13,H-19),(x,H-25),(x+13,H-19),(x+24,H-2)],8.4,amp=.5)
        else:
            for x in (XL,XR): st=star(x,H-14,25,rd=2,rot=-84,inner=.5); F.add(INK,st.buffer(5)); F.add(GREEN,st)
        m=blob([(88,y-12),(94,y-15),(128,y-9),(162,y-15),(168,y-12),(162,y+13),(146,y+27),(128,y+30),(110,y+27),(94,y+13)]); F.add(INK,m.buffer(2)); F.add(WHITE,circ(130,y+32,25,17).intersection(m.buffer(-3)))
    elif e=="llanto":
        for s,x in ((-1,XL),(1,XR)):
            r=Polygon([(x-13,H-6),(x+13,H-6),(x+15,292),(x+17,330),(x-17,330),(x-15,292)]).intersection(box(0,0,300,308)); F.add(WHITE,r); F.add(CYAN,r)
            L(F,[(x-15,H-2),(x-16,266),(x-17,306)],5,amp=.8); L(F,[(x+15,H-2),(x+16,266),(x+17,306)],5,amp=.8); F.add(WHITE,brush([(x+2,H+20),(x+1,H+44)],[5,4]))
            L(F,[(x-26,H-14),(x-10,H-5),(x+10,H-5),(x+26,H-14)],8.4,amp=.5)
        m=blob([(112,y+14),(116,y-4),(128,y-10),(140,y-4),(145,y+14),(137,y+11),(128,y+16),(119,y+11)]); F.add(INK,m.buffer(1.5)); big=False
    elif e=="roche":
        punto(F,XL-14,H,10); punto(F,XR-14,H,10); sombra_raya(F,46,H+22,6,8); sombra_raya(F,166,H+22,6,8)
        L(F,[(108,y+2),(117,y-5),(127,y+3),(137,y-5),(147,y+2)],6,amp=.2); big=False
        L(F,[(54,H-40),(72,H-48),(88,H-46)],5.6,amp=.4); L(F,[(160,H-46),(176,H-48),(194,H-40)],5.6,amp=.4)
    elif e=="furia":
        punto(F,XL+4,H,12); punto(F,XR-4,H,12); 
        F.add(WHITE,U(Polygon([(40,H-60),(112,H-60),(112,H-6),(44,H-28)]),Polygon([(216,H-60),(144,H-60),(144,H-6),(212,H-28)])))
        L(F,[(44,H-34),(78,H-22),(110,H-6)],11,amp=.7); L(F,[(212,H-34),(178,H-22),(146,H-6)],11,amp=.7)
        L(F,[(90,y+12),(103,y-4),(116,y+12),(129,y-4),(142,y+12),(155,y-4),(168,y+11)],7,smooth=False,amp=.4)
        for p in ([(184,150),(188,162),(178,168)],[(204,164),(194,166),(192,178)],[(196,144),(198,154),(209,155)]): F.add(INK,brush(p,[5,6,5]))
    elif e=="susto":
        for s,x in ((-1,XL-2),(1,XR+2)): F.add(INK,circ(x,H-20,35,40)); F.add(WHITE,circ(x+s,H-20,27.5,32.5)); F.add(INK,circ(x+s*2,H-18,5.5))
        m=rpoly([(106,y+2,9),(150,y+2,9),(164,y+62,17),(92,y+62,17)]); F.add(INK,m.buffer(3)); F.add(WHITE,circ(128,y+66,25,17).intersection(m.buffer(-3)))
        for i,h in enumerate((34,46,38,28)): F.add(INK,brush([(176+i*12,118),(177+i*12,118+h)],[4,2]))
    elif e=="ko":
        for x in (XL,XR): L(F,[(x-19,H-30),(x+19,H+4)],9,amp=.5); L(F,[(x+19,H-30),(x-19,H+4)],9,amp=.5)
        L(F,[(100,y+3),(114,y-4),(128,y+4),(142,y-4),(156,y+3)],6.6,amp=.3); t=rpoly([(132,y+3,2),(152,y+1,2),(155,y+24,10),(137,y+26,10)]); F.add(INK,t.buffer(4)); F.add(WHITE,t); F.add(INK,brush([(144,y+6),(146,y+15)],[3,2.4]))
    elif e=="sueno":
        for x in (XL,XR): L(F,[(x-26,H-8),(x-10,H+2),(x+10,H+2),(x+26,H-8)],8,amp=.4)
        F.add(INK,circ(130,y+2,8,9)); F.add(WHITE,circ(130,y+3,3.6,4.6))
    elif e=="burla":
        L(F,[(XL-20,H-34),(XL+20,H-15)],8.4,amp=.4); L(F,[(XL+20,H-15),(XL-20,H+3)],8.4,amp=.4); punto(F,XR); L(F,[(160,H-40),(178,H-48),(198,H-42)],6,amp=.4)
        L(F,[(104,y-3),(118,y+4),(136,y+4),(156,y-6)],6.6,amp=.4); t=rpoly([(126,y+4,2),(148,y+2,2),(152,y+27,11),(131,y+29,11)]); F.add(INK,t.buffer(4)); F.add(WHITE,t); F.add(INK,brush([(138,y+7),(141,y+17)],[3,2.4]))
    elif e=="harto":
        for x in (XL,XR): punto(F,x,H,12); F.add(WHITE,box(x-40,H-60,x+40,H-9)); L(F,[(x-29,H-6),(x,H-10),(x+29,H-6)],7.4,amp=.5); F.add(INK,brush([(x-18,H+12),(x,H+16),(x+18,H+12)],[2.6,4.4,2.6]))
        L(F,[(108,y+8),(128,y+2),(150,y+9)],6.6,amp=.5)
    if e!="susto": bigotes(F)
CARAS_B=[("aja","Ajá"),("eh","¿Eh?"),("sospecha","Sospecha"),("plan","Tiene un plan"),("burla","Burla"),("contento","Contento"),("fan","Fan"),("llanto","Llanto"),("roche","Roche"),("furia","Furia"),("susto","Susto"),("harto","Harto"),("ko","KO"),("sueno","Sueño")]
def cabeza_b(e="aja"):
    semilla(sum(map(ord,e))%50*20+3); F=Fig(); cab_b(F,44 if e=="susto" else 0); cara_b(F,e); return F
def sobre_b(F,h): F.put(h); return F
def collar_b(F,pts,x,y,r=17,w=13,rot=-82):
    F.add(INK,brush(pts,[w+9,w+11,w+9])); F.add(RED,brush(pts,[w,w+1,w])); F.add(INK,star(x,y,r+7,rd=3,rot=rot,inner=.53)); F.add(GREEN,star(x,y,r,rd=1.5,rot=rot,inner=.48))
def brazo(F,pts,w,ab=True,dd=None):
    """brazo hueco: contorno blanco con linea, abierto en el hombro"""
    g=brush(pts,w); hombro(F,g,pts[0],w[0],ab)
def hombro(F,g,p,w,ab=True):
    o=g.buffer(3.8); i=g.buffer(-3.4)
    if ab:
        c=circ(p[0],p[1],w/2+6); a=o.difference(i).difference(c).buffer(-2.6).buffer(2.6)  # puntas redondas
        F.add(WHITE,U(i,circ(p[0],p[1],w/2+2.5).intersection(F.sil().buffer(-6)))); F.add(INK,a)
        # quita restos de linea sueltos dentro del hombro
        F.L=[(k,limpia(g.difference(U(i,circ(p[0],p[1],w/2+2.5))),c)) if k==INK and g is not a and g.intersects(c) else (k,g) for k,g in F.L]
    else: F.add(INK,o); F.add(WHITE,i)
def limpia(g,c):
    gs=[g] if g.geom_type=="Polygon" else list(g.geoms); return unary_union([q for q in gs if not (q.area<110 and q.intersects(c))]) if len(gs)>1 else g
def ded(F,x,y,rot=0,n=2,L_=10,sp=10):
    for i in range(n): o=(i-(n-1)/2)*sp; F.add(INK,af.rotate(brush([(x+o,y-L_/2),(x+o,y+L_/2)],[4,2.6]),rot,origin=(x,y)))
def torso_b(F):
    forma(F,[(103,306),(95,340),(85,384),(80,424),(74,456),(56,470),(56,484),(84,492),(112,486),(118,470),(121,455),(128,451),(135,455),(138,470),(144,486),(172,492),(200,484),(200,470),(182,456),(176,424),(171,384),(161,340),(153,306)],8)
    ded(F,72,481,8); ded(F,184,481,-8)

# ---- poses ----
def b_frontal(e="aja",t="?"):
    semilla(11); F=Fig(); cola(F,t,226,462,1.06); torso_b(F)
    brazo(F,[(96,336),(72,366),(61,398),(63,424)],[15,17,20,25]); brazo(F,[(160,336),(184,366),(195,398),(193,424)],[15,17,20,25])
    collar_b(F,[(86,317),(128,333),(170,317)],128,345); return sobre_b(F,cabeza_b(e).tf(rot=-4,o=(128,300)))
def hoja(F,x,y,rot,w=150,h=104,txt=None,ray=True):
    G=Fig(); q=[(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]
    G.add(WHITE,Polygon(q)); G.add(INK,U(*[mano([a,b],6,amp=.9) for a,b in zip(q,q[1:]+q[:1])]))
    if ray:
        for i in range(9): x0=-w*.32+i*w*.05; G.add(INK,brush([(x0+18,-h*.20),(x0-8,h*.12)],[3.6,2.8]))
        for k in (0,1): L(G,[(-w*.34,h*.24+k*12),(w*(.30-.18*k),h*.24+k*12)],3.6,amp=.6)
    if txt: txt(G)
    F.put(G.tf(rot=rot,dx=x,dy=y))
def b_final():
    """rodeado de versiones finales"""
    semilla(40); F=Fig(); cola(F,"...",210,462,1.0)
    forma(F,[(100,306),(88,346),(76,392),(70,450),(186,450),(180,392),(168,346),(156,306)],8)
    collar_b(F,[(86,317),(128,333),(170,317)],128,345); F.put(cabeza_b("harto").tf(rot=5,o=(128,300)))
    for i in range(7): 
        y=478-i*21; dx=(5,-7,4,-3,8,-5,2)[i]; q=[(318+dx,y-20),(496+dx,y-20),(496+dx,y),(318+dx,y)]
        F.add(WHITE,Polygon(q)); F.add(INK,U(*[mano([a,b],6,amp=.7) for a,b in zip(q,q[1:]+q[:1])]))
    def t(G):
        g=[[(-58,18),(-58,-20),(-36,-20)],[(-58,-2),(-40,-2)],[(-24,18),(-24,-20)],[(-10,18),(-10,-20),(10,18),(10,-20)],[(22,18),(34,-20),(46,18)],[(27,6),(41,6)],[(58,-20),(58,18),(76,18)]]
        for p in g: G.add(INK,mano([(x-24,y) for x,y in p],6.4,amp=.5,smooth=False))
    F.add(INK,mano([(-120,482),(560,482)],8,amp=1.2))
    hoja(F,408,304,-6,218,76,t,False)
    G=Fig(); L(G,[(-14,-16),(14,-16),(-4,20)],6.4,smooth=False,amp=.4); F.put(G.tf(rot=-6,dx=486,dy=296))
    hoja(F,-24,440,-9,150,96); hoja(F,70,462,6,150,92); brazo(F,[(104,362),(84,398),(78,424)],[15,18,24]); 
    g=af.rotate(blob([(262,96),(276,126),(272,146),(255,146),(251,126)]),-8); F.add(INK,g.buffer(5)); F.add(CYAN,g)
    return F
def b_susto():
    semilla(70); F=Fig(); cola(F,"!",250,456,1.0,0,22)
    b=blob([(100,330),(156,330),(174,392),(184,440),(166,474),(128,482),(90,474),(72,440),(82,392)]); b=pelos(b,[(78,396,200,30),(73,420,188,32),(76,446,172,30),(178,396,-20,30),(183,420,-8,32),(180,446,8,30)])
    for p in ([(96,462),(62,500),(28,514)],[(160,462),(194,500),(228,514)]): brazo(F,p,[24,22,27],False)
    F.add(INK,b.buffer(3.6)); F.add(WHITE,b.buffer(-3.6)); ded(F,20,514,80); ded(F,236,514,100)
    for p in ([(96,370),(36,366),(-20,320)],[(160,370),(220,366),(276,320)]): brazo(F,p,[16,18,26])
    ded(F,-24,315,130); ded(F,280,315,50); lineas(F,128,190,205,258,[-128,-109,-71,-52,-90],(3,9)); L(F,[(50,586),(128,590),(206,586)],7,amp=1)
    F.put(cabeza_b("susto").tf(rot=3,o=(128,300))); return F
def b_llanto():
    semilla(90); F=Fig(); 
    ch=blob([(-120,482),(-80,462),(0,456),(128,452),(256,456),(336,462),(380,482),(330,502),(220,508),(128,512),(30,508),(-70,502)]); F.add(INK,ch.buffer(3.6)); F.add(CYAN,ch.buffer(-3.4)); 
    for a in ([(-66,484),(-40,478),(-14,482)],[(268,486),(296,480),(322,484)]): F.add(WHITE,brush(a,[4,6,4]))
    F.add(INK,brush([(196,462),(240,452),(262,424),(252,396),(272,378)],[24,26,26,24,15])); 
    forma(F,[(102,306),(80,356),(58,414),(56,462),(80,484),(176,484),(200,462),(198,414),(176,356),(154,306)],8)
    for x in (94,162): F.add(INK,blob([(x-30,488),(x-20,468),(x+20,468),(x+30,488)]).buffer(3)); F.add(WHITE,blob([(x-30,488),(x-20,468),(x+20,468),(x+30,488)]).buffer(-3.6)); ded(F,x,482,0)
    for s in (-1,1):
        c=128+s*92
        for q,w in (([(c,232),(c+s*52,196),(c+s*94,240),(c+s*108,330)],[13,17,15,8]),([(c,240),(c+s*34,222),(c+s*62,268),(c+s*70,350)],[11,14,12,7])):
            g=brush(q,w); F.add(INK,g.buffer(4)); F.add(CYAN,g)
    brazo(F,[(98,346),(74,380),(92,414)],[15,19,25]); brazo(F,[(158,346),(182,380),(164,414)],[15,19,25]); collar_b(F,[(84,317),(128,333),(172,317)],128,345)
    F.put(cabeza_b("llanto").tf(rot=0,o=(128,300))); return F
def b_compila():
    semilla(120); F=Fig(); cola(F,"!",38,470,.86,0,-24)
    for p in ([(110,430),(94,470),(62,492)],[(150,430),(170,470),(174,512)]): brazo(F,p,[26,24,26],False)
    forma(F,[(103,306),(90,346),(80,396),(84,436),(108,452),(146,452),(172,436),(176,396),(166,346),(153,306)],8)
    brazo(F,[(98,342),(40,322),(-2,270),(-14,214)],[15,18,20,26]); brazo(F,[(158,342),(222,322),(268,262),(282,180)],[15,18,20,26]); ded(F,-15,208,0); ded(F,283,174,6)
    collar_b(F,[(84,317),(128,333),(172,317)],128,345)
    st=star(290,92,58,rd=4,rot=-84,inner=.5); F.add(INK,st.buffer(8)); F.add(GREEN,st); lineas(F,290,92,78,112,[-130,-54,-14,22,-92],(4,11))
    L(F,[(60,560),(116,564),(186,560)],7,amp=1); L(F,[(12,540),(16,552)],6); L(F,[(232,540),(228,552)],6)
    F.put(cabeza_b("contento").tf(rot=-7,o=(128,300))); return F
def b_furia():
    semilla(150); F=Fig(); cola(F,"!",222,474,.98,0,14)
    torso_b(F); 
    for s in (-1,1):
        g=brush([(128+s*32,338),(128+s*82,352),(128+s*98,392),(128+s*72,412)],[15,19,24,31]); hombro(F,g,(128+s*32,338),15); ded(F,128+s*68,414,90,2,9,9)
    collar_b(F,[(86,317),(128,333),(170,317)],128,345); F.put(cabeza_b("furia").tf(rot=0,o=(128,300)))
    p=[(128+(16+62*abs(math.sin(t*.83)))*1.35*math.cos(t*2.1),-52+(12+34*abs(math.sin(t*.83+.6)))*math.sin(t*2.1)) for t in np.linspace(0,19,230)]; F.add(INK,brush(p,[4,6.6,6.6,6.6,4],smooth=False))
    for a,b in (((14,-60),(-14,-74)),((22,-14),(-4,-4)),((242,-60),(270,-74)),((234,-14),(260,-4))): F.add(INK,brush([a,b],[7,3]))
    for x in (30,226): L(F,[(x-22,508),(x+22,508)],6,amp=.6)
    return F
def b_siesta():
    """dormido sobre la laptop"""
    semilla(180); F=Fig(); cola(F,"z",330,420,1.05)
    forma(F,[(176,470),(178,404),(226,352),(284,356),(326,404),(334,470)],8)
    F.add(INK,mano([(-120,476),(460,476)],8.4,amp=1.2))
    F.put(cabeza_b("sueno").tf(sc=1.0,rot=-10,o=(128,300),dx=26,dy=156))
    q=[(-104,470),(-134,356),(-20,340),(6,470)]; F.add(WHITE,Polygon(q)); F.add(INK,U(*[mano([a,b],7,amp=.8) for a,b in zip(q,q[1:]+q[:1])])); F.add(INK,star(-64,408,17,rd=1,inner=.5))
    brazo(F,[(230,452),(178,462),(130,462)],[22,22,27],False); ded(F,126,462,90)
    b=circ(196,418,25); F.add(INK,b.buffer(5)); F.add(CYAN,b); F.add(WHITE,brush([(181,414),(185,405),(193,401)],[4,6,4]))
    for x,y,k in ((262,232,.5),(316,186,.72)): F.add(INK,af.translate(af.scale(mano([(-26,-30),(26,-30),(-26,30),(26,30)],12,smooth=False,amp=1),k,k,origin=(0,0)),x,y))
    return F
def b_roche():
    semilla(210); F=Fig(); cola(F,"~",214,470,.95); torso_b(F)
    collar_b(F,[(86,317),(128,333),(170,317)],128,345); F.put(cabeza_b("roche").tf(rot=4,o=(128,300)))
    for s in (-1,1):
        g=brush([(128+s*32,344),(128+s*72,362),(128+s*62,392),(128+s*16,398)],[15,19,22,27]); hombro(F,g,(128+s*32,344),15)
    ded(F,142,398,90,2,8,9); ded(F,114,398,90,2,8,9)
    g=af.rotate(blob([(266,120),(279,148),(275,166),(259,166),(256,148)]),-8); F.add(INK,g.buffer(5)); F.add(CYAN,g)
    return F
def b_plan():
    semilla(240); F=Fig(); cola(F,"~",226,470,1.0); torso_b(F); brazo(F,[(96,342),(60,372),(34,360),(20,340)],[15,19,22,27]); brazo(F,[(160,336),(184,366),(195,398),(193,424)],[15,17,20,25]); collar_b(F,[(86,317),(128,333),(170,317)],128,345)
    F.put(cabeza_b("plan").tf(rot=-6,o=(128,300)))
    # plumon enorme al hombro
    P=Fig(); q=[(-15,-150),(15,-150),(15,70),(-15,70)]; P.add(WHITE,Polygon(q)); P.add(INK,U(*[mano([a,b],7,amp=.8) for a,b in zip(q,q[1:]+q[:1])])); P.add(INK,rpoly([(-15,-150,0),(15,-150,0),(8,-180,3),(-8,-180,3)])); P.add(INK,rpoly([(-6,-178,0),(6,-178,0),(3,-200,2),(-7,-196,2)])); P.add(RED,box(-11.5,20,11.5,66)); P.add(INK,box(-15,14,15,21))
    F.put(P.tf(rot=-16,dx=-6,dy=356)); g=circ(12,350,17,15); F.add(INK,g.buffer(3.8)); F.add(WHITE,g.buffer(-3.2)); ded(F,8,350,74,2,9,9)
    return F
POSES_B={"parado":b_frontal,"plan":b_plan,"version-final":b_final,"compila":b_compila,"susto":b_susto,"llanto":b_llanto,"furia":b_furia,"roche":b_roche,"siesta":b_siesta}

FRASES_B={"parado":"¿Y ahora?","plan":"Tengo una idea. Perdón.","version-final":"Versión final 7.","compila":"¡Compiló!","susto":"Era en producción.","llanto":"No guardé.","furia":"En mi máquina sí corre.","roche":"Fui yo. Pero poquito.","siesta":"Cinco minutos más."}
def tinta_b(F):
    """una tinta: linea y estrellas llenas; el resto es la tela"""
    fl=F.flat(); g=unary_union([fl[c].buffer(.3) for c in (INK,GREEN) if c in fl]).buffer(-.3)
    return unary_union([q for q in (g.geoms if hasattr(g,'geoms') else [g]) if q.area>22])
def tinta_b_svg(F,c="#000000",pad=14):
    g=tinta_b(F); x0,y0,x1,y1=g.bounds; w,h=x1-x0+2*pad,y1-y0+2*pad
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{f(x0-pad)} {f(y0-pad)} {f(w)} {f(h)}" width="{f(w)}" height="{f(h)}" role="img"><title>Misi Boceto</title><path fill="{c}" fill-rule="evenodd" d="{path(g)}"/></svg>'
def exportar_b(out):
    import os
    P="suyu-misi-boceto-"
    def w(d,n,s): os.makedirs(f"{out}/{d}",exist_ok=True); open(f"{out}/{d}/{P}{n}.svg","w").write(s)
    for d,it in (("poses",[(k,v()) for k,v in POSES_B.items()]),("caras",[("cara-"+k,cabeza_b(k)) for k,_ in CARAS_B])):
        for k,F in it: w(d,k+"-color",F.svg(title="Misi Boceto")); w(d,k+"-contorno",F.svg(key=11,title="Misi Boceto")); w(d,k+"-1tinta-positivo",tinta_b_svg(F)); w(d,k+"-1tinta-negativo",tinta_b_svg(F,"#FFFFFF"))
if __name__=="__main__":
    import sys; exportar_b(sys.argv[1])
