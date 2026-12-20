const V = "kapi-b2-v3";
const SHELL = ["./","index.html","manifest.webmanifest","icon-192.png","icon-512.png","img/bruno.webp","img/hugwing.webp","img/jjinny.webp","img/kapi.webp","img/philemon.webp","img/rami.webp","img/roco.webp","img/art4.webp","img/art5.webp","img/art8.webp","img/art11.webp","img/art14.webp","img/art17.webp","img/art20.webp","img/art24.webp"];
self.addEventListener("install", e => {
  e.waitUntil(caches.open(V).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== V).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", e => {
  const u = new URL(e.request.url);
  if (e.request.method !== "GET" || u.origin !== location.origin) return;
  if (e.request.mode === "navigate") {
    e.respondWith(fetch(e.request).then(r => { const c = r.clone(); caches.open(V).then(x => x.put(e.request, c)); return r; }).catch(() => caches.match(e.request).then(r => r || caches.match("index.html"))));
    return;
  }
  if (e.request.headers.has("range")) return;
  e.respondWith(caches.match(e.request).then(r => r || fetch(e.request).then(res => {
    if (res.ok && res.status === 200) { const c = res.clone(); caches.open(V).then(x => x.put(e.request, c)); }
    return res;
  })));
});
