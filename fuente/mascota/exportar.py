from misi import *
import os,sys
out=sys.argv[1]; P="suyu-misi-mascota-"
def w(d,n,s): os.makedirs(f"{out}/{d}",exist_ok=True); open(f"{out}/{d}/{P}{n}.svg","w").write(s)
for k,fn in POSES.items():
    F=fn(); w("poses",f"{k}-color",F.svg()); w("poses",f"{k}-contorno",F.svg(key=11)); w("poses",f"{k}-1tinta-positivo",tinta_svg(F,k)); w("poses",f"{k}-1tinta-negativo",tinta_svg(F,k,"#FFFFFF",True))
for k in EXP:
    F=cabeza(k); w("caras",f"cara-{k}-color",F.svg()); w("caras",f"cara-{k}-contorno",F.svg(key=11)); w("caras",f"cara-{k}-1tinta-positivo",tinta_svg(F)); w("caras",f"cara-{k}-1tinta-negativo",tinta_svg(F,"_","#FFFFFF",True))
for k,fn in GIROS.items(): w("giros",f"giro-{k}-color",fn().svg())
for k,n in (("?","pregunta"),("!","exclamacion"),("~","tranqui"),("...","suspenso"),("z","sueno")):
    F=Fig(); cola(F,k,0,0); w("colas",f"cola-{n}",F.svg())
