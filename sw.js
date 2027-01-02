const C='logos-v100';
/* كاش «المحمّلة» بيتعمل بعدين باسم logos-dl… — ميتلمسش هنا */
const KEEP=/^logos-dl/;
const A=['index.html','downloaded.html','dl.js','articles.html','issues.html','about.html','article-what-is-theology.html','styles.css','assets/logo.png','assets/logo-t.png','version.json','search.html','topics.html','issue-01.html','read-01.html','slides-01.html','pdf-01.html','assets/covers/cover-01.jpg','assets/issues/logos-01.pdf','issues/index.json','issue-02.html','read-02.html','slides-02.html','pdf-02.html','assets/covers/cover-02.jpg','assets/issues/logos-02.pdf','issue-03.html','read-03.html','slides-03.html','pdf-03.html','assets/covers/cover-03.jpg','assets/issues/logos-03.pdf','issue-06.html','read-06.html','assets/covers/cover-06.jpg','assets/issues/logos-06.pdf','issue-07.html','read-07.html','slides-07.html','pdf-07.html','assets/covers/cover-07.jpg','assets/issues/logos-07.pdf','issues/issue-07-sync.json','issue-08.html','read-08.html','slides-08.html','pdf-08.html','assets/covers/cover-08.jpg','assets/issues/logos-08.pdf','issues/issue-08-script.txt'];
self.addEventListener('install',e=>e.waitUntil(
  caches.open(C).then(c=>Promise.all(A.map(u=>c.add(u).catch(()=>null)))).then(()=>self.skipWaiting())
));
self.addEventListener('activate',e=>e.waitUntil(
  caches.keys()
    .then(ks=>Promise.all(ks.filter(x=>x!==C&&!KEEP.test(x)).map(x=>caches.delete(x))))
    .then(()=>self.clients.claim())
));
self.addEventListener('message',e=>{if(e.data==='skipWaiting')self.skipWaiting();});
/* الشبكة الأول لكل طلب GET من نفس الأصل — الكاش احتياطي بس لو الشبكة فشلت */
self.addEventListener('fetch',e=>{
  const req=e.request;
  if(req.method!=='GET')return;
  let u;try{u=new URL(req.url);}catch(err){return;}
  if(u.origin!==self.location.origin)return;
  /* المحمّلة: الملف اللي المستخدم حمّله بنفسه بيتقدّم على الشبكة — عشان يفتح من غير نت */
  if(/\.(mp3|pdf)$/i.test(u.pathname)){
    e.respondWith(caches.open('logos-dl-v1').then(c=>c.match(u.origin+u.pathname)).then(hit=>hit||fetch(req)));
    return;
  }
  /* الصوت والفيديو: منعديش عليهم خالص عشان الـRange والتقديم/الرجوع */
  if(/\.(m4a|aac|wav|ogg|mp4|m4v|webm)$/i.test(u.pathname))return;
  e.respondWith(
    fetch(req,{cache:'reload'}).then(res=>{
      if(res&&res.status===200&&res.type==='basic'){const cl=res.clone();caches.open(C).then(c=>c.put(req,cl)).catch(()=>{});}
      return res;
    }).catch(()=>caches.match(req,{ignoreSearch:true}).then(r=>r||caches.match('index.html')))
  );
});
