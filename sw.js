const CACHE='airport-lt-v1-__BUILD__';
const ASSETS=['./','./index.html','./manifest.webmanifest','./icon-192.png','./icon-512.png'];
self.addEventListener('install',e=>e.waitUntil((async()=>{const c=await caches.open(CACHE);await c.addAll(ASSETS.map(x=>new Request(x,{cache:'reload'})));await self.skipWaiting()})()));
self.addEventListener('activate',e=>e.waitUntil((async()=>{for(const k of await caches.keys())if(k.startsWith('airport-lt-')&&k!==CACHE)await caches.delete(k);await self.clients.claim()})()));
self.addEventListener('fetch',e=>{let req=e.request;if(req.method!=='GET'||new URL(req.url).origin!==self.location.origin)return;if(req.mode==='navigate'){e.respondWith((async()=>{const c=await caches.open(CACHE);return await c.match('./index.html')||await fetch(req)})());return}e.respondWith((async()=>{const c=await caches.open(CACHE);return await c.match(req)||fetch(req)})())});
