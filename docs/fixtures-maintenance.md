# Fixtures and results

The 2026/27 competitive first-team calendar lives at `fixtures.html`, also loaded by the PWA at `/mobile.html#fixtures`. Update full-time scores, W/D/L, counts, next-fixture and last-result cards, homepage snapshot, and links to match reports after matches. Check the official fixture calendar, league, UEFA and FA for changes. Add cup ties only once confirmed. United were drawn away to Chelsea at Stamford Bridge in the FA Cup third round on 7 December. The 9–10 January 2027 round window is confirmed; replace it with the exact day and UK kick-off when announced. Future fixture dates may change. The site uses a static calendar, not a live score feed.

New pages should include a Fixtures link in the main navigation.


PWA v4: document navigations bypass the service worker to let Safari handle redirects normally. Cache only successful non-redirected subresources and fetched content. Offline cold-start is not supported; existing safe article caches are retained where possible.
