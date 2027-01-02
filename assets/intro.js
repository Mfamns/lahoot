/* إنترو قصير مرة واحدة في الجلسة: المكعب بيلف ويستقر، بعدها يدخل خلفية */
(function(){
  try{
    if(sessionStorage.getItem('lg_intro')==='1') return;
    if(matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    if(!matchMedia('(min-width: 761px)').matches) return;   /* الموبايل: من غير تأخير */
    var d=document.createElement('div'); d.id='intro'; d.setAttribute('aria-hidden','true');
    d.innerHTML='<video muted playsinline autoplay preload="auto" poster="assets/video/logos-cube-poster.jpg">'
      +'<source src="assets/video/logos-cube-bg.mp4" type="video/mp4"></video>';
    function done(){ d.classList.add('out'); setTimeout(function(){ d.remove(); }, 620); }
    function start(){
      document.body.appendChild(d);
      try{ sessionStorage.setItem('lg_intro','1'); }catch(e){}
      setTimeout(done, 2300);
    }
    if(document.readyState==='loading') addEventListener('DOMContentLoaded', start); else start();
  }catch(e){}
})();
