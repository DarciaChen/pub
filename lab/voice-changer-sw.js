// 變聲器的離線快取：先抓網路最新版，沒網路才用快取，避免看到舊版
const CACHE = 'voice-changer-v1';
const FILES = ['voice-changer.html', 'voice-changer-assets/SignalsmithStretch.mjs',
  'voice-changer-assets/manifest.json', 'voice-changer-assets/icon-192.png', 'voice-changer-assets/icon-512.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES))); self.skipWaiting(); });
self.addEventListener('activate', e => { e.waitUntil(self.clients.claim()); });
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  e.respondWith(fetch(e.request).then(r => {
    const copy = r.clone(); caches.open(CACHE).then(c => c.put(e.request, copy)); return r;
  }).catch(() => caches.match(e.request, { ignoreSearch: true })));
});
