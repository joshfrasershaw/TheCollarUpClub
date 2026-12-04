// v4: leave document navigations to the browser, especially Safari redirects.
const CACHE="tcuc-mobile-v4";
const SHELL=["/mobile.css?v=4","/mobile.js?v=4","/style.css","/fixtures.js","/manifest.webmanifest","/assets/club-logo.webp","/assets/collar.svg"];
const isPage=u=>/^\/(articles|shelves|latest)\/[\w-]+\.html$|^\/(latest|features|fixtures)\.html$/.test(u.pathname)||(u.pathname==="/index.html"&&u.searchParams.has("website"));
const cacheable=r=>r.ok&&!r.redirected&&r.type!=="opaque"&&r.type!=="opaqueredirect";
self.addEventListener("install",e=>e.waitUntil((async()=>{
  try{const c=await caches.open(CACHE);await Promise.allSettled(SHELL.map(async p=>{const r=await fetch(p,{cache:"reload",redirect:"error"});if(cacheable(r))await c.put(p,r)}))}catch{}
  await self.skipWaiting();
})()));
self.addEventListener("activate",e=>e.waitUntil((async()=>{
  try{const fresh=await caches.open(CACHE);for(const name of await caches.keys()){if(!name.startsWith("tcuc-mobile-")||name===CACHE)continue;const old=await caches.open(name);for(const req of await old.keys()){if(!isPage(new URL(req.url)))continue;const r=await old.match(req);if(r&&cacheable(r)&&!await fresh.match(req))await fresh.put(req,r)}await caches.delete(name)}}catch{}
  await self.clients.claim();
})()));
self.addEventListener("fetch",e=>{
  const req=e.request;
  if(req.method!=="GET"||req.mode==="navigate"||req.destination==="document"||req.redirect!=="follow")return;
  const u=new URL(req.url);if(u.origin!==self.location.origin)return;
  if(!SHELL.includes(u.pathname+u.search)&&!isPage(u))return;
  e.respondWith((async()=>{
    let c;try{c=await caches.open(CACHE)}catch{}
    try{const r=await fetch(req,{cache:"no-cache"});if(c&&cacheable(r)){try{await c.put(req,r.clone())}catch{}}if(r.ok||!c)return r;const saved=await c.match(req);return saved&&cacheable(saved)?saved:r}
    catch(error){const saved=c&&await c.match(req);if(saved&&cacheable(saved))return saved;throw error}
  })());
});
