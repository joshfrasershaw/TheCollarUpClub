# Fixtures and results

The 2026/27 competitive first-team calendar lives at `fixtures.html`, also loaded by the PWA at `/mobile.html#fixtures`. Update full-time scores, W/D/L, counts, next-fixture and last-result cards, homepage snapshot, and links to match reports after matches. Check the official fixture calendar, league, UEFA and FA for changes. Add cup ties only once confirmed. The FA Cup third-round placeholder is pending the draw. Future fixture dates may change. The site uses a static calendar, not a live score feed.

New pages should include a Fixtures link in the main navigation.


PWA v4: document navigations bypass the service worker to let Safari handle redirects normally. Cache only successful non-redirected subresources and fetched content. Offline cold-start is not supported; existing safe article caches are retained where possible.
