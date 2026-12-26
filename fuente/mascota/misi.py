from trazo import *
H=224   # linea de asomarse (base de los ojos)
EL,ER=79,177; R=47

def craneo(jaw=0):
    m=rpoly([(41,8,18),(127,126,17),(214,13,18),(241,240,0),(15,240,0)])
    j=[(15.6,226),(8,258),(19,291),(58,313),(128,318),(198,313),(237,291),(248,258),(239.4,226)] if not jaw else [(15.6,226),(8,256),(18,288),(44,318),(62,350),(92,368),(128,371),(164,368),(194,350),(212,318),(238,288),(248,256),(239.4,226)]
    low=Polygon(list(spl(j,20))+[(230,150),(26,150)])
    g=U(m,low).buffer(3).buffer(-3)
    n=af.translate(rpoly([(236,58,0),(203,72,3),(238,88,0)]),0,0)
    return g.difference(n)
def half(poly_top_y,ang,cx,cy,s=200):
    """semiplano por encima de una linea inclinada que pasa por (cx,cy)"""
    return af.rotate(box(cx-s,cy-s,cx+s,cy),ang,origin=(cx,cy))
def dome(cx,r=R,line=H,ry=None): return circ(cx,line,r,ry or r*1.04).intersection(box(cx-200,line-300,cx+200,line))

def ojo(F,cx,lid=0,ang=0,px=0,py=0,pr=16,kind="domo",side=1,low=0,r=R):
    if kind=="domo":
        e=dome(cx,r)
        if lid: e=e.difference(half(0,ang,cx,H-r*1.04*(1-lid)))
        if low: e=e.difference(blob([(cx-r-8,H+10),(cx-r*.7,H-low*.6),(cx,H-low),(cx+r*.7,H-low*.6),(cx+r+8,H+10)]))
        F.add(WHITE,e)
        if pr: F.add(INK,circ(cx+px,H+py,pr).intersection(e.buffer(.01)))
    elif kind=="susto":
        F.add(WHITE,circ(cx+side*7,H-24,r*1.1,r*1.24)); F.add(INK,circ(cx+side*7+px,H-24+py,pr))
    elif kind=="feliz":
        F.add(WHITE,brush([(cx-r*.82,H-6),(cx-r*.45,H-30),(cx,H-39),(cx+r*.45,H-30),(cx+r*.82,H-6)],[8,13,14,13,8]))
    elif kind=="cerrado":
        F.add(WHITE,brush([(cx-r*.85,H-10),(cx-r*.4,H-3),(cx,H-1),(cx+r*.4,H-3),(cx+r*.85,H-10)],[6,10,11,10,6]))
    elif kind=="estrella":
        F.add(WHITE,dome(cx,r)); F.add(GREEN,star(cx+px,H-20,25,inner=.5,rd=2))
    elif kind=="apretado":   # > <
        s=side
        F.add(WHITE,U(brush([(cx-s*26,H-40),(cx+s*24,H-18)],[9,13]),brush([(cx+s*24,H-18),(cx-s*28,H+1)],[13,9])))
    elif kind=="espiral":
        F.add(WHITE,circ(cx+side*4,H-16,r*.98))
        p=[(cx+side*4+(2+t*4.0)*math.cos(t*1.3*side),H-16+(2+t*4.0)*math.sin(t*1.3*side)) for t in np.linspace(0,8.4,80)]
        F.add(INK,brush(p,[6,7,7,5],smooth=False))

def cachetes(F,dy=0,c=WHITE):
    for s in (-1,1):
        for k in (0,1):
            x=128+s*(100-k*15)
            F.add(c,brush([(x+5*s*0+4,H+18+dy+k*2),(x-5,H+34+dy+k*2)],[6,4.4]))
def nariz(F,y=H+9,c=WHITE): F.add(c,rpoly([(119,y,3),(137,y,3),(128,y+9.5,3)]))

