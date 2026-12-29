// Mocklify service worker: ilovani o'rnatish (PWA) uchun. So'rovlarni keshlamaydi — hammasi to'g'ridan-to'g'ri tarmoqdan.
self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", (e) => e.waitUntil(self.clients.claim()));
self.addEventListener("fetch", () => {});
