// オフライン対応用の Service Worker
// - 自サイトのファイルは「ネットワーク優先」: 常に最新を取得し、オフライン時だけ保存済みのものを使う
// - 広告など外部サイトへのリクエストには関与しない（古い広告スクリプトを使い回さないため）
const CACHE_NAME = 'pk-trainer-cache-v64';
const ASSETS_TO_CACHE = [
  './',
  './index.html',
  './manifest.webmanifest',
  './icon-192.png',
  './icon-512.png',
  './apple-touch-icon.png',
  './icon-menu.png'
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => cache.addAll(ASSETS_TO_CACHE))
  );
  self.skipWaiting();
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      // 同じドメインのほかのアプリ（ブラックジャック版・バカラ版など）の保存は消さない。自分の古い版だけを消す
      Promise.all(keys.filter((k) => k.startsWith('pk-trainer-cache-') && k !== CACHE_NAME).map((k) => caches.delete(k)))
    )
  );
  self.clients.claim();
});

self.addEventListener('fetch', (event) => {
  const req = event.request;
  if (req.method !== 'GET') return;
  if (new URL(req.url).origin !== self.location.origin) return;

  event.respondWith(
    // GitHub Pages はページを10分間ブラウザに保存してよいと配信するため、
    // 'no-cache' で毎回サーバーに更新の有無を確認する（更新がなければ確認だけで済む）
    fetch(req, { cache: 'no-cache' })
      .then((response) => {
        if (response.ok) {
          const copy = response.clone();
          caches.open(CACHE_NAME).then((cache) => cache.put(req, copy));
        }
        return response;
      })
      .catch(() => caches.match(req, { ignoreSearch: true }))
  );
});
