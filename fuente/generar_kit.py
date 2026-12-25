#!/usr/bin/env python3
"""Construye ../marca desde un unico vector maestro. Requiere rsvg-convert para PNG y PDF."""
import json,math,os,re,struct,subprocess
from geometria import rpoly,half,A3,f,micro
B=os.path.dirname(os.path.abspath(__file__)); K=os.path.join(B,'..','marca')
J=json.load(open(B+'/rotulo.json'))
NEGRO,BLANCO='#000000','#FFFFFF'
ROJO,VERDE,AMAR,CIAN,ROSA,TINTA='#E61E1E','#43FA1A','#FDE105','#03CBDE','#F73F92','#121317'

# --- geometria maestra -----------------------------------------------------
def spark_pts(v,cx=128,cy=128,r=5,rv=4):
    R=v*(math.cos(math.pi/8)+math.sin(math.pi/8)/math.tan(math.pi/6))   # puntas de 60 grados exactos
    p=[]
    for i in range(16):
        t=math.radians(i*22.5-90); q=v if i%2 else R
        p.append((cx+q*math.cos(t),cy+q*math.sin(t),rv if i%2 else r))
    return p
def cat(s,dy):
    X=lambda x:128+(x-128)*s; Y=lambda y:128+(y-128)*s+dy; y0=round(Y(224),2)
    d=rpoly([(X(16),y0,0),(X(42),Y(14),round(18*s,2)),(128,Y(130),round(14*s,2)),(X(214),Y(14),round(18*s,2)),(X(240),y0,0)])
    for c in (80,176): d+=half(round(X(c),2),y0,round(40*s,2))+half(round(X(c),2),y0,round(16*s,2))
    return d
def rays(cx=128,cy=128,s=1,r=3.32,rv=3.11):
    """destello de 16 rayos: 8 largos y 8 cortos (4 vertices por par)"""
    LARGO,CORTO,VALLE,A=130.75,106.9,82,12.5; p=[]
    for i in range(16):
        t=i*22.5
        for q,u,k in ((CORTO if i%2 else LARGO,t,r),(VALLE,t+(A if i%2==0 else 22.5-A),rv)):
            w=math.radians(u-90); p.append((cx+s*q*math.cos(w),cy+s*q*math.sin(w),k))
    return p
ISO=rpoly(rays())+cat(.425,-1.36)         # principal: 48 px o mas; ocupa ~ 4..252
COMPACTO=rpoly(spark_pts(79.5))+cat(.57,-4)   # corte optico para 32-47 px: 8 puntas, gato grande
GATO=A3(); MICRO=micro(16)
def star(cx,cy,R):
    p=[]
    for i in range(10):
        t=math.radians(i*36-90); q=R if i%2==0 else R*.382
        p.append((cx+q*math.cos(t),cy+q*math.sin(t),0))
    return rpoly(p)
NUM=re.compile(r'-?\d+(?:\.\d+)?')
def move(d,s,dx,dy,prec=2):
    """escala+traslada un path absoluto M/L/C/Z"""
    i=[0]
    def g(m):
        v=float(m.group())*s+(dy if i[0]%2 else dx); i[0]+=1; return f(round(v,prec))
    return NUM.sub(g,d)
def move_any(d,s,dx,dy):
    """igual, admite H V A"""
    out=[]
    for c,a in re.findall(r'([MLHVACZ])([^MLHVACZ]*)',d):
        n=[float(x) for x in NUM.findall(a)]
        if c=='H': n=[x*s+dx for x in n]
        elif c=='V': n=[y*s+dy for y in n]
        elif c=='A':
            m=[]
            for k in range(0,len(n),7): m+=[n[k]*s,n[k+1]*s,n[k+2],n[k+3],n[k+4],n[k+5]*s+dx,n[k+6]*s+dy]
            n=m
        else: n=[x*s+(dy if k%2 else dx) for k,x in enumerate(n)]
        out.append(c+' '.join(f(x) for x in n))
    return ''.join(out)
