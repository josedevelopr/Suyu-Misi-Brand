#!/usr/bin/env python3
"""Primitivas de geometria del isotipo (viewBox 256)."""
import math
f = lambda v: f"{v:.2f}".rstrip("0").rstrip(".")
def rpoly(pts):
    out=[]
    n=len(pts)
    for i,(x,y,r) in enumerate(pts):
        if not r: out.append(("L" if i else "M")+f"{f(x)} {f(y)}"); continue
        px,py,_=pts[i-1]; nx,ny,_=pts[(i+1)%n]
        a=(px-x,py-y); b=(nx-x,ny-y); la=math.hypot(*a); lb=math.hypot(*b)
        ang=math.acos((a[0]*b[0]+a[1]*b[1])/(la*lb)); d=r/math.tan(ang/2)
        s=(x+a[0]/la*d,y+a[1]/la*d); e=(x+b[0]/lb*d,y+b[1]/lb*d)
        sw=1 if a[0]*b[1]-a[1]*b[0]<0 else 0
        out.append(("L" if i else "M")+f"{f(s[0])} {f(s[1])}A{r} {r} 0 0 {sw} {f(e[0])} {f(e[1])}")
    return "".join(out)+"Z"
half=lambda cx,y,r:f"M{f(cx-r)} {y}A{r} {r} 0 0 1 {f(cx+r)} {y}Z"
def A3(): 
    return rpoly([(16,224,0),(42,14,18),(128,130,14),(214,14,18),(240,224,0)])+"".join(half(c,224,40)+half(c,224,16) for c in (80,176))
def micro(p):
    d=rpoly([(16,224,0),(16,16,14),(128,128,8),(240,16,14),(240,224,0)])
    for x in (32,144):
        d+=f"M{x} 224V200A40 40 0 0 1 {x+80} 200V224Z"
        if p: d+=f"M{x+40-p/2} 224V192H{x+40+p/2}V224Z"
    return d
