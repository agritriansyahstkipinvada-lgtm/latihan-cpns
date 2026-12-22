// Service worker Latihan CPNS — network-first untuk halaman & bank soal (selalu segar saat online), cache-first untuk ikon; tetap 100% offline
const CACHE = "cpns-v5";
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
  let url;
  try{ url = new URL(e.request.url); }catch(err){ return; }
  if(url.origin !== location.origin) return;
  const segar = e.request.mode === "navigate" || url.pathname.endsWith(".html") || url.pathname.endsWith(".json");
  if(segar){
    // Halaman & bank soal: internet dulu, cache hanya sebagai cadangan offline
    e.respondWith(
      fetch(e.request).then(res => {
        if(res.ok){
          const copy = res.clone();
          caches.open(CACHE).then(c => c.put(e.request, copy));
        }
        return res;
      }).catch(() => caches.match(e.request).then(hit => hit || caches.match("./")))
    );
  } else {
    // Ikon & aset stabil: cache dulu
    e.respondWith(
      caches.match(e.request).then(hit => hit || fetch(e.request).then(res => {
        if(res.ok){
          const copy = res.clone();
          caches.open(CACHE).then(c => c.put(e.request, copy));
        }
        return res;
      }))
    );
  }
});
