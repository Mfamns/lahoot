/* قائمة المقالات المنسدلة — تُبنى من articles/index.json عند فتح الصفحة */
(function () {
  var s = document.getElementById('artsel');
  if (!s) return;
  var cur = s.getAttribute('data-cur') || '';
  function go() { if (s.value) location.href = s.value; }
  s.onchange = go;
  fetch('articles/index.json', { cache: 'no-store' })
    .then(function (r) { return r.json(); })
    .then(function (d) {
      var list = d.articles || [];
      if (!list.length) return;
      s.innerHTML = list.map(function (a) {
        var sel = (a.page === cur) ? ' selected' : '';
        return '<option value="' + a.page + '"' + sel + '>' + a.title + '</option>';
      }).join('');
      s.onchange = go;
    })
    .catch(function () {});
})();