def boca(F,k):
    y=H+36
    if k=="recta": F.add(WHITE,brush([(106,y+4),(126,y+1),(150,y+5)],[5,8,5]))
    elif k=="lado": F.add(WHITE,brush([(112,y+8),(134,y+10),(158,y+1),(168,y-10)],[4,8,8,4]))
    elif k=="w": F.add(WHITE,brush([(104,y-3),(108,y+6),(118,y+8),(128,y-1),(138,y+8),(148,y+6),(152,y-3)],[4,6,6.5,6,6.5,6,4]))
    elif k=="dientes":
        m=blob([(72,y-9),(78,y-13),(128,y+1),(182,y-20),(190,y-16),(184,y+8),(160,y+29),(124,y+35),(88,y+20)])
        F.add(WHITE,m)
        for x0,x1 in ((94,99),(114,117),(135,135),(155,152),(173,168)): F.add(INK,brush([(x0,y-20),(x1,y+40)],[3.6,3.6]).intersection(m))
        F.add(INK,brush([(68,y+3),(90,y+11),(128,y+17),(164,y+7),(192,y-7)],[3,3.8,3]).intersection(m))
    elif k=="grito":
        m=rpoly([(100,y+4,9),(156,y+4,9),(172,y+66,18),(84,y+66,18)]); F.add(WHITE,m.buffer(4.5)); F.add(RED,m)
        F.add(WHITE,U(rpoly([(103,y+2,0),(118,y+2,0),(110,y+17,2)]),rpoly([(138,y+2,0),(153,y+2,0),(146,y+17,2)])).intersection(m.buffer(3)))
        F.add(PINK,circ(128,y+70,29,20).intersection(m))
    elif k=="risa":
        m=blob([(74,y-14),(80,y-17),(128,y-8),(176,y-17),(182,y-14),(178,y+10),(158,y+31),(128,y+37),(98,y+31),(78,y+10)]); F.add(WHITE,m.buffer(4)); F.add(RED,m)
        F.add(PINK,circ(130,y+38,33,20).intersection(m))
        F.add(WHITE,rpoly([(88,y-20,0),(107,y-18,0),(98,y+6,2)]).intersection(m.buffer(2)))
        F.add(WHITE,rpoly([(149,y-18,0),(168,y-20,0),(158,y+6,2)]).intersection(m.buffer(2)))
    elif k=="o": F.add(WHITE,circ(128,y+9,13,15)); F.add(RED,circ(128,y+10,8.5,10))
    elif k=="zig": F.add(WHITE,brush([(80,y+14),(95,y-3),(110,y+15),(127,y-3),(144,y+15),(161,y-3),(177,y+13)],[6,8,6],smooth=False))
    elif k=="lengua":
        F.add(WHITE,brush([(104,y-1),(116,y+6),(132,y+7),(152,y-2)],[4,6.5,6.5,4]))
        t=rpoly([(126,y+4,2),(150,y+1,2),(154,y+22,11),(134,y+26,11)]); F.add(WHITE,t.buffer(3.4)); F.add(PINK,t); F.add(INK,brush([(139,y+6),(142,y+15)],[2.6,2]))
    elif k=="z": F.add(WHITE,brush([(116,y+4),(128,y+8),(141,y+3)],[4,6,4]))

EXP={
 "neutro":dict(l=dict(),r=dict(),b="recta"),
 "sospecha":dict(l=dict(lid=.46,ang=7,px=17,pr=15),r=dict(lid=.40,ang=7,px=17,pr=15),b="lado"),
 "plan":dict(l=dict(lid=.62,ang=10,px=12,pr=15),r=dict(lid=.22,ang=-14,px=-2,pr=15),b="dientes"),
 "susto":dict(l=dict(kind="susto",pr=6,side=-1),r=dict(kind="susto",pr=6,side=1),b="grito"),
 "feliz":dict(l=dict(kind="feliz"),r=dict(kind="feliz"),b="risa"),
 "furia":dict(l=dict(lid=.42,ang=26,px=9,pr=11),r=dict(lid=.42,ang=-26,px=-9,pr=11),b="zig"),
 "fan":dict(l=dict(kind="estrella"),r=dict(kind="estrella"),b="risa"),
 "sueno":dict(l=dict(kind="cerrado"),r=dict(kind="cerrado"),b="z"),
 "inocente":dict(l=dict(px=-16,py=-24,pr=14),r=dict(px=-16,py=-24,pr=14),b="o"),
 "burla":dict(l=dict(kind="apretado",side=1),r=dict(px=0,py=-6,pr=15),b="lengua"),
 "ko":dict(l=dict(kind="espiral",side=-1),r=dict(kind="espiral",side=1),b="w"),
 "lunes":dict(l=dict(lid=.56,ang=-5,px=-6,pr=15),r=dict(lid=.52,ang=5,px=-6,pr=15),b="recta"),
 "foco":dict(l=dict(lid=.34,ang=0,px=0,py=0,pr=17),r=dict(lid=.34,ang=0,px=0,py=0,pr=17),b="w"),
}
def gira(h,dx,sx,sk=1):
    """gira la cara: la M no cambia, solo se corren los rasgos"""
    k=h.L[0][1]; base=k if sk==1 else af.scale(k,sk,1,origin=(128,300)); r=Fig(); r.L=[(h.L[0][0],base)]
    lim=base.buffer(-5)
    for c,g in h.L[1:]:
        if c==WHITE and g.bounds[0]>205: continue
        r.L.append((c,af.translate(af.scale(g,sx,1,origin=(128,0)),dx,0).intersection(lim)))
    return r
