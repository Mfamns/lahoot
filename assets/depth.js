/* طبقات العمق: بارالاكس خفيف + جزيئات أمامية — يتوقف على الموبايل وتقليل الحركة */
(function(){
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = matchMedia('(hover: hover) and (min-width: 761px)').matches;
  var bg = document.getElementById('bgfx'), fg = document.getElementById('fgfx');
  if(!bg || !fg) return;
  if(reduce){ fg.style.display='none'; return; }
  var tx=0, ty=0, raf=null;
  function apply(){
    raf=null;
    bg.style.transform='translate3d('+(tx*8).toFixed(2)+'px,'+(ty*6).toFixed(2)+'px,0) scale(1.04)';
    fg.style.transform='translate3d('+(-tx*18).toFixed(2)+'px,'+(-ty*12).toFixed(2)+'px,0)';
  }
  if(fine){
    addEventListener('pointermove', function(e){
      tx = (e.clientX/innerWidth - .5) * 2;
      ty = (e.clientY/innerHeight - .5) * 2;
      if(!raf) raf = requestAnimationFrame(apply);
    }, {passive:true});
  }
  var sraf=null;
  addEventListener('scroll', function(){
    if(sraf) return;
    sraf = requestAnimationFrame(function(){
      sraf=null;
      var y = Math.min(scrollY, 900);
      bg.style.backgroundPosition = 'center ' + (-y*0.06).toFixed(1) + 'px';
    });
  }, {passive:true});
})();
