# Inserisce in index.html solo le icone usate (#t- = Tabler, #h- = Healthicons)
import json,re,sys
# Prima: npm i @iconify-json/tabler @iconify-json/healthicons
P='node_modules/@iconify-json/'
src={'t':json.load(open(P+'tabler/icons.json')),'h':json.load(open(P+'healthicons/icons.json'))}
f=sys.argv[1];s=open(f).read()
used=sorted(set(re.findall(r'#([th])-([a-z0-9-]+)',s)))
out=[];miss=[]
for k,n in used:
    d=src[k]
    if n not in d['icons']:miss.append(k+'-'+n);continue
    w=d['icons'][n].get('width',d.get('width',24));h=d['icons'][n].get('height',d.get('height',24))
    out.append(f'<symbol id="{k}-{n}" viewBox="0 0 {w} {h}">{d["icons"][n]["body"]}</symbol>')
sp='<svg width="0" height="0" style="position:absolute" aria-hidden="true">'+''.join(out)+'</svg>'
s=re.sub(r'<!--ICONS-->.*?<!--/ICONS-->','<!--ICONS-->'+sp+'<!--/ICONS-->',s,flags=re.S)
open(f,'w').write(s);print('icone:',len(out),'mancanti:',miss)