def cabeza(e="neutro",cach=True,nar=True):
    F=Fig(); x=EXP[e]; F.add(INK,craneo(44 if e=="susto" else 0))
    if e in("susto",): cach=nar=False
    if e=="ko": nar=False
    ojo(F,EL,**{**dict(side=-1),**x["l"]}); ojo(F,ER,**{**dict(side=1),**x["r"]})
    if cach: cachetes(F)
    if nar: nariz(F)
    boca(F,x["b"]); return F
def collar(F,pts,x,y,r=19,w=17,rot=-90+8):
    F.add(RED,brush(pts,[w,w+2,w]),gap=5); F.add(INK,star(x,y,r+5,rd=3,rot=rot,inner=.52)); F.add(GREEN,star(x,y,r,rd=1.5,rot=rot,inner=.48))

# ---------------- cuerpo y poses ----------------
def obj(F,c,g,ol=6): F.add(INK,g.buffer(ol)); F.add(c,g)
def dedos(F,x,y,rot=0,n=2,L=11,sp=11):
    for i in range(n):
        o=(i-(n-1)/2)*sp; F.add(WHITE,af.rotate(brush([(x+o,y-L/2),(x+o,y+L/2)],[4,3]),rot,origin=(x,y)))
def cola(F,k,x,y,s=1,gap=0,rot=0):
    """La cola habla: es un signo de puntuacion. (x,y)= punto/base."""
    T=lambda g: af.translate(af.rotate(af.scale(g,s,s,origin=(0,0)),rot,origin=(0,0)),x,y)
    dot=circ(0,0,15)
    if k=="?": g=U(dot,brush([(10,-32),(13,-56),(38,-82),(52,-112),(40,-142),(10,-152),(-14,-138)],[22,25,28,29,28,25,17]))
    elif k=="!": g=U(dot,brush([(6,-34),(14,-90),(22,-150)],[17,30,38]))
    elif k=="~": g=brush([(-14,4),(18,6),(44,-16),(66,-40),(92,-42),(116,-22),(140,-32)],[20,25,27,27,26,22,14])
    elif k=="z": g=brush([(-8,0),(46,0),(6,-52),(66,-52)],[22,24,24,18],smooth=False)
    elif k=="...": g=U(dot,circ(38,-3,13),circ(72,-6,10.5))
    F.add(INK,T(g),gap=gap)
def torso(pie=0):
    """Cuerpo de una sola pieza: saquito con dos patas cortas."""
    return U(blob([(104,296),(152,296),(168,340),(179,388),(182,430),(160,456),(128,452),(96,456),(74,430),(77,388),(88,340)]),
      blob([(74,420),(112,424),(118,470),(114,486),(88,491),(58,486),(56,472),(72,460)]),blob([(182,420),(144,424),(138,470),(142,486),(168,491),(198,486),(200,472),(184,460)])).buffer(5).buffer(-10).buffer(5)
def pies(F): dedos(F,72,480,10,2,11,12); dedos(F,184,480,-10,2,11,12)
def frontal(e="neutro",t="?",rot=-4):
    F=Fig(); cola(F,t,222,462,1.08); F.add(INK,torso()); pies(F)
    F.add(INK,brush([(94,334),(70,364),(58,398),(60,424)],[17,20,24,30]),gap=5); F.add(INK,brush([(162,334),(186,364),(197,398),(195,424)],[17,20,24,30]),gap=5)
    collar(F,[(84,317),(128,337),(172,317)],128,350,20,20)
    return sobre(F,cabeza(e).tf(rot=rot,o=(128,300)))
def sobre(F,h,gap=5): F.L.append((WHITE,h.L[0][1].buffer(gap).intersection(F.sil()))); F.put(h); return F

