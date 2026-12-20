# Scaricamento rispettoso: una richiesta alla volta, pausa tra le richieste, rispetta Retry-After.
import requests, json, time, sys, os, re, hashlib, io
from urllib.parse import quote
from PIL import Image
UA={'User-Agent':'GuidaSopravvivenza/0.7 (https://github.com/icetrouble-sketch/guida-sopravvivenza) python-requests/2'}
API='https://commons.wikimedia.org/w/api.php'
def polite(url, params=None):
    while True:
        r=requests.get(url,params=params,headers=UA,timeout=90)
        if r.status_code==429 or 'too-busy' in r.text[:200] if r.headers.get('content-type','').startswith('application/json') else r.status_code==429:
            ra=int(r.headers.get('retry-after','120') or 120); print('429, aspetto',ra,flush=True); time.sleep(ra+5); continue
        time.sleep(25); return r
def orig(title):
    n=title.replace('File:','',1).replace(' ','_'); h=hashlib.md5(n.encode()).hexdigest()
    return f'https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/'+quote(n)
CATS={'malva':'Malva sylvestris','fragola':'Fragaria vesca','corbezzolo':'Arbutus unedo','fico':'Ficus carica','rosmarino':'Rosmarinus officinalis',
      'cicoria':'Cichorium intybus','borragine':'Borago officinalis','mandragora':'Mandragora autumnalis'}
for k,c in CATS.items():
    if os.path.exists(f'c_{k}.json'): continue
    j=polite(API,{'action':'query','format':'json','generator':'categorymembers','gcmtitle':'Category:'+c,'gcmtype':'file','gcmlimit':50,
                  'prop':'imageinfo','iiprop':'url|size|extmetadata','iiextmetadatafilter':'Artist|LicenseShortName|LicenseUrl'}).json()
    res=[]
    for p in j.get('query',{}).get('pages',{}).values():
        if 'imageinfo' not in p or not re.search(r'\.(jpe?g|png)$',p['title'],re.I): continue
        ii=p['imageinfo'][0]; m=ii.get('extmetadata',{})
        res.append({'title':p['title'],'url':ii['descriptionurl'],'lic':m.get('LicenseShortName',{}).get('value',''),'licurl':m.get('LicenseUrl',{}).get('value',''),
                    'artist':re.sub('<[^>]+>','',m.get('Artist',{}).get('value','')).strip(),'w':ii['width'],'h':ii['height']})
    json.dump(res,open(f'c_{k}.json','w'),indent=1); print(k,len(res),flush=True)
# scarica le immagini scelte (lista in scegli.json: {chiave: [titoli]})
if os.path.exists('scegli.json'):
    for k,titles in json.load(open('scegli.json')).items():
        os.makedirs(f'cand/{k}',exist_ok=True)
        for t in titles:
            p=f'cand/{k}/'+hashlib.md5(t.encode()).hexdigest()[:8]+'.jpg'
            if os.path.exists(p): continue
            r=polite(orig(t))
            if r.status_code==200:
                im=Image.open(io.BytesIO(r.content)).convert('RGB'); im.thumbnail((1400,1400)); im.save(p,quality=90); print('ok',k,t[:60],flush=True)
            else: print('errore',r.status_code,t,flush=True)
print('FINE',flush=True)