# rotulo Core: letras trazadas + dos estrellas exactas en su sitio
stars=sorted([c for c in J['core'] if c['box'][3]<440],key=lambda c:c['box'][0])
def starof(c):
    x0,y0,x1,y1=c['box']; R=(x1-x0)/2/math.cos(math.radians(18)); return star((x0+x1)/2,y0+R,R)
LET=''.join(c['d'] for c in J['core'] if c not in stars); EST=''.join(starof(c) for c in stars)
WB=(96,206,1914,1781)                       # caja del rotulo en el original
WW,WH=WB[2]-WB[0],WB[3]-WB[1]
def word(h,x,y,d=None): s=h/WH; return move(d or LET+EST,s,x-WB[0]*s,y-WB[1]*s)
def iso(D,cx,cy,d=ISO): s=D/248; return move_any(d,s,cx-128*s,cy-128*s)
L_='M0 0H22V80H62V100H0Z'
A_='M34 0H62L96 100H72L66 80H30L24 100H0ZM36 61H60L48 21Z'
B_='M0 0H40A27 27 0 0 1 58.6 46.6A29 29 0 0 1 43 100H0ZM21 19V39H40A10 10 0 0 0 40 19ZM21 57V81H43A12 12 0 0 0 43 57Z'
def lab(h,x,y): s=h/100; return move_any(L_,s,x,y)+move_any(A_,s,x+(62+10)*s,y)+move_any(B_,s,x+(62+10+96+16)*s,y)
LABW=62+10+96+16+72

# --- salida ----------------------------------------------------------------
def svg(paths,w,h,title,bg=None,rx=0,style=''):
    o=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f(w)} {f(h)}" width="{f(w)}" height="{f(h)}" role="img"><title>{title}</title>{style}'
    if bg: o+=f'<rect width="{f(w)}" height="{f(h)}"'+(f' rx="{rx}"' if rx else '')+f' fill="{bg}"/>'
    for c,d,*r in paths: o+=f'<path fill="{c}" fill-rule="{r[0] if r else "evenodd"}" d="{d}"/>'
    return o+'</svg>\n'
def write(p,s):
    p=os.path.join(K,p); os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w').write(s); return p
def png(src,dst,w):
    dst=os.path.join(K,dst); os.makedirs(os.path.dirname(dst),exist_ok=True)
    subprocess.run(['rsvg-convert','-w',str(w),'-a','-o',dst,src],check=True); return dst
def pdf(src): subprocess.run(['rsvg-convert','-f','pdf','-o',src[:-4]+'.pdf',src],check=True,env={**os.environ,'SOURCE_DATE_EPOCH':'1766620800'})   # fecha fija: sin cambios falsos en git
def duo(folder,name,d,w,h,title,sizes,do_pdf=True):
    for suf,c in (('positivo',NEGRO),('negativo',BLANCO)):
        p=write(f'{folder}/suyu-misi-{name}-{suf}.svg',svg([(c,d)],w,h,title))
        for z in sizes: png(p,f'{folder}/png/suyu-misi-{name}-{suf}-{z}.png',z)
        if do_pdf: pdf(p)

def horizontal(with_lab=False):
    H=256; s=H/WH; star_w=(stars[0]['box'][2]-stars[0]['box'][0])*s; m=star_w; D=232
    ww=WW*s; x=m+D+14; d=iso(D,m+D/2,m+H*.555)+word(H,x,m); W=x+ww+m
    if with_lab:
        bx=x+ww+30; hb=100; y=m+H*.575-hb/2
        d+=f'M{f(bx)} {f(y)}H{f(bx+6)}V{f(y+hb)}H{f(bx)}Z'+lab(58,bx+34,m+H*.575-29); W=bx+34+LABW*.58+m
    return d,W,H+2*m