def cojin(x0,x1,y,w=9): return brush([(x0,y),(x1,y)],[w,w])
def lineas(F,cx,cy,r0,r1,angs,w=(9,2),c=INK):
    for a in angs:
        a=math.radians(a); F.add(c,brush([(cx+r0*math.cos(a),cy+r0*math.sin(a)),(cx+r1*math.cos(a),cy+r1*math.sin(a))],list(w)))

def asomado(e="plan",hole=RED,rim=YEL,sombra=True):
    F=Fig(); cx,cy=128,270
    out=burst(cx,cy,372,rd=3,valley=.70,short=.82)
    if sombra: F.add(INK,U(*[af.translate(out.buffer(9,join_style=1),k*3,k*3) for k in range(10)]))
    else: F.add(INK,out.buffer(9))
    F.add(rim,out); inn=burst(cx,cy+26,238,rd=2,valley=.80,short=.90); F.add(INK,inn.buffer(8)); F.add(hole,inn)
    C=Fig(); C.add(INK,blob([(86,300),(170,300),(236,352),(300,430),(330,540),(128,580),(-74,540),(-44,430),(20,352)]))
    collar(C,[(72,332),(128,356),(186,330)],130,370,23,23)
    clip=U(inn,box(-400,-400,700,cy-40)); C.L=[(c,g.intersection(clip)) for c,g in C.L]; F.put(C)
    for s,p in ((-1,[(66,362),(16,398),(-18,440),(-26,474)]),(1,[(194,362),(240,398),(274,440),(282,474)])):
        F.add(INK,U(brush(p,[26,32,40,46]),brush([(p[-1][0]-8,p[-1][1]+2),(p[-1][0]+8,p[-1][1]+2)],[46,46])),gap=7)
        dedos(F,p[-1][0],p[-1][1]+12,s*4,2,15,15)
    return sobre(F,cabeza(e).tf(sc=1.3,rot=-6,o=(128,300),dy=12),7)

def nofui():
    F=Fig(); F.add(INK,brush([(-70,498),(372,498)],[13,13]))
    F.add(INK,brush([(372,498),(372,560)],[13,8])); F.add(INK,brush([(-40,498),(-40,560)],[13,8]))
    cola(F,"~",40,474,1,0,0) if 0 else F.add(INK,brush([(70,474),(20,478),(-22,470),(-46,440),(-40,404),(-62,384)],[24,26,26,26,24,16]))
    F.add(INK,blob([(102,296),(154,296),(182,350),(204,420),(204,470),(180,492),(76,492),(52,470),(52,420),(74,350)]))
    for x in (96,160):
        F.add(INK,blob([(x-28,482),(x-18,466),(x+18,466),(x+28,482),(x+22,493),(x-22,493)]),gap=5); dedos(F,x,482,0)
    F.add(INK,brush([(88,344),(74,390),(78,440),(86,462)],[18,20,22,26]),gap=5)
    collar(F,[(82,317),(126,337),(172,317)],122,350,20,20)
    # taza cayendo
    t=Fig(); cup=rpoly([(-38,-44,5),(38,-44,5),(32,46,13),(-32,46,13)]); 
    asa=circ(42,0,22,24).difference(circ(42,0,11,13)); t.add(INK,U(cup,asa).buffer(6)); t.add(CYAN,U(asa,cup)); t.add(INK,circ(0,-41,32,6)); t.add(WHITE,star(-1,8,21,rd=1.5,inner=.48))
    t=t.tf(rot=24,dx=402,dy=434); F.put(t)
    for x,y,r in ((452,372,9),(474,398,6),(436,350,6)): F.add(INK,blob([(x,y-r*1.7),(x+r*.9,y+r*.1),(x,y+r),(x-r*.9,y+r*.1)]))
    F.add(INK,brush([(166,346),(232,366),(300,398),(352,412)],[19,22,25,34]),gap=5); dedos(F,360,412,100,2,9,10)
    for a,b in (((470,440),(486,470)),((452,466),(464,498)),((432,488),(440,514))): F.add(INK,brush([a,b],[7,2]))
    return sobre(F,cabeza("inocente").tf(rot=-5,o=(128,300)))

def pelos(g,pts):  # mechones de susto
    return U(g,*[rpoly([(x-11*math.sin(math.radians(a)),y+11*math.cos(math.radians(a)),0),(x+L*math.cos(math.radians(a)),y+L*math.sin(math.radians(a)),1),(x+11*math.sin(math.radians(a)),y-11*math.cos(math.radians(a)),0)]) for x,y,a,L in pts])
