// Cambia VERSIONE a ogni aggiornamento dell'app
const VERSIONE='v3.0';
const FILE=['./','index.html','manifest.webmanifest','icon-192.png','icon-512.png',
 'fonts/archivo-latin-wdth-normal.woff2','fonts/source-serif-4-latin-400-italic.woff2','carta/sestri.json','carta/ombra.webp','carta/curve.svg',
 'img/sfondi/boccadasse.webp','img/sfondi/bosco.webp','img/sfondi/gazzo.webp','img/sfondi/mare.webp','img/sfondi/puntamartin.webp','img/sfondi/scintille.webp','img/sfondi/sestri.webp','img/sfondi/stelle.webp','img/sfondi/torrente.webp',
 'img/piante/cicoria.webp','img/piante/cicuta.webp','img/piante/corbezzolo.webp','img/piante/falloide.webp','img/piante/fico.webp','img/piante/fragola.webp','img/piante/malva.webp','img/piante/mandragora.webp','img/piante/mughetto.webp','img/piante/muscaria.webp','img/piante/olivo.webp','img/piante/ortica.webp','img/piante/ortica2.webp','img/piante/piantaggine.webp','img/piante/piantaggine2.webp','img/piante/rosmarino.webp','img/piante/rovo.webp','img/piante/tarassaco.webp','img/piante/tasso.webp','img/allerta.webp',
 'img/bastone.webp',
 'img/dove.webp',
 'img/frane.webp',
 'img/fuoco_mat.webp',
 'img/fuoco_str.webp',
 'img/generatore.webp',
 'img/incendi.webp',
 'img/industriale.webp',
 'img/laccio.webp',
 'img/mareggiate.webp',
 'img/maschera.webp',
 'img/pls.webp',
 'img/rcp.webp',
 'img/soff_addome.webp',
 'img/soff_colpi.webp',
 'img/terremoto.webp',
 'img/tettoia.webp'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(VERSIONE).then(c=>c.addAll(FILE.map(f=>new Request(f,{cache:'reload'})))).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==VERSIONE).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
// Pagina dell'app: prima la rete (così si aggiorna). Se la rete manca, è lenta (oltre 4 secondi)
// o risponde con un errore, si apre la copia salvata. Si salva solo la pagina dell'app, e solo se è arrivata bene.
// Altri file: prima la copia salvata.
const CASA=new URL('./',location).pathname;
self.addEventListener('fetch',e=>{
  const r=e.request;if(r.method!=='GET')return;
  const u=new URL(r.url);if(u.origin!==location.origin)return;
  if(r.mode==='navigate'){
    if(u.pathname!==CASA&&u.pathname!==CASA+'index.html')return;
    const salvata=()=>caches.match('index.html');
    const rete=fetch(r).then(async res=>{if(res.ok&&!res.redirected){const c=res.clone(),x=await caches.open(VERSIONE);await x.put('index.html',c)}return res});
    e.waitUntil(rete.catch(()=>{}));
    e.respondWith((async()=>{
      const res=await Promise.race([rete.catch(()=>null),new Promise(f=>setTimeout(f,4000,null))]);
      if(res&&res.ok)return res;
      return await salvata()||res||rete;
    })());
    return;
  }
  e.respondWith(caches.match(r).then(m=>m||fetch(r).then(res=>{if(res.ok){const c=res.clone();caches.open(VERSIONE).then(x=>x.put(r,c))}return res})));
});
