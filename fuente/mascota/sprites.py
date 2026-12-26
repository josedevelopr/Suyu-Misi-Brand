"""Exporta hojas de sprites, cuadros y JSON de cada movimiento."""
from movs import *
from rig import _boil
import subprocess,json,os,sys
from PIL import Image
X0,Y0,LADO_U=-202,-150,660          # ventana fija: el pivote queda en el mismo punto en todos los cuadros
def cuadro(E,n,i):
    fn,q,fps,lp,_=MOV[n]; _boil[0]=(i//2)%3 if E.b else 0; F=fn(E,i/q if lp else i/(q-1)); _boil[0]=0; return F
def svg_c(F,s=512): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{X0} {Y0} {LADO_U} {LADO_U}" width="{s}" height="{s}">{F.paths()}</svg>'
def todo(out,s=512,cols=6):
    os.makedirs("fr",exist_ok=True); meta={}
    for E,en in ((MISI,"misi"),(NALAY,"nalay")):
        for n,(fn,q,fps,lp,ks) in MOV.items():
            ims=[]
            for i in range(q):
                p=f"fr/{en}-{n}-{i:02d}"; open(p+".svg","w").write(svg_c(cuadro(E,n,i),s)); subprocess.run(["rsvg-convert",p+".svg","-o",p+".png"]); ims.append(Image.open(p+".png").convert("RGBA"))
            c=min(cols,q); r=-(-q//c); W=Image.new("RGBA",(c*s,r*s))
            for i,im in enumerate(ims): W.paste(im,(s*(i%c),s*(i//c)))
            car='mascota' if en=='misi' else en; f_=f"suyu-misi-{car}-{n}-{s}.png"; d=f"{out}/{car}"; os.makedirs(d,exist_ok=True); W.save(f"{d}/{f_}")
            pv=((CX-X0)/LADO_U,((PISO if n!="asomarse" else H+5+150)-Y0)/LADO_U)
            meta[f"{car}/{n}"]=dict(image=f"{car}/{f_}",frameWidth=s,frameHeight=s,columns=c,rows=r,frames=q,fps=fps,loop=lp,pivot=dict(x=round(pv[0],4),y=round(pv[1],4)),keys=[dict(frame=min(q-1,round(t*(q if lp else q-1))),name=k) for t,k in ks])
    json.dump(meta,open(f"{out}/sprites.json","w"),ensure_ascii=False,indent=1); return meta
if __name__=="__main__": todo(sys.argv[1])
