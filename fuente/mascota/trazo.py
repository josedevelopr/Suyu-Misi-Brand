"""Trazo: primitivas de dibujo (shapely) y salida SVG con curvas limpias."""
import math, numpy as np
from shapely.geometry import Polygon, Point, MultiPolygon, LineString, box
from shapely.ops import unary_union
from shapely import affinity as af

INK="#121317"; WHITE="#FFFFFF"; RED="#E61E1E"; GREEN="#43FA1A"; YEL="#FDE105"; CYAN="#03CBDE"; PINK="#F73F92"

def spl(pts, n=16, closed=False):
    P=[np.array(p,float) for p in pts]; out=[]; m=len(P)
    rng=range(m) if closed else range(m-1)
    for i in rng:
        if closed: p0,p1,p2,p3=P[i-1],P[i],P[(i+1)%m],P[(i+2)%m]
        else: p0=P[i-1] if i else 2*P[0]-P[1]; p1,p2=P[i],P[i+1]; p3=P[i+2] if i+2<m else 2*P[-1]-P[-2]
        # Catmull-Rom centripeta
        def tj(ti,a,b): return ti+max(np.linalg.norm(b-a),1e-6)**.5
        t0=0;t1=tj(t0,p0,p1);t2=tj(t1,p1,p2);t3=tj(t2,p2,p3)
        for t in np.linspace(t1,t2,n,endpoint=False):
            A1=(t1-t)/(t1-t0)*p0+(t-t0)/(t1-t0)*p1; A2=(t2-t)/(t2-t1)*p1+(t-t1)/(t2-t1)*p2; A3=(t3-t)/(t3-t2)*p2+(t-t2)/(t3-t2)*p3
            B1=(t2-t)/(t2-t0)*A1+(t-t0)/(t2-t0)*A2; B2=(t3-t)/(t3-t1)*A2+(t-t1)/(t3-t1)*A3
            out.append((t2-t)/(t2-t1)*B1+(t-t1)/(t2-t1)*B2)
    if not closed: out.append(P[-1])
    return np.array(out)

def blob(pts,n=16): return Polygon(spl(pts,n,True)).buffer(0)
def circ(x,y,r,ry=None):
    c=Point(x,y).buffer(1,quad_segs=48); return af.scale(c,r,ry or r,origin=(x,y))
def brush(pts,w,n=18,smooth=True):
    """Trazo de grosor variable con puntas redondas. w: lista de diametros repartidos a lo largo."""
    c=spl(pts,n) if smooth and len(pts)>2 else np.array([np.array(pts[0])+(np.array(pts[-1])-np.array(pts[0]))*t for t in np.linspace(0,1,24)]) if len(pts)==2 else np.array(pts,float)
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]; d/=d[-1]
    if isinstance(w,(int,float)): w=[w,w]
    W=np.interp(d,np.linspace(0,1,len(w)),w)/2
    cs=[Point(*p).buffer(max(r,.05),quad_segs=24) for p,r in zip(c,W)]
    return unary_union([unary_union([a,b]).convex_hull for a,b in zip(cs,cs[1:])])
def rpoly(pts):
    """Poligono con radio por vertice (igual que geometria.py del repo)."""
    out=[]; n=len(pts)
    for i,(x,y,r) in enumerate(pts):
        if not r: out.append((x,y)); continue
        p=np.array([x,y],float); a=np.array(pts[i-1][:2],float)-p; b=np.array(pts[(i+1)%n][:2],float)-p
        la,lb=np.linalg.norm(a),np.linalg.norm(b); ua,ub=a/la,b/lb
        ang=math.acos(np.clip(ua@ub,-1,1)); d=min(r/math.tan(ang/2),la*.5,lb*.5); r2=d*math.tan(ang/2)
        s=p+ua*d; e=p+ub*d; bis=(ua+ub)/np.linalg.norm(ua+ub); c=p+bis*(r2/math.sin(ang/2))
        a0=math.atan2(*(s-c)[::-1]); a1=math.atan2(*(e-c)[::-1]); da=(a1-a0+math.pi)%(2*math.pi)-math.pi
        out+= [tuple(c+r2*np.array([math.cos(a0+da*t),math.sin(a0+da*t)])) for t in np.linspace(0,1,20)]
    return Polygon(out).buffer(0)