def susto():
    F=Fig(); cola(F,"!",252,452,1.0,0,22)
    b=blob([(98,330),(158,330),(180,392),(190,440),(170,478),(128,486),(86,478),(66,440),(76,392)])
    b=pelos(b,[(74,400,200,34),(68,424,190,36),(70,448,170,34),(182,400,-20,34),(188,424,-10,36),(186,448,10,34)])
    F.add(INK,b)
    F.add(INK,U(brush([(92,466),(60,506),(26,520)],[34,28,34]),brush([(164,466),(196,506),(230,520)],[34,28,34])))
    dedos(F,20,520,80); dedos(F,236,520,100)
    F.add(INK,U(brush([(92,366),(34,366),(-22,318)],[20,22,32]),brush([(164,366),(222,366),(278,318)],[20,22,32])),gap=0)
    dedos(F,-26,313,130); dedos(F,282,313,50)
    lineas(F,128,200,205,262,[-128,-112,-68,-52,-90],(4,12)); 
    for i,(x,w) in enumerate(((128,150),)): F.add(INK,circ(x,588,w/1.6,7))
    return sobre(F,cabeza("susto").tf(rot=3,o=(128,300)))

def pad():
    """control inventado, generico"""
    P=Fig(); g=U(rpoly([(-88,-34,24),(88,-34,24),(96,26,24),(-96,26,24)]),brush([(-74,6),(-88,46)],[56,40]),brush([(74,6),(88,46)],[56,40])).buffer(6).buffer(-12).buffer(6)
    P.add(INK,g.buffer(6)); P.add(RED,g); P.add(INK,U(box(-62,-19,-50,17),box(-74,-7,-38,5)).buffer(1.5)); P.add(GREEN,star(56,0,17,rd=1,inner=.5).buffer(0)); 
    P.add(INK,U(brush([(-13,-4),(-5,-4)],[7,7]),brush([(9,-4),(17,-4)],[7,7]))); return P
def gamer():
    F=Fig(); cola(F,"...",268,488,1.05)
    F.add(INK,blob([(98,296),(158,296),(192,350),(218,420),(220,470),(186,498),(70,498),(36,470),(38,420),(64,350)]))
    p=pad().tf(sc=1.18,dx=128,dy=408); F.L.append((WHITE,p.L[0][1].buffer(5).intersection(F.sil()))); F.put(p)
    for s in (-1,1):
        F.add(INK,blob([(128+s*18,500),(128+s*20,478),(128+s*46,466),(128+s*76,476),(128+s*82,500)]),gap=5); dedos(F,128+s*48,488,0,2,12,13)
        F.add(INK,brush([(128+s*46,342),(128+s*112,352),(128+s*136,392),(128+s*112,424)],[19,24,30,38]),gap=5); dedos(F,128+s*103,428,90-s*24,2,9,11)
    collar(F,[(82,317),(128,335),(174,317)],128,345,18,20)
    F=sobre(F,cabeza("foco").tf(o=(128,300),dy=6))
    g=af.rotate(blob([(262,100),(278,134),(274,157),(255,157),(250,134)]),-8); F.add(INK,g.buffer(6)); F.add(CYAN,g); F.add(WHITE,brush([(260,142),(259,150)],[5,4])); return F

def cargando():
    F=Fig(); cola(F,"z",432,436,1.25)
    F.add(INK,blob([(60,470),(90,372),(170,316),(280,308),(380,344),(426,412),(428,462),(396,482),(240,486),(100,484)]))
    F.add(INK,brush([(386,466),(326,472),(286,468)],[42,38,32]),gap=6); dedos(F,286,468,90,2,10,10)
    F=sobre(F,cabeza("sueno").tf(sc=1.06,rot=-9,o=(128,300),dx=-14,dy=160),6)
    b=circ(196,432,36); F.add(WHITE,b.buffer(11)); F.add(INK,b.buffer(6)); F.add(CYAN,b); F.add(WHITE,brush([(174,428),(179,414),(190,407)],[5,8,5]))
    for x,y,k in ((250,236,.5),(312,190,.72)):
        z=brush([(-26,-30),(26,-30),(-26,30),(26,30)],[12,12],smooth=False); F.add(INK,af.translate(af.scale(z,k,k,origin=(0,0)),x,y))
    return F

