const CACHE = 'criabots-v73';
const ASSETS = ['./', 'index.html', 'style.css?v=38', 'js/fx.js?v=3', 'js/arena.js?v=3', 'game.js?v=54', 'combate.js?v=10', 'admin.js?v=7', 'js/guia.js?v=3', 'js/datos.js?v=3', 'js/robot.js?v=41', 'js/fuego.js?v=8', 'js/qrcode.min.js?v=1', 'img/nav/inicio.webp?v=1', 'img/nav/criaturas.webp?v=1', 'img/nav/combatir.webp?v=1', 'img/nav/criadero.webp?v=1', 'img/nav/mercado.webp?v=1',
  'manifest.json?v=3', 'img/logo.webp', 'img/icon-192.png?v=3', 'img/icon-512.png?v=3', 'img/icon-180.png?v=3', 'favicon.ico?v=3'];
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(ASSETS)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin) return;
  if (u.pathname.endsWith('version.json')) return;   // la versión siempre se pide a internet
  const pagina = e.request.mode === 'navigate' || u.pathname.endsWith('/') || u.pathname.endsWith('.html');
  if (pagina) {
    e.respondWith(fetch(e.request).then(r => { if (r.ok) { const cp = r.clone(); caches.open(CACHE).then(c => c.put(e.request, cp)); } return r; })
      .catch(() => caches.match(e.request).then(h => h || caches.match('./'))));
    return;
  }
  e.respondWith(caches.open(CACHE).then(async c => {
    const hit = await c.match(e.request);
    const net = fetch(e.request).then(r => { if (r.ok) c.put(e.request, r.clone()); return r; }).catch(() => hit);
    return hit || net;
  }));
});