def star(x,y,r,k=5,inner=.45,rot=-90,rd=0):
    p=[(x+(r if i%2==0 else r*inner)*math.cos(math.radians(rot+i*180/k)), y+(r if i%2==0 else r*inner)*math.sin(math.radians(rot+i*180/k)),rd if i%2==0 else 0) for i in range(2*k)]
    return rpoly(p)
def burst(x,y,R,long=1.0,short=.74,valley=.56,rd=0,rot=-90,sx=1,sy=1):
    """Destello de 16 puntas de la marca: 8 largas y 8 cortas."""
    p=[]
    for i in range(32):
        a=math.radians(rot+i*360/32); r=R*(valley if i%2 else (long if i%4==0 else short))
        p.append((x+sx*r*math.cos(a),y+sy*r*math.sin(a),rd if i%2==0 else 0))
    return rpoly(p)
def U(*g): return unary_union([x for x in g if x is not None])

# ---------- ajuste de curvas (Schneider) ----------
def _fit(P,t1,t2,err):
    if len(P)==2:
        d=np.linalg.norm(P[1]-P[0])/3; return [(P[0],P[0]+t1*d,P[1]+t2*d,P[1])]
    u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; u/=u[-1]
    for it in range(6):
        b=gen(P,u,t1,t2); q=bez(b,u); e=((q-P)**2).sum(1); k=int(e.argmax())
        if e[k]<err**2: return [b]
        if e[k]>(err*6)**2: break
        d1=dbez(b,u); d2=ddbez(b,u); num=((q-P)*d1).sum(1); den=(d1**2).sum(1)+((q-P)*d2).sum(1)
        u=np.clip(np.where(np.abs(den)>1e-9,u-num/np.where(den==0,1,den),u),0,1); u=np.maximum.accumulate(u)
    k=min(max(k,1),len(P)-2); tc=P[max(k-2,0)]-P[min(k+2,len(P)-1)]; tc=tc/(np.linalg.norm(tc) or 1)
    return _fit(P[:k+1],t1,tc,err)+_fit(P[k:],-tc,t2,err)
def gen(P,u,t1,t2):
    b0=(1-u)**3;b1=3*u*(1-u)**2;b2=3*u*u*(1-u);b3=u**3
    A1=np.outer(b1,t1);A2=np.outer(b2,t2); c00=(A1*A1).sum();c01=(A1*A2).sum();c11=(A2*A2).sum()
    r=P-np.outer(b0+b1,P[0])-np.outer(b2+b3,P[-1]); x0=(A1*r).sum();x1=(A2*r).sum(); det=c00*c11-c01*c01
    L=np.linalg.norm(P[-1]-P[0])
    if abs(det)>1e-12: a=(x0*c11-x1*c01)/det; b=(c00*x1-c01*x0)/det
    else: a=b=0
    if a<1e-3*L or b<1e-3*L or a>6*L or b>6*L: a=b=L/3
    return (P[0],P[0]+t1*a,P[-1]+t2*b,P[-1])
