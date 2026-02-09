const CACHE_NAME = 'jobtrack-ultimate-v1';
const ASSETS = [
    './apptracker-ultimate.html',
    './manifest.json',
    './jobtrack_pro_icon_512.png',
    './jobtrack_pro_icon_192.png'
];

// Install Event - Cache Files
self.addEventListener('install', (event) => {
    event.waitUntil(
        caches.open(CACHE_NAME).then((cache) => {
            console.log('[Service Worker] Caching all: app shell and content');
            return cache.addAll(ASSETS);
        })
    );
    self.skipWaiting();
});

// Activate Event - Cleanup Old Caches
self.addEventListener('activate', (event) => {
    event.waitUntil(
        caches.keys().then((keyList) => {
            return Promise.all(
                keyList.map((key) => {
                    if (key !== CACHE_NAME) {
                        console.log('[Service Worker] Removing old cache', key);
                        return caches.delete(key);
                    }
                })
            );
        })
    );
    self.clients.claim();
});

// Fetch Event - Network First for HTML, Cache First for others
self.addEventListener('fetch', (event) => {
    // Navigation requests (HTML) -> Network First, fallback to Cache
    if (event.request.mode === 'navigate') {
        event.respondWith(
            fetch(event.request)
                .then((response) => {
                    return caches.open(CACHE_NAME).then((cache) => {
                        cache.put(event.request, response.clone());
                        return response;
                    });
                })
                .catch(() => {
                    return caches.match(event.request)
                        .then(response => {
                            if (response) return response;
                            // If offline and not in cache (shouldn't happen if installed), show valid offline page if we had one
                            // For single file app, this cache match is critical
                            return caches.match('./apptracker-ultimate.html');
                        });
                })
        );
    } else {
        // Static assets (images, manifest) -> Cache First, fallback to Network
        event.respondWith(
            caches.match(event.request).then((response) => {
                return response || fetch(event.request);
            })
        );
    }
});