def apilado(with_lab=False):
    H=256; s=H/WH; m=(stars[0]['box'][2]-stars[0]['box'][0])*s; ww=WW*s; D=212
    W=ww+2*m; d=iso(D,W/2,m+D/2)+word(H,m,m+D+8); h=m+D+8+H
    if with_lab:
        lh=40; lw=LABW*lh/100; y=h+22; x=(W-lw)/2; cy=y+lh/2
        d+=lab(lh,x,y)+f'M{f(m)} {f(cy-2.5)}H{f(x-16)}V{f(cy+2.5)}H{f(m)}ZM{f(x+lw+16)} {f(cy-2.5)}H{f(W-m)}V{f(cy+2.5)}H{f(x+lw+16)}Z'; h=y+lh
    return d,W,h+m
def extrude(pts,dx,dy):
    """silueta + sombra solida (mismo sentido de giro => nonzero = union)"""
    P=[(x,y) for x,y,*_ in pts]; area=lambda q:sum(q[i][0]*q[(i+1)%len(q)][1]-q[(i+1)%len(q)][0]*q[i][1] for i in range(len(q)))
    out=[P,[(x+dx,y+dy) for x,y in P]]
    for i,a in enumerate(P):
        b=P[(i+1)%len(P)]; out.append([a,b,(b[0]+dx,b[1]+dy),(a[0]+dx,a[1]+dy)])
    return ''.join('M'+'L'.join(f'{f(x)} {f(y)}' for x,y in (q if area(q)>0 else q[::-1]))+'Z' for q in out)
def borde(pts,g,n=5):
    """desplaza el contorno g hacia afuera; puntas redondeadas (arco en n tramos), valles exactos"""
    P=[(x,y) for x,y,*_ in pts]; out=[]
    for i,(x,y) in enumerate(P):
        a,b=P[i-1],P[(i+1)%len(P)]
        h0=math.atan2(y-a[1],x-a[0]); h1=math.atan2(b[1]-y,b[0]-x); d=(h1-h0+math.pi)%(2*math.pi)-math.pi
        if d>0:     # punta (giro horario en pantalla)
            for k in range(n+1): w=h0-math.pi/2+d*k/n; out.append((x+g*math.cos(w),y+g*math.sin(w)))
        else:       # valle
            w=h0-math.pi/2+d/2; m=g/math.cos(d/2); out.append((x+m*math.cos(w),y+m*math.sin(w)))
    return out
def chicha_iso(cx=0,cy=0,s=1):
    """isotipo expresivo: puntas afiladas, 5 tintas planas"""
    e=[(x,y,0) for x,y,_ in rays(122,120,.848)]
    c0=['M'+p for p in cat(.377,-9.6).split('M') if p]
    mv=lambda d:move_any(d,1,-6,0)
    L=[(NEGRO,extrude(borde(e,4),11,13),'nonzero'),(AMAR,rpoly(e)),(TINTA,mv(c0[0])),(BLANCO,mv(c0[1]+c0[3]),'nonzero'),(TINTA,mv(c0[2]+c0[4]),'nonzero')]
    return [(c,move_any(d,s,cx,cy),*r) for c,d,*r in L]
def chicha_word(h,x,y):
    k=''.join(c['d'] for c in J['negro'] if abs(c['area'])>3000)
    b=[min(c['box'][0] for c in J['negro']),min(c['box'][1] for c in J['negro']),max(c['box'][2] for c in J['negro']),max(c['box'][3] for c in J['negro'])]
    s=h/(b[3]-b[1]); t=lambda d:move(d,s,x-b[0]*s,y-b[1]*s)
    g=''.join(starof(c) for c in J['verde'])
    return [(NEGRO,t(k)),(ROJO,t(''.join(c['d'] for c in J['rojo']))),(VERDE,t(g))],(b[2]-b[0])*s
def ico(pngs,out):
    data=[open(p,'rb').read() for p in pngs]; off=6+16*len(data); h=struct.pack('<HHH',0,1,len(data)); 
    for d in data:
        w=struct.unpack('>I',d[16:20])[0]; h+=struct.pack('<BBBBHHII',w%256,w%256,0,0,1,32,len(d),off); off+=len(d)
    open(out,'wb').write(h+b''.join(data))

