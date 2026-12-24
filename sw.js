// Cambia VERSIONE a ogni aggiornamento dell'app
const VERSIONE='v2.0';
const FILE=['./','index.html','manifest.webmanifest','icon-192.png','icon-512.png',
 'fonts/archivo-latin-wdth-normal.woff2','fonts/source-serif-4-latin-400-italic.woff2','carta/sestri.json','carta/ombra.webp','carta/curve.svg',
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
self.addEventListener('install',e=>{e.waitUntil(caches.open(VERSIONE).then(c=>c.addAll(FILE)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==VERSIONE).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
// Pagina: prima la rete (così si aggiorna), se non c'è rete usa la copia salvata.
// Altri file: prima la copia salvata.
self.addEventListener('fetch',e=>{
  const r=e.request;if(r.method!=='GET')return;
  if(r.mode==='navigate'){
    e.respondWith(fetch(r).then(res=>{const c=res.clone();caches.open(VERSIONE).then(x=>x.put('index.html',c));return res}).catch(()=>caches.match('index.html')));
    return;
  }
  e.respondWith(caches.match(r).then(m=>m||fetch(r).then(res=>{if(res.ok&&new URL(r.url).origin===location.origin){const c=res.clone();caches.open(VERSIONE).then(x=>x.put(r,c))}return res})));
});