def zoomies():
    F=Fig()
    F.add(INK,U(brush([(-70,356),(-128,404),(-196,424)],[58,38,30]),brush([(-60,360),(-96,424),(-158,458)],[58,38,30]),blob([(-206,410),(-186,408),(-180,432),(-196,448),(-212,438)]),blob([(-170,444),(-150,440),(-142,462),(-156,480),(-174,472)])))
    F.add(INK,U(brush([(128,372),(214,410),(292,398)],[50,34,30]),brush([(110,376),(180,436),(252,448)],[50,34,30]),circ(296,396,20,17),circ(256,448,20,17)))
    dedos(F,303,396,80,2,10,10); dedos(F,264,448,95,2,10,10); dedos(F,-203,428,60,2,10,10); dedos(F,-164,463,60,2,10,10)
    F.add(INK,brush([(-84,346),(-20,318),(60,330),(136,352)],[78,88,86,80]))
    F.add(INK,circ(-140,318,15)); F.add(INK,brush([(-170,304),(-226,284),(-280,276)],[19,29,37]))
    collar(F,[(104,306),(120,350),(160,384)],140,378,20,20)
    for y,x0,x1 in ((344,-330,-190),(376,-392,-236),(500,-60,40),(500,70,220)): F.add(INK,brush([(x1,y),(x0,y)],[8,2]) if y<450 else brush([(x0,y),(x1,y)],[8,8]))
    n=U(circ(-250,476,25),circ(-284,468,21),circ(-308,486,16),circ(-222,488,17),box(-308,484,-222,502)).buffer(3).buffer(-3); F.add(INK,n.buffer(6)); F.add(WHITE,n)
    return sobre(F,cabeza("fan").tf(sc=1.06,rot=9,o=(128,300),dx=106,dy=16),6)

def perfil(e="neutro"):
    F=Fig(); cola(F,"~",0,0) if 0 else F.add(INK,brush([(92,440),(52,446),(16,420),(8,378),(-14,352),(-40,356)],[24,26,26,26,23,15]))
    F.add(INK,U(blob([(106,296),(150,296),(170,344),(178,396),(172,440),(140,456),(100,452),(82,420),(86,350)]),blob([(98,420),(156,420),(152,468),(172,476),(178,490),(150,494),(104,492),(96,470)])).buffer(5).buffer(-10).buffer(5))
    dedos(F,164,485,80,2,9,9)
    F.add(INK,brush([(124,340),(118,376),(126,412),(134,428)],[18,22,26,31]),gap=5)
    collar(F,[(90,318),(132,338),(172,322)],160,346,17,20)
    h=gira(cabeza(e),70,.86,.9); h.L[0]=(INK,U(h.L[0][1],circ(214,262,32,30)).buffer(9).buffer(-9)); return sobre(F,h.tf(rot=-2,o=(128,300)))
def espalda():
    F=Fig(); F.add(INK,torso())
    F.add(INK,brush([(94,334),(70,364),(58,398),(60,424)],[17,20,24,30]),gap=5); F.add(INK,brush([(162,334),(186,364),(197,398),(195,424)],[17,20,24,30]),gap=5)
    F.add(RED,brush([(84,317),(128,334),(172,317)],[20,22,20]),gap=5)
    h=Fig(); h.add(INK,af.scale(craneo(),-1,1,origin=(128,0))); F=sobre(F,h.tf(rot=3,o=(128,300)))
    c=Fig(); cola(c,"?",128,432,1.0); F.L.append((WHITE,c.L[0][1].buffer(6).intersection(F.sil()))); F.put(c); return F
def tres4(e="sospecha"):
    F=Fig(); cola(F,"~",30,452) if 0 else F.add(INK,brush([(92,440),(50,448),(18,424),(12,384),(-8,360),(-32,362)],[24,26,26,26,23,15]))
    F.add(INK,torso()); dedos(F,82,480,6,2,11,12); dedos(F,192,480,-16,2,11,11)
    F.add(INK,brush([(94,334),(72,366),(64,400),(70,424)],[17,20,24,30]),gap=5); F.add(INK,brush([(162,334),(184,362),(192,394),(186,420)],[17,20,24,30]),gap=5)
    collar(F,[(86,317),(136,338),(172,318)],144,350,19,20)
    return sobre(F,gira(cabeza(e),24,.93).tf(rot=-3,o=(128,300)))

