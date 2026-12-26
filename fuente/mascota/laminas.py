"""Dibujos de las laminas de la hoja de personaje."""
from partes import *
from rig import _boil
AZ="#03CBDE"; GH="#BDEFF6"; GR="#C9CDD6"
def P(g,c): return f'<path fill="{c}" fill-rule="evenodd" d="{path(g)}"/>'
def sv(b,x,y,w,h): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" width="{w}" height="{h}">{b}</svg>'
def ln(x0,y0,x1,y1,c=AZ,w=3,d=""): return f'<path d="M{x0:.1f} {y0:.1f}L{x1:.1f} {y1:.1f}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round"{f" stroke-dasharray={chr(34)}{d}{chr(34)}" if d else ""}/>'
def pto(x,y,r=8,c=GREEN): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="{INK}" stroke-width="3.5"/>'
TOP=craneo().bounds[1]; BAJO=craneo().bounds[3]
G_=lambda F,x,y=0: f'<g transform="translate({x},{y})">{F.paths()}</g>'
NIV=[(TOP,"Orejas"),(224,"Horizonte de ojos"),(BAJO,"Mentón"),(340,"Hombros"),(434,"Cadera"),(495,"Piso")]
def hoja_t(E):
    fs=Fig(); cab_b(fs); tp=fs.sil().bounds[1]+4 if E.b else TOP; b="".join(ln(-300,tp if n_=="Orejas" else y,2140,tp if n_=="Orejas" else y,AZ,2.5) for y,n_ in NIV)
    for i,(k,F) in enumerate(vistas_T(E)): b+=G_(F,70+420*i)
    return sv(b,-310,-20,2460,530)          # guias a todo el ancho
def limpia_t(E):
    b="".join(G_(F,70+420*i) for i,(k,F) in enumerate(vistas_T(E))); return sv(b,-60,-20,2200,530)
# construccion en 6 pasos
def pasos():
    T=frente(MISI,al=(24,6),ar=(24,6)); sk=craneo(); b=""
    M=rpoly([(41,8,18),(127,126,17),(214,13,18),(240,H,0),(16,H,0)])
    def g(x,c): return P(x,c)
    tor=blob([(104,296),(152,296),(168,340),(179,388),(182,430),(160,456),(128,452),(96,456),(74,430),(77,388),(88,340)])
    F0=frente(MISI); 
    def base(i): return f'<g transform="translate({i*360+50},0)">'
    ej=ln(128,-6,128,498,AZ,2.5,"9 8"); hz=ln(-30,H,286,H,AZ,3)
    ojosg=U(dome(EL),dome(ER))
    b+=base(0)+hz+g(M,INK)+hz+"</g>"
    b+=base(1)+hz+g(sk,INK)+g(M,GR)+ln(-30,H,286,H,AZ,3)+"</g>"
    b+=base(2)+g(sk,GR)+g(ojosg,WHITE)+g(U(*[circ(x,H,16).intersection(box(0,0,300,H)) for x in(EL,ER)]),INK)+"".join(f'<circle cx="{x}" cy="{H}" r="{R}" fill="none" stroke="{AZ}" stroke-width="3" stroke-dasharray="9 8"/>' for x in(EL,ER))+hz+"</g>"
    c4=Fig(); c4.L=cabeza("neutro").L
    b+=base(3)+ej+g(tor.difference(sk),INK)+g(sk.difference(U(*[q for k_,q in c4.L if k_==WHITE])),GR)+ln(68,300,68,456,AZ,2.5,"6 7")+ln(188,300,188,456,AZ,2.5,"6 7")+ej+"</g>"
    cu=frente(MISI,vista="frente"); cu.L=[(k_,q) for k_,q in cu.L if k_ not in(RED,GREEN)]; sinc=Fig(); sinc.L=[(k_,q) for k_,q in cu.L]; torso_p=tor
    sil=U(*[q for k_,q in cu.L if k_==INK]).difference(sk.buffer(3)); lim=U(*[q for k_,q in cu.L[2:] if k_==INK]) 
    b+=base(4)+f'<g>{cu.paths()}</g>'+g(sk.buffer(1),GR)+g(tor.difference(sk.buffer(6)),GR)+"</g>"
    b+=base(5)+frente(MISI).paths()+"</g>"
    return sv(b,0,-16,2160,530)
