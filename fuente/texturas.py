#!/usr/bin/env python3
"""Aplica las texturas originales de rodillo y tiza al isotipo final -> marca/06-expresiva.
Requiere numpy, pillow y rsvg-convert. Ejecutar despues de generar_kit.py."""
import io,os,subprocess
import numpy as np
from PIL import Image,ImageFilter
B=os.path.dirname(os.path.abspath(__file__)); M=B+'/../marca/'; N=2048
png=subprocess.run(['rsvg-convert','-w',str(N),M+'01-isotipo/suyu-misi-isotipo-positivo.svg'],check=True,capture_output=True).stdout
forma=np.array(Image.open(io.BytesIO(png)).convert('RGBA'))[...,3]/255.
def textura(p):
    """gris de la textura; las zonas sin muestra se rellenan con giros y reflejos de la misma"""
    im=Image.open(p).convert('L').resize((N,N)); g=np.array(im)/255.
    m=Image.fromarray(((g>.5)*255).astype('uint8'))
    for F,k in ((ImageFilter.MaxFilter,31),(ImageFilter.MinFilter,31),(ImageFilter.MinFilter,41)): m=m.filter(F(k))
    ok=np.array(m)>127; out=np.where(ok,g,1.); hecho=ok.copy()
    for esp in (False,True):
        for k in range(4):
            t=lambda a:np.rot90(a[:,::-1] if esp else a,k)
            for dx,dy in ((0,0),(420,0),(-420,0),(0,420),(0,-420),(300,300),(-300,-300)):
                go=np.roll(t(ok),(dy,dx),(0,1))&~hecho
                out[go]=np.roll(t(g),(dy,dx),(0,1))[go]; hecho|=go
    return out
for n in ('rodillo','tiza'):
    a=(np.clip(textura(f'{B}/originales/textura-{n}.jpeg')*1.02,0,1)*forma*255).astype('uint8')
    for suf,c in (('negativo',255),('positivo',0)):
        o=np.zeros((N,N,4),'uint8'); o[...,:3]=c; o[...,3]=a
        Image.fromarray(o).save(f'{M}06-expresiva/suyu-misi-isotipo-{n}-{suf}.png',optimize=True)
