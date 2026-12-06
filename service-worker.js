// Replaces the old blog's Workbox service worker, which served a cached copy of
// the old home page. This one clears those caches and handles no requests, so
// browsers that installed the old worker load every page from the network.
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.map((key) => caches.delete(key))))
      .then(() => self.clients.claim())
  );
});
