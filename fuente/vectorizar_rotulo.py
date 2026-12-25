#!/usr/bin/env python3
"""Vectoriza el rotulo desde originales/ -> rotulo.json. Requiere: potracer pillow numpy."""
import json,math,os
import numpy as np, potrace
from PIL import Image, ImageFilter
B=os.path.dirname(os.path.abspath(__file__)); A=B+'/originales/'; K=2
def area(c):
    p=[c.start_point]+[s.end_point for s in c.segments]
    return sum(p[i].x*p[(i+1)%len(p)].y-p[(i+1)%len(p)].x*p[i].y for i in range(len(p)))/2/K/K
def trace(mask,minarea=60,label=''):
    im=Image.fromarray((mask*255).astype('uint8')).resize((2048*K,2048*K),Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.6))
    cs=potrace.Bitmap(np.array(im)<=127).trace(turdsize=100,alphamax=1.0,opticurve=True,opttolerance=0.5)
    n=lambda p:f"{p.x/K:.1f} {p.y/K:.1f}"; out=[]
    ar=[round(area(c)) for c in cs]; print(label,'areas',sorted(ar,key=abs))
    for c,a in zip(cs,ar):
        if abs(a)<minarea: continue
        d="M"+n(c.start_point)
        for s in c.segments: d+=("L"+n(s.c)+"L"+n(s.end_point)) if s.is_corner else "C"+n(s.c1)+" "+n(s.c2)+" "+n(s.end_point)
        pts=[c.start_point]+[s.end_point for s in c.segments]
        out.append(dict(d=d+"Z",area=a,box=[min(p.x for p in pts)/K,min(p.y for p in pts)/K,max(p.x for p in pts)/K,max(p.y for p in pts)/K],n=len(c.segments)))
    return out
core=np.array(Image.open(A+'rotulo-core.png').convert('RGBA'))[...,3]/255.
ch=np.array(Image.open(A+'rotulo-chicha.png').convert('RGBA')).astype(float); al=ch[...,3]/255; r,g,b=ch[...,0],ch[...,1],ch[...,2]
red=np.clip((r-g)/205,0,1)*al; gr=np.clip((g-r)/170,0,1)*al
med=lambda m:'#%02X%02X%02X'%tuple(int(v) for v in np.median(ch[m][:,:3],axis=0))
print('rojo',med((red>.95)),'verde',med((gr>.95)))
J=dict(core=trace(core,label='core'),rojo=trace(red,label='rojo'),verde=trace(gr,label='verde'),negro=trace(al,label='negro'))
json.dump(J,open(B+'/rotulo.json','w'))
print({k:(len(v),sum(c['n'] for c in v)) for k,v in J.items()}); print([ [round(x) for x in c['box']] for c in J['core']])
# colores del isotipo expresivo
e=np.array(Image.open(B+'/../marca/06-expresiva/suyu-misi-ilustracion-electrica.png').convert('RGBA')).astype(int); e=e[e[...,3]>250][:,:3]
for n,t in dict(amarillo=(255,222,6),cian=(6,198,222),rosa=(246,66,150),rojo=(230,40,40),tinta=(18,18,20)).items():
    m=np.abs(e-np.array(t)).max(axis=1)<28; print(n,'#%02X%02X%02X'%tuple(int(v) for v in np.median(e[m],axis=0)),int(m.sum()))
