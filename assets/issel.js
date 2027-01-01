/* قائمة الأعداد المنسدلة — تُبنى من issues/index.json عند فتح الصفحة، فمافيش تحديث يدوي */
(function () {
  var s = document.getElementById('issel');
  if (!s) return;
  var cur = s.getAttribute('data-cur') || '';
  function go() { if (s.value) location.href = s.value; }
  s.onchange = go;
  fetch('issues/index.json', { cache: 'no-store' })
    .then(function (r) { return r.json(); })
    .then(function (d) {
      var list = (d.issues || []).slice().sort(function (a, b) { return a.issue - b.issue; });
      if (!list.length) return;
      var html = list.map(function (it) {
        var v = it.text_url || ('read-' + (it.issue < 10 ? '0' + it.issue : it.issue) + '.html');
        var sel = (v === cur) ? ' selected' : '';
        return '<option value="' + v + '"' + sel + '>' + (it.number_ar || ('العَدَدُ ' + it.issue)) + '</option>';
      }).join('');
      s.innerHTML = html;
      s.onchange = go;
    })
    .catch(function () { /* لو الشبكة فشلت تفضل الاختيارات الثابتة */ });
})();
