#!/usr/bin/env python3
"""Lamina de marca -> docs/presentacion.html (enlaza a ../marca)"""
import os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','docs')
u=lambda p:'../marca/'+p
i=lambda p,st='':f'<img src="{u(p)}" style="{st}">'
N='-negativo.svg';P='-positivo.svg'
iso='01-isotipo/suyu-misi-isotipo'; gato='01-isotipo/suyu-misi-gato'; mic='01-isotipo/suyu-misi-micro'; hz='03-lockups/suyu-misi-lockup-horizontal'; ap='03-lockups/suyu-misi-lockup-apilado'
sw=lambda c,n,t='#fff':f'<div style="background:{c};color:{t};padding:14px;border-radius:8px;flex:1;height:78px;display:flex;flex-direction:column;justify-content:flex-end;font-size:13px"><b>{n}</b>{c}</div>'
h=f'''<!DOCTYPE html><html lang="es"><meta charset="utf-8"><title>Suyu Misi: identidad</title><style>
body{{margin:0;padding:40px;width:1420px;background:#efeee9;font:15px -apple-system,Helvetica,sans-serif;color:#121317}}*{{box-sizing:border-box}}img{{display:block}}
h2{{font-size:19px;margin:34px 0 12px}}.g{{display:grid;gap:18px}}.b{{border-radius:12px;overflow:hidden;display:grid;place-items:center;background:#fff;padding:22px;position:relative}}.k{{background:#000;color:#fff}}.r{{display:flex;gap:18px;align-items:center}}small{{color:#666;font-size:13px;margin-top:8px;display:block;text-align:center}}.k small{{color:#aaa}}</style>
<div class="g" style="grid-template-columns:2fr 1fr"><div class="b k" style="height:430px">{i(hz+N,'width:760px')}</div><div class="b" style="height:430px">{i(ap+P,'height:390px')}</div></div>
<h2>Un símbolo, cuatro cortes</h2><div class="g" style="grid-template-columns:repeat(4,1fr)">
<div class="b"><div>{i(iso+P,'height:170px;margin:auto')}<small>Isotipo: desde 48 px</small></div></div><div class="b"><div>{i('01-isotipo/suyu-misi-compacto'+P,'height:170px;margin:auto')}<small>Compacto: de 32 a 47 px</small></div></div><div class="b"><div>{i(gato+P,'height:170px;margin:auto')}<small>Gato: de 20 a 31 px</small></div></div><div class="b"><div>{i(mic+P,'height:170px;margin:auto')}<small>Micro: 16 px</small></div></div></div>
<h2>Suyu Misi Lab</h2><div class="g" style="grid-template-columns:2fr 1fr 1fr"><div class="b" style="height:270px">{i('04-lab/suyu-misi-lab-horizontal'+P,'width:560px')}</div><div class="b k" style="height:270px">{i('04-lab/suyu-misi-lab-apilado'+N,'height:240px')}</div><div class="b" style="height:270px">{i('04-lab/suyu-misi-lab-avatar.svg','height:180px;border-radius:50%')}</div></div>
<h2>Versión expresiva</h2><div class="g" style="grid-template-columns:1fr 1fr"><div class="b" style="background:#FDE105;height:330px">{i('02-rotulo/suyu-misi-rotulo-chicha.svg','height:285px')}</div><div class="b" style="background:#03CBDE;height:330px">{i('03-lockups/suyu-misi-lockup-chicha.svg','width:600px')}</div></div>
<div class="g" style="grid-template-columns:repeat(3,1fr);margin-top:18px"><div class="b k" style="height:300px">{i('06-expresiva/suyu-misi-isotipo-rodillo-negativo.png','height:250px')}</div><div class="b k" style="height:300px">{i('06-expresiva/suyu-misi-isotipo-tiza-negativo.png','height:250px')}</div><div class="b" style="height:300px">{i('06-expresiva/suyu-misi-ilustracion-electrica.png','height:260px')}</div></div>
<div class="r" style="margin-top:18px">{sw('#000000','Negro')}{sw('#FFFFFF','Blanco','#000')}{sw('#E61E1E','Rojo chicha')}{sw('#43FA1A','Verde estrella','#000')}{sw('#FDE105','Amarillo chispa','#000')}{sw('#03CBDE','Cian','#000')}{sw('#F73F92','Rosa','#000')}</div>
<h2>En uso (simulado)</h2><div class="g" style="grid-template-columns:1.5fr 1fr 1fr">
<div class="b k" style="height:330px"><div style="text-align:center">{i(ap+N,'height:250px;margin:auto')}<small>Inicio de juego</small></div></div>
<div class="b" style="height:330px;background:#4a5d7a;color:#fff"><div style="text-align:center">{i('05-iconos/icono-app-1024.png','height:140px;border-radius:31px;margin:auto')}<div style="margin-top:10px">Suyu Misi</div></div></div>
<div class="b" style="height:330px;place-items:stretch;align-content:center;gap:26px"><div style="background:#dfe1e5;border-radius:8px 8px 0 0;padding:8px 8px 0"><div class="r" style="background:#fff;border-radius:7px 7px 0 0;padding:9px 12px;gap:9px;width:190px;font-size:13px">{i('05-iconos/favicon-16.png')}Suyu Misi</div></div>
<div class="r" style="background:#202124;border-radius:8px 8px 0 0;padding:8px 8px 0"><div class="r" style="background:#35363a;color:#fff;border-radius:7px 7px 0 0;padding:9px 12px;gap:9px;width:190px;font-size:13px">{i('05-iconos/favicon-16.png')}Suyu Misi</div></div>
<div class="r" style="border:1px solid #d0d7de;border-radius:8px;padding:14px;font-size:14px">{i('04-lab/suyu-misi-lab-avatar.svg','height:52px;border-radius:50%')}<div><b>suyu-misi-lab</b><br><span style="color:#666">Prototipos y herramientas</span></div></div></div></div></html>'''
open(D+'/presentacion.html','w').write(h)
