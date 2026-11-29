/* Tanitim videolari (bkz. _tanitim.py).
 * - Sayfa acilirken yalnizca kapak (poster) iner; video dosyasi sayfa yuklendikten
 *   sonra ve video gorunur alana girince baglanir.
 * - Ekran genisligi 900 px ve altiysa 720p, ustundeyse 1080p dosya secilir.
 * - Sessiz otomatik oynar (tarayicilar sesli otomatik oynatmaya izin vermez);
 *   "Sesi ac" dugmesi sesi acar ve kontrolleri gosterir.
 * - Veri tasarrufu modu veya "hareketi azalt" tercihinde otomatik oynatmaz; kapak
 *   ve oynat dugmesi gorunur.
 * - Gorunur alandan cikinca durur.
 */
(function () {
  var vids = document.querySelectorAll('video.tv-v');
  if (!vids.length) return;
  var az = (navigator.connection && navigator.connection.saveData) ||
           (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);

  function src(v) {
    return (window.innerWidth <= 900 ? v.dataset.srcSd : v.dataset.srcHd);
  }
  function bagla(v) {
    if (v.dataset.bagli) return;
    v.dataset.bagli = '1';
    v.src = src(v);
  }
  function hazirla(v) {
    var btn = v.parentNode.querySelector('.tv-ses');
    if (az) {
      v.controls = true;
      v.addEventListener('play', function () { bagla(v); }, { once: true });
      v.addEventListener('click', function () { bagla(v); });
      return;
    }
    if (btn) {
      btn.hidden = false;
      btn.addEventListener('click', function () {
        v.muted = false; v.controls = true; btn.hidden = true;
        if (v.paused) v.play();
        if (typeof gtag === 'function') gtag('event', 'tanitim_video_ses', { video: v.parentNode.dataset.key });
      });
    }
    if (!('IntersectionObserver' in window)) { bagla(v); v.play().catch(function () {}); return; }
    new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) { bagla(v); var p = v.play(); if (p) p.catch(function () { v.controls = true; }); }
        else if (!v.paused) v.pause();
      });
    }, { threshold: 0.35 }).observe(v);
    v.addEventListener('ended', function () { v.controls = true; if (btn) btn.hidden = true; });
  }
  /* Ana sayfa tek dosyada 5 dil: o dilde video yoksa bolum gizlenir. */
  function dilKontrol() {
    var lg = (document.documentElement.lang || 'tr').slice(0, 2);
    document.querySelectorAll('figure.tv[data-langs]').forEach(function (f) {
      var var_ = f.dataset.langs.split(',').indexOf(lg) > -1;
      f.parentNode.hidden = !var_;
      var v = f.querySelector('video');
      if (!var_ && v && !v.paused) v.pause();
    });
  }
  dilKontrol();
  new MutationObserver(dilKontrol).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
  function basla() { vids.forEach(hazirla); }
  if (document.readyState === 'complete') basla();
  else window.addEventListener('load', basla);
})();
