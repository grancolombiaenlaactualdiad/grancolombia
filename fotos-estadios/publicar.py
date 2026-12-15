# Genera las versiones web de los estadios y la sección de futbol.html
import json,re,os,html,unicodedata
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R)
s=open('assets/js/data.js',encoding='utf8').read(); s=s[s.index('=')+1:].rstrip().rstrip(';'); d=json.loads(s)
def slug(t): return re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFKD',t).encode('ascii','ignore').decode().lower()).strip('-')
P=open('fotos-estadios/PROMPT-ESTADIOS.md',encoding='utf8').read()
NUEVO={'santa-fe':'Estadio Santa Fe','bogota-fc':'Estadio Bogotá FC','bolivar-fc-de-bogota':'Estadio Bolívar FC','caracas-fc':'Estadio Caracas FC','independiente-medellin':'Estadio Independiente Medellín'}
V=[('aerea','vista aérea'),('calle','llegada de los hinchas'),('grada','desde la tribuna'),('cancha','desde la cancha')]
bloques=[]
for x in d['futbol']:
    eq=x['eq'].title().replace(' De ',' de ').replace('Fc','FC'); id=slug(eq)
    if not all(os.path.exists(f'fotos-estadios/generadas/{id}-{v}.jpg') for v,_ in V): continue
    m=re.search(r'`'+re.escape(id)+r'`.*?Basado en el \*\*(.+?)\*\*',P,re.S)
    est=NUEVO.get(id) or (m.group(1) if m else 'Estadio')
    figs=[]
    for v,txt in V:
        src=f'fotos-estadios/generadas/{id}-{v}.jpg'; out=f'assets/img/estadios/{id}-{v}.jpg'
        if not os.path.exists(out) or os.path.getmtime(out)<os.path.getmtime(src):
            im=Image.open(src).convert('RGB'); im.thumbnail((1400 if v=='aerea' else 900,)*2); im.save(out,quality=78,optimize=True,progressive=True)
        W,H=Image.open(out).size
        figs.append(f'<figure class="est-{v}"><img src="./assets/img/estadios/{id}-{v}.jpg" width="{W}" height="{H}" loading="lazy" alt="{html.escape(est)}, {txt}"><figcaption>{txt.capitalize()}</figcaption></figure>')
    cap=format(x['est'],',').replace(',','.')
    bloques.append(f'<article class="estadio" id="estadio-{id}"><h3>{html.escape(est)}</h3><p class="suave">{html.escape(eq)} · {html.escape(x["ciudad"])} · <strong>{cap}</strong> espectadores</p><div class="estadio-fotos">'+''.join(figs)+'</div></article>')
sec=('<!-- estadios -->\n<section class="lamina" data-folio="Estadios">\n  <p class="rotulo">'+str(len(bloques))+' estadios</p><h2 class="titulo">Los estadios de Primera División</h2>\n'
     '  <p>Así serían los estadios de los clubes de Primera División, de mayor a menor capacidad. Imágenes generadas con IA: recreaciones de cómo se verían hoy si la Gran Colombia existiera.</p>\n  '
     +'\n  '.join(bloques)+'\n</section>\n<!-- /estadios -->')
p='futbol.html'; t=open(p,encoding='utf8').read()
t=re.sub(r'<!-- estadios -->.*?<!-- /estadios -->\n?','',t,flags=re.S)
anchor='<div class="dos-col">\n<section class="lamina" data-folio="Segunda división">'
assert anchor in t
t=t.replace(anchor,sec+'\n'+anchor,1); open(p,'w',encoding='utf8').write(t)
print(len(bloques),'estadios')
