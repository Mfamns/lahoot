/* تشغيل خلفية المكعب: لو المتصفح رفض autoplay نبدأ عند أول لمسة/كليك */
(function(){
  var v=document.getElementById('bgvid'); if(!v) return;
  function kick(){ if(v.paused){ var p=v.play(); if(p&&p.catch) p.catch(function(){}); } }
  document.addEventListener('touchstart', kick, {passive:true, once:true});
  document.addEventListener('click', kick, {once:true});
  document.addEventListener('visibilitychange', function(){ if(!document.hidden) kick(); });
  if(v.readyState===0){ v.load(); }
  kick();
})();