def lunes():
    F=Fig()
    F.add(INK,blob([(-128,498),(-96,474),(-40,470),(10,440),(60,420),(196,420),(246,440),(300,466),(372,468),(410,488),(396,508),(330,514),(280,508),(220,518),(140,512),(60,520),(-10,510),(-80,516)]))
    F.add(INK,brush([(400,494),(440,492),(462,478)],[24,18,12])); F.add(INK,circ(486,474,7))
    F.add(INK,circ(-150,506,9,6)); 
    dedos(F,-104,492,80,2,12,12)
    F.add(WHITE,brush([(268,478),(310,486),(346,484)],[3,6,3])); F.add(WHITE,brush([(-56,494),(-20,488),(8,480)],[3,6,3]))
    h=cabeza("lunes").tf(sc=1.05,rot=-3,o=(128,300),dy=174); return sobre(F,h,5)

def logro():
    F=Fig(); cola(F,"!",42,470,.86,0,-24)
    F.add(INK,U(blob([(102,296),(154,296),(172,346),(184,398),(176,440),(146,454),(104,450),(76,424),(82,346)]),brush([(108,436),(92,470),(62,492)],[44,34,30]),brush([(154,430),(176,470),(176,520)],[44,36,32]),blob([(160,508),(192,506),(212,524),(206,534),(162,534)]),blob([(74,474),(60,512),(44,516),(40,488),(52,474)])))
    dedos(F,198,524,-6); dedos(F,51,498,70,2,10,9)
    F.add(INK,brush([(92,338),(58,356),(42,390),(66,408)],[18,21,24,30]),gap=5)
    collar(F,[(84,316),(126,336),(172,317)],122,348,20,20)
    F=sobre(F,cabeza("feliz").tf(rot=-8,o=(128,300)))
    F.add(INK,brush([(166,336),(238,322),(280,250),(290,150),(288,96)],[20,24,25,27,36]),gap=6); dedos(F,288,96,4,2,12,12)
    st=star(292,16,64,rd=4,rot=-84,inner=.5); F.add(INK,st.buffer(8)); F.add(GREEN,st)
    lineas(F,292,16,86,124,[-170,-130,-54,-14,24,-92],(5,13)); return F
POSES={"presentacion":frontal,"asomado":asomado,"yo-no-fui":nofui,"susto":susto,"gamer":gamer,"cargando":cargando,"corriendo":zoomies,"lunes":lunes,"logro":logro}
GIROS={"frente":frontal,"tres-cuartos":tres4,"perfil":perfil,"espalda":espalda}

# ---------------- una tinta ----------------
# que color pasa a tinta (I) o a tela (T) en cada pose
UNA={"_":{RED:"I",GREEN:"T",YEL:"T",CYAN:"T",PINK:"T"},"gamer":{RED:"P"},"asomado":{RED:"A"}}
def tinta(F,k="_"):
    """geometria impresa a una tinta (positivo)"""
    fl=F.flat(); m={**UNA["_"]}; g=[fl[INK]]
    red=fl.get(RED)
    if red is not None:
        if k=="gamer":   # collar a tinta; control a tela con su estrella a tinta
            col=[p for p in (red.geoms if hasattr(red,"geoms") else [red]) if p.bounds[1]<352]; g+=col
            st=fl.get(GREEN); g+=[p for p in (st.geoms if hasattr(st,"geoms") else [st]) if p.bounds[1]>380]
        elif k=="asomado":
            g+=[p for p in (red.geoms if hasattr(red,"geoms") else [red]) if p.area<6000 and p.bounds[3]<420 and abs((p.bounds[0]+p.bounds[2])/2-128)<70]
        else: g.append(red)
    if k=='yo-no-fui': g+=[p for p in fl[WHITE].geoms if p.bounds[0]>372]
    return unary_union([x.buffer(.3) for x in g]).buffer(-.3)
def tinta_svg(F,k="_",c="#000000",neg=False,key=10,pad=14):
    p=tinta(F,k); s=F.sil().buffer(key).buffer(8).buffer(-8) if neg else F.sil()
    g=s.difference(p) if neg else p; x0,y0,x1,y1=s.bounds; w,h=x1-x0+2*pad,y1-y0+2*pad
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{f(x0-pad)} {f(y0-pad)} {f(w)} {f(h)}" width="{f(w)}" height="{f(h)}" role="img"><title>Misi</title><path fill="{c}" fill-rule="evenodd" d="{path(g)}"/></svg>'