def bez(b,u): u=u[:,None]; return (1-u)**3*b[0]+3*u*(1-u)**2*b[1]+3*u*u*(1-u)*b[2]+u**3*b[3]
def dbez(b,u): u=u[:,None]; return 3*(1-u)**2*(b[1]-b[0])+6*u*(1-u)*(b[2]-b[1])+3*u*u*(b[3]-b[2])
def ddbez(b,u): u=u[:,None]; return 6*(1-u)*(b[2]-2*b[1]+b[0])+6*u*(b[3]-2*b[2]+b[1])
def f(v): return f"{v:.1f}".rstrip("0").rstrip(".") if abs(v)>=.05 else "0"
def ring(co,err=.22):
    P=np.array(co)[:-1]; keep=[0]
    for i in range(1,len(P)):
        if np.linalg.norm(P[i]-P[keep[-1]])>.12: keep.append(i)
    P=P[keep]; n=len(P)
    if n<3: return ""
    a=P-np.roll(P,1,0); b=np.roll(P,-1,0)-P; ang=np.abs((np.arctan2(b[:,1],b[:,0])-np.arctan2(a[:,1],a[:,0])+np.pi)%(2*np.pi)-np.pi)
    la=np.linalg.norm(a,axis=1); lb=np.linalg.norm(b,axis=1)
    cor=[i for i in range(n) if ang[i]>math.radians(24) or (max(la[i],lb[i])>9 and max(la[i],lb[i])>3*min(la[i],lb[i]))]
    if not cor: cor=[0]
    P=np.roll(P,-cor[0],0); cor=[c-cor[0] for c in cor]+[n]; P=np.vstack([P,P[:1]])
    d=f"M{f(P[0][0])} {f(P[0][1])}"
    for s,e in zip(cor,cor[1:]):
        Q=P[s:e+1]
        if len(Q)==2: d+=f"L{f(Q[1][0])} {f(Q[1][1])}"; continue
        t1=Q[1]-Q[0];t2=Q[-2]-Q[-1]; t1=t1/np.linalg.norm(t1);t2=t2/np.linalg.norm(t2)
        for b in _fit(Q,t1,t2,err): d+="C"+" ".join(f(v) for p in b[1:] for v in p)
    return d+"Z"
def path(g,err=.22):
    if g is None or g.is_empty: return ""
    gs=[g] if g.geom_type=="Polygon" else [x for x in g.geoms if x.geom_type=="Polygon"]
    d=""
    for p in gs:
        if p.area<5: continue
        d+=ring(p.exterior.coords,err)+"".join(ring(i.coords,err) for i in p.interiors if Polygon(i).area>5)
    return d

class Fig:
    """Figura por capas: lista (color, geometria). trap: solape del color bajo la linea, evita filos en imprenta."""
    trap=0
    def __init__(s): s.L=[]
    def add(s,c,g,gap=0,gapc=WHITE):
        if gap: s.L.append((gapc,g.buffer(gap).intersection(s.sil()) if s.L else g))
        s.L.append((c,g)); return s
    def put(s,o): s.L+=o.L; return s
    def tf(s,sc=1,rot=0,dx=0,dy=0,flip=False,o=(0,0)):
        def T(g):
            if flip: g=af.scale(g,-1,1,origin=o)
            g=af.scale(g,sc,sc,origin=o); g=af.rotate(g,rot,origin=o); return af.translate(g,dx,dy)
        r=Fig(); r.L=[(c,T(g)) for c,g in s.L]; return r
    def sil(s): return unary_union([g for _,g in s.L])
    def flat(s):
        """Capas sin solape: {color: geometria}."""
        out=[]; 
        for c,g in s.L:
            out=[(k,h.difference(g)) for k,h in out]; out.append((c,g))
        d={}
        for c,g in out: d.setdefault(c,[]).append(g)
        return {c:unary_union(v) for c,v in d.items()}
    def paths(s,remap=None,key=0,keyc=WHITE):
        o=""
        if key: o+=f'<path fill="{keyc}" d="{path(s.sil().buffer(key).buffer(6).buffer(-6))}"/>'
        F=s.flat(); order=[]
        for c,_ in s.L:
            if c not in order: order.append(c)
        under=s.sil().buffer(-.4)   # base blanca: evita filos entre tintas
        if WHITE in F: o+=f'<path fill="{WHITE}" d="{path(under)}"/>'
        for c in order:
            if c==WHITE: continue
            cc=(remap or {}).get(c,c)
            o+=f'<path fill="{cc}" fill-rule="evenodd" d="{path(F[c].buffer(s.trap) if s.trap and c!=INK else F[c])}"/>'
        return o
    def svg(s,pad=16,key=0,keyc=WHITE,bg=None,remap=None,title="Misi",h=None):
        x0,y0,x1,y1=s.sil().bounds; p=pad+key; w,hh=x1-x0+2*p,y1-y0+2*p
        r=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{f(x0-p)} {f(y0-p)} {f(w)} {f(hh)}" width="{f(w)}" height="{f(hh)}" role="img"><title>{title}</title>'
        if bg: r+=f'<rect x="{f(x0-p)}" y="{f(y0-p)}" width="{f(w)}" height="{f(hh)}" fill="{bg}"/>'
        return r+s.paths(remap,key,keyc)+"</svg>"