def prop():
    F=frente(MISI,al=(24,6),ar=(24,6)); b=F.paths()
    b+=ln(-70,TOP,-70,BAJO-4,INK,5)+ln(-84,TOP,-56,TOP,INK,5)+ln(-84,BAJO-4,-56,BAJO-4,INK,5)+ln(-70,BAJO+4,-70,495,RED,5)+ln(-84,BAJO+4,-56,BAJO+4,RED,5)+ln(-84,495,-56,495,RED,5)
    b+=ln(8,528,248,528,INK,5)+ln(8,514,8,542,INK,5)+ln(248,514,248,542,INK,5)
    return sv(b,-150,-14,470,580)
def grilla(items,cols,cw,ch,pin,bg=None):
    b=""; 
    for i,it in enumerate(items): b+=f'<g transform="translate({(i%cols)*cw},{(i//cols)*ch})">{pin(it)}</g>'
    return sv(b,0,0,cols*cw,ch*-(-len(items)//cols))
def ojos_sv(a,b_): return grilla([k for k,_ in OJOS[a:b_]],7,300,350,lambda k:f'<g transform="translate(22,14)">{solo_ojos(k,True).paths()}</g>')
def bocas_sv(): return grilla([k for k,_ in BOCAS],10,300,400,lambda k:f'<g transform="translate(22,14)">{solo_boca(k,True).paths()}</g>')
def emo_sv(e): return sv(f'<g transform="translate(0,22)">{cabeza(e).paths()}</g><g transform="translate(300,0)">{cabeza_b(MAP_B.get(e,e)).paths()}</g>',-12,-10,586,400)
# movimientos con papel cebolla y linea de accion
VIS={"respirar":(-10,520),"caminar":(-10,520),"correr":(-10,520),"saltar":(-165,520),"zarpazo":(-10,520),"susto":(-160,520),"asomarse":(110,420)}
def fila(n,cw=340,ancho=2720):
    fn,q,fps,lp,ks=MOV[n]; m=len(ks); cw=ancho/m; y0,y1=VIS[n]; b=""; prev=None; tray=[]
    if n!="asomarse": b+=ln(10,496,ancho-10,496,AZ,3.5)
    figs=[]
    for i,(t,k) in enumerate(ks):
        _boil[0]=i%3; F=fn(NALAY,t); _boil[0]=0; dx=i*cw+cw/2-128; figs.append((F,dx))
        if n!="asomarse": tray.append((F.huesos["cadera"][0]+dx,F.huesos["cadera"][1]))
    for i,(F,dx) in enumerate(figs):
        p=figs[i-1][0] if i or MOV[n][3] else None
        if p is not None and n!="asomarse": b+=f'<g transform="translate({dx-26:.1f},0)">{P(p.sil().buffer(1),GH)}</g>'
    if tray: 
        for a,c in zip(tray,tray[1:]): pass
    for F,dx in figs:
        b+=f'<g transform="translate({dx:.1f},0)">{F.paths()}'
        h=F.huesos
        if h and n not in("respirar","susto"): 
            pie=((h["cadera"][0]+h["cuello"][0])/2*0+h["cadera"][0]+(h["cadera"][0]-h["cuello"][0])*.35,min(491,h["cadera"][1]+52)); g=brush([h["cabeza"],h["cuello"],h["cadera"],pie],[5,7,6,4]); b+=P(g,RED)
        b+="</g>"
    return sv(b,0,y0,ancho,y1-y0)
# rig
def rig_esq():
    F=frente(MISI,al=(90,90),ar=(90,90),ta=4,tc=(14,26,18,-34,-44)); b=P(F.sil(),GR); hs=[(128-33,340),(128+33,340)]
    J=dict(cuello=(128,306),cadera=(128,434)); b+=ln(128,60,128,434,RED,6)
    b+=ln(95,340,161,340,RED,6)
    for s in(-1,1):
        S_=(128+s*33,340); e=(S_[0]+s*46,340); m=(e[0]+s*44,340); b+=ln(*S_,*e,RED,6)+ln(*e,*m,RED,6); c=(128+s*26,434); k=(128+s*32,456); t=(128+s*36,476); b+=ln(128,434,*c,RED,6)+ln(*c,*k,RED,6)+ln(*k,*t,RED,6)
        for p_ in (S_,e,m,c,k,t): b+=pto(*p_)
    cp=cola_pts((180,436),4,(14,26,18,-34,-44)); 
    for a,c in zip(cp,cp[1:]): b+=ln(*a,*c,RED,6)
    for c in cp: b+=pto(*c,6)
    b+=pto(128,60)+pto(128,306)+pto(128,434,10,YEL); return sv(b,-40,-14,370,530)
def rig_piezas(v):
    D=piezas(MISI,v); 
    pos={"frente":{"cabeza":(0,0),"collar":(300,-290),"torso":(300,-150),"brazo-izq-dibujo":(420,-330),"brazo-der-dibujo":(420,-330),"pierna-izq-dibujo":(280,0),"pierna-der-dibujo":(300,0),"cola":(-130,0)},
         "perfil":{"cabeza":(0,0),"collar":(300,-290),"torso":(300,-150),"brazo-cerca":(400,-330),"brazo-lejos":(470,-330),"pierna-cerca":(280,0),"pierna-lejos":(340,0),"cola":(70,0)}}[v]
    b=""
    for n,d in sorted(D.items(),key=lambda q:q[1]["z"]): dx,dy=pos[n]; b+=f'<g transform="translate({dx},{dy})">{d["F"].paths()}{pto(*d["pivot"],8)}</g>'
    return sv(b,-10,-14,760,526)
# reglas
def mal(k):
    F=Fig(); g=craneo()
    if k=="bien": return sv(cabeza("neutro").paths(),-12,-8,280,340)
    if k=="lado": F.L=cabeza("neutro").tf(flip=True,o=(128,0)).L
    if k=="ojos":
        F.add(INK,g); [F.add(WHITE,circ(x,H,46)) for x in(EL,ER)]; [F.add(INK,circ(x,H,16)) for x in(EL,ER)]; cachetes(F,14); boca(F,"recta"); F.L[-1]=(WHITE,af.translate(F.L[-1][1],0,16))
    if k=="alta": h=cabeza("neutro"); F.L=[(c,af.scale(q,.62,1,origin=(128,0))) for c,q in h.L]
    if k=="simple":
        s=rpoly([(41,8,18),(127,126,17),(214,13,18),(240,300,60),(16,300,60)]); F.add(INK,s); ojo(F,EL); ojo(F,ER)
        F.add("#7B4BE0",U()) if 0 else None
    return sv(F.paths(),-12,-8,280,340)
def ref_generar(E):
    """hoja limpia, sin texto: sirve de imagen de referencia"""
    b="".join(G_(F,70+420*i) for i,(k,F) in enumerate(vistas_T(E)))
    for i,k in enumerate(["neutro","sospecha","plan","feliz","furia","susto","lunes"]): h=cabeza(k) if not E.b else cabeza_b(MAP_B[k]); b+=f'<g transform="translate({40+300*i},560) scale(.92)">{h.paths()}</g>'
    return sv('<rect x="-60" y="-40" width="2200" height="980" fill="#fff"/>'+b,-60,-40,2200,980)
if __name__=="__main__":
    os.makedirs("up",exist_ok=True)
    W=lambda n,s: open(f"up/h-{n}.svg","w").write(s)
    W("t-misi",hoja_t(MISI)); W("t-nalay",hoja_t(NALAY)); W("pasos",pasos()); W("prop",prop()); W("ojos1",ojos_sv(0,7)); W("ojos2",ojos_sv(7,13)); W("bocas",bocas_sv())
    for k,*_ in EMO: W("e-"+k,emo_sv(k))
    for n in MOV: W("m-"+n,fila(n))
    W("rig",rig_esq()); W("rig-f",rig_piezas("frente")); W("rig-p",rig_piezas("perfil"))
    for k in("bien","lado","ojos","alta","simple"): W("r-"+k,mal(k))
    for E,n in((MISI,"mascota"),(NALAY,"nalay")): W("ref-"+n,ref_generar(E))
