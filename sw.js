const C='logos-v5';
const A=['index.html','articles.html','issues.html','about.html','article-what-is-theology.html','styles.css','assets/logo.png','assets/logo-t.png','version.json','search.html','topics.html','issue-01.html','read-01.html','slides-01.html','pdf-01.html','assets/covers/cover-01.jpg','assets/issues/logos-01.pdf','issues/index.json','issue-02.html','read-02.html','slides-02.html','pdf-02.html','assets/covers/cover-02.jpg','assets/issues/logos-02.pdf'];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(A)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x))))));
self.addEventListener('fetch',e=>{
  if(e.request.method!=='GET')return;
  e.respondWith(caches.match(e.request).then(r=>r||fetch(e.request).then(res=>{
    const cl=res.clone();caches.open(C).then(c=>c.put(e.request,cl));return res;}).catch(()=>caches.match('index.html'))));
});
