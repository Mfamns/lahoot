const C='logos-v35';
const A=['index.html','articles.html','issues.html','about.html','article-what-is-theology.html','styles.css','assets/logo.png','assets/logo-t.png','version.json','search.html','topics.html','issue-01.html','read-01.html','slides-01.html','pdf-01.html','assets/covers/cover-01.jpg','assets/issues/logos-01.pdf','issues/index.json','issue-02.html','read-02.html','slides-02.html','pdf-02.html','assets/covers/cover-02.jpg','assets/issues/logos-02.pdf','issue-03.html','read-03.html','slides-03.html','pdf-03.html','assets/covers/cover-03.jpg','assets/issues/logos-03.pdf'];
/* صفحات لازم تيجي من الشبكة الأول (network-first) عشان التحديث يوصل فورًا */
const NF=/(^|\/)(version\.json|index\.html|(slides|read|issue|pdf)-\d+\.html|issues\/[\w.\-]+\.json)$|\/$/;
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(A)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('message',e=>{if(e.data==='skipWaiting')self.skipWaiting();});
self.addEventListener('fetch',e=>{
  if(e.request.method!=='GET')return;
  var u;try{u=new URL(e.request.url);}catch(err){return;}
  if(NF.test(u.pathname)){
    e.respondWith(fetch(e.request).then(res=>{const cl=res.clone();caches.open(C).then(c=>c.put(e.request,cl));return res;})
      .catch(()=>caches.match(e.request).then(r=>r||caches.match('index.html'))));
    return;
  }
  e.respondWith(caches.match(e.request).then(r=>r||fetch(e.request).then(res=>{
    const cl=res.clone();caches.open(C).then(c=>c.put(e.request,cl));return res;}).catch(()=>caches.match('index.html'))));
});