def main():
    T='Suyu Misi'
    duo('01-isotipo','isotipo',ISO,256,256,T,(64,512,2048)); duo('01-isotipo','compacto',COMPACTO,256,256,T,(32,40),False); duo('01-isotipo','gato',GATO,256,256,T,(24,48,512)); duo('01-isotipo','micro',MICRO,256,256,T,(16,),False)
    H=256; s=H/WH; m=(stars[0]['box'][2]-stars[0]['box'][0])*s
    duo('02-rotulo','rotulo',word(H,m,m),WW*s+2*m,H+2*m,T,(600,2400))
    duo('03-lockups','lockup-horizontal',*horizontal(),T,(800,2400)); duo('03-lockups','lockup-apilado',*apilado(),T,(600,1800))
    duo('04-lab','lab-horizontal',*horizontal(True),T+' Lab',(1000,2400)); duo('04-lab','lab-apilado',*apilado(True),T+' Lab',(600,1800))
    # avatar Lab
    lh=30; lw=LABW*lh/100; p=write('04-lab/suyu-misi-lab-avatar.svg',svg([(BLANCO,iso(142,128,104)+lab(lh,128-lw/2,190))],256,256,T+' Lab',NEGRO)); png(p,'04-lab/png/suyu-misi-lab-avatar-1024.png',1024)
    # expresiva
    w,ww=chicha_word(256,8,8)
    p=write('02-rotulo/suyu-misi-rotulo-chicha.svg',svg(w,ww+16,272,T)); png(p,'02-rotulo/png/suyu-misi-rotulo-chicha-2400.png',2400); pdf(p)
    p=write('01-isotipo/suyu-misi-isotipo-chicha.svg',svg(chicha_iso(),256,256,T)); png(p,'01-isotipo/png/suyu-misi-isotipo-chicha-2048.png',2048); pdf(p)
    w,ww=chicha_word(256,262,8); p=write('03-lockups/suyu-misi-lockup-chicha.svg',svg(chicha_iso(0,16)+w,ww+270,272,T)); png(p,'03-lockups/png/suyu-misi-lockup-chicha-2400.png',2400); pdf(p)
    # iconos
    I='05-iconos/'
    fav=write(I+'favicon.svg',svg([(BLANCO,MICRO)],256,256,T,NEGRO,32))
    tile=lambda D,rx=0,name='',d=ISO:write(I+name,svg([(BLANCO,iso(D,128,128,d))],256,256,T,NEGRO,rx))
    t32=tile(236,32,'icono-32-48.svg',COMPACTO); app=tile(196,0,'icono-app.svg'); msk=tile(158,0,'icono-maskable.svg')
    a=[png(fav,I+'favicon-16.png',16),png(t32,I+'favicon-32.png',32),png(t32,I+'favicon-48.png',48)]; ico(a,os.path.join(K,I,'favicon.ico'))
    for z,nm in ((180,'apple-touch-icon.png'),(192,'icon-192.png'),(512,'icon-512.png'),(1024,'icono-app-1024.png')): png(app,I+nm,z)
    png(msk,I+'maskable-512.png',512); png(write(I+'avatar-redes.svg',svg([(BLANCO,iso(178,128,128))],256,256,T,NEGRO)),I+'avatar-redes-1024.png',1024)
    write(I+'site.webmanifest',json.dumps({"name":T,"short_name":T,"icons":[{"src":"/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"/icon-512.png","sizes":"512x512","type":"image/png"},{"src":"/maskable-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}],"theme_color":NEGRO,"background_color":NEGRO,"display":"standalone"},indent=2)+'\n')
    write(I+'head.html','<link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48">\n<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n<link rel="manifest" href="/site.webmanifest">\n<meta name="theme-color" content="#000000">\n')
if __name__=='__main__': main()
