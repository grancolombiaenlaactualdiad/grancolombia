import json,unicodedata,re,os,html
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R)
def n(s): return re.sub(r'\s+',' ',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()).strip()
s=open('assets/js/data.js',encoding='utf8').read(); s=s[s.index('=')+1:].rstrip().rstrip(';'); d=json.loads(s)
dep={x['slug']:x for x in d['departamentos']}
c=json.load(open('fotos-ciudades/ciudades.json'))
if not any(x['id']=='covenas' for x in c):
    c.append({'id':'covenas','departamento':'sucre','ciudad':'Coveñas','tipo':'ciudad','busqueda':'Coveñas','estilo':'Playa muy ancha en el golfo de Morrosquillo, torres altas y un conjunto inspirado en Marina Bay Sands','poblacion_atlas':137804,'foto':None})
    json.dump(c,open('fotos-ciudades/ciudades.json','w'),ensure_ascii=False,indent=2);open('fotos-ciudades/ciudades.json','a').write('\n')
cred=json.load(open('fotos-ciudades/originales/CREDITOS.json'))
# vistas adicionales: id -> (ciudad base, ¿es la principal del mapa?)
EXTRAS={'magangue-aerea-2':('magangue',True),'esmeraldas-cc':('esmeraldas',False)}
base={x['id']:x for x in c}
for eid,(bid,princ) in EXTRAS.items():
    if eid in base: continue
    e=dict(base[bid]); e['id']=eid; e['_extra']=bid; e['_princ']=princ; c.append(e)
    if princ: base[bid]['_sec']=True
by={}
for x in c:
    src=f"fotos-ciudades/generadas/{x['id']}.jpg"
    if not os.path.exists(src): continue
    out=f"assets/img/ciudades/{x['id']}.jpg"; outm=f"assets/img/ciudades/{x['id']}-m.jpg"
    if not os.path.exists(out) or os.path.getmtime(out)<os.path.getmtime(src):
        im=Image.open(src).convert('RGB')
        a=im.copy(); a.thumbnail((1600,1600)); a.save(out,quality=80,optimize=True,progressive=True)
        b=im.copy(); b.thumbnail((520,520)); b.save(outm,quality=74,optimize=True)
    W,H=Image.open(out).size
    mf=f"assets/js/muni/{x['departamento']}.js"
    keys=list(json.loads(open(mf,encoding='utf8').read().split('=',1)[1].rstrip().rstrip(';'))['m'].keys()) if os.path.exists(mf) else []
    city=n(x['ciudad'].split('/')[0].split('(')[0])
    if x['id']=='bogota': hit=['*']
    else:
        hit=[k for k in keys if n(k).split(' - ')[0].strip()==city] or [k for k in keys if n(k).startswith(city)] or [k for k in keys if city in n(k)]
        if x['id']=='ciudad-de-panama': hit=[k for k in keys if n(k)=='panama']
        if x['id']=='coro': hit=[k for k in keys if 'Santa Ana de Coro' in k]
        if x['id']=='san-jose-de-cucuta': hit=[k for k in keys if k=='Cúcuta' or n(k).startswith('cucuta ')]
        if x['id']=='san-juan-de-pasto': hit=[k for k in keys if k=='Pasto']
        if x['id']=='santiago-de-veraguas': hit=['Santiago']
        if x['id']=='puerto-limon': hit=['LIMON']
        if x['id']=='acarigua-araure': hit=['Acarigua - Páez','Araure - Araure']
        hit=hit[:2] if x['id']=='acarigua-araure' else hit[:1]
    if x.get('_sec') or (x.get('_extra') and not x.get('_princ')): hit=[]
    by.setdefault(x['departamento'],[]).append((x,hit,W,H))
miss=[]
for slug,L in by.items():
    L.sort(key=lambda t:(-t[0]['poblacion_atlas'],0 if t[0].get('_princ') else 1 if t[0].get('_sec') or not t[0].get('_extra') else 2))
    figs=[]
    for x,hit,W,H in L:
        nm=x['ciudad'].split('/')[0].strip()
        cr=cred.get(x['id']) if x['id'] not in ('pedernales','covenas') else None
        if cr:
            fuente='Wikimedia Commons' if 'wikimedia' in cr['pagina'] else re.sub(r'^www\.','',cr['pagina'].split('/')[2])
            autor=cr['autor'] if cr.get('autor') and cr['autor'] not in ('No indicado','Desconocido') else 'autor no indicado'
            credit=f" Generada con IA a partir de una foto de {html.escape(autor)} (<a href=\"{cr['pagina']}\" rel=\"nofollow\">{html.escape(fuente)}</a>, {html.escape(cr['licencia'])})."
            ref=cr.get('referencia_adicional')
            if ref:
                credit+=f' Referencia adicional de <a href="{html.escape(ref["pagina"])}" rel="nofollow">{html.escape(ref["autor"])}</a> ({html.escape(ref["licencia"])}).'
        else: credit=" Imagen generada con IA."
        descripcion=html.escape(x.get('descripcion', 'Así se vería hoy si la Gran Colombia existiera.'))
        if x['id']=='santiago-de-tolu':
            credit=' Recreación con IA a partir de referencias de la autora.'
        if x['id']=='magangue':
            credit=' Recreación con IA basada en una vista satelital aportada al proyecto.'
        if x['id']=='magangue-aerea-2':
            credit+=' Trazado basado en una vista satelital aportada al proyecto.'
        figs.append(
          f'<figure class="foto-ciudad" data-munis="{html.escape(json.dumps(hit,ensure_ascii=False))}" data-mini="../assets/img/ciudades/{x["id"]}-m.jpg">'
          f'<img src="../assets/img/ciudades/{x["id"]}.jpg" width="{W}" height="{H}" loading="lazy" alt="{html.escape(nm)} en la Gran Colombia: recreación de cómo se vería hoy">'
          f'<figcaption><b>{html.escape(nm)}</b> · {"capital" if x["tipo"]=="capital" else "ciudad"} · {format(x["poblacion_atlas"],",").replace(",",".")} habitantes en el atlas. {descripcion}<span class="credito">{credit}</span></figcaption></figure>')
        if not hit and not x.get('_extra') and not x.get('_sec') and os.path.exists(f"assets/js/muni/{slug}.js"): miss.append(x['id'])
    block='<!-- fotos-ciudades -->\n  <div class="fotos-dep">\n    <p class="rotulo">Sus ciudades hoy</p>\n    '+'\n    '.join(figs)+'\n  </div>\n  <!-- /fotos-ciudades -->'
    p=f'departamentos/{slug}.html'; t=open(p,encoding='utf8').read()
    t=re.sub(r'\n?\s*<!-- fotos-ciudades -->.*?<!-- /fotos-ciudades -->','',t,flags=re.S)
    anchor='<div id="treemap"></div></div>\n  </div>'
    assert anchor in t, slug
    t=t.replace(anchor,anchor+'\n  '+block,1)
    open(p,'w',encoding='utf8').write(t)
print('deps',len(by),'fotos',sum(len(v) for v in by.values()),'sin muni:',miss)
