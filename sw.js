// Service worker Latihan CPNS — cache-first untuk aset statis (app 100% offline)
const CACHE = "cpns-v2";
const ASSETS = [
  "./", "index.html", "manifest.json",
  "cpns_bank_a.json", "cpns_bank_b.json", "cpns_bank_c.json",
  "cpns_bank_d.json", "cpns_bank_e.json", "cpns_bank_f.json", "cpns_bank_g.json",
  "icon-192.png", "icon-512.png", "icon-maskable.png", "favicon.png"
];
self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(ASSETS)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(ks =>
    Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))
  ).then(() => self.clients.claim()));
});
self.addEventListener("fetch", e => {
  if (e.request.method !== "GET") return;
  e.respondWith(
    caches.match(e.request).then(hit => {
      if (hit) return hit;
      return fetch(e.request).then(res => {
        if (res.ok && new URL(e.request.url).origin === location.origin) {
          const copy = res.clone();
          caches.open(CACHE).then(c => c.put(e.request, copy));
        }
        return res;
      }).catch(() => caches.match("./"));
    })
  );
});
