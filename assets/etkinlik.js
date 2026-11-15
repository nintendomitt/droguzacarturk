/* Etkinlik duyurusu (pop-up).
 * Yalnizca Turkce sayfalarda (html lang="tr") ve BITIS tarihine kadar gosterilir;
 * tarih gecince kendiliginden susar — dosyayi silmeye gerek yok.
 * Yeni etkinlik icin yalnizca EV nesnesini guncelleyin (id'yi degistirin ki
 * onceki etkinligi kapatanlar yenisini de gorebilsin).
 *
 * Kurallar:
 *  - Sayfa acilir acilmaz degil; 6 sn sonra ya da sayfanin %35'i kaydirilinca
 *    (Google'in "araya giren pop-up" cezasina takilmamak icin).
 *  - Ayni oturumda bir kez. "Kapat" denirse 3 gun gosterilmez;
 *    "Bilet al" tiklanirsa bir daha gosterilmez.
 */
(function () {
  var EV = {
    id: 'soylesi-2026-12-04',
    bitis: '2026-12-04T21:00:00+03:00',
    url: 'https://biletino.com/tr/e-1e8z/dr-tahsin-oguz-acarturk-bolum-1-yuksek-deger-olmak-ve-iliskilerde-oz-konumlama/?utm_source=droguzacarturk.com&utm_medium=popup&utm_campaign=soylesi-2026-12-04',
    img: '/assets/etkinlik/soylesi-2026-12-04',
    w: 800, h: 875,
    baslik: 'Söyleşi: Yaşama ve İlişkilere Gerçekçi Yaklaşım',
    alt: 'Dr. Tahsin Oğuz Acartürk söyleşisi — Bölüm 1: Yüksek Değer Olmak ve İlişkilerde Öz Konumlama. 4 Aralık 2026 Cuma, 21:00–23:00, Kuytu.artroom, Bayraklı, İzmir',
    bilgi: '4 Aralık Cuma · 21:00 · Kuytu.artroom, Bayraklı',
    buton: 'Bilet al'
  };

  try {
    if (new Date() >= new Date(EV.bitis)) return;
    if (/bot|crawl|spider|lighthouse/i.test(navigator.userAgent)) return;
    var K = 'ev:' + EV.id, ls = window.localStorage, ss = window.sessionStorage;
    var kayit = ls.getItem(K);
    if (kayit === 'tamam') return;
    if (kayit && Date.now() < +kayit) return;
    if (ss.getItem(K)) return;
  } catch (e) { return; }

  function trMi() { return (document.documentElement.lang || 'tr').slice(0, 2) === 'tr'; }
  function olay(ad) { try { if (typeof gtag === 'function') gtag('event', 'etkinlik_popup', { islem: ad, etkinlik: EV.id }); } catch (e) {} }

  var acildi = false;
  function ac() {
    if (acildi || !trMi()) return;
    acildi = true;
    window.removeEventListener('scroll', kaydir);
    try { sessionStorage.setItem(K, '1'); } catch (e) {}

    var css = document.createElement('style');
    css.textContent =
      '#evp{position:fixed;inset:0;z-index:10000;display:flex;align-items:center;justify-content:center;padding:16px;background:rgba(6,12,28,.72);opacity:0;transition:opacity .25s}' +
      '#evp.on{opacity:1}' +
      '#evp .evk{position:relative;width:min(440px,100%);max-height:calc(100vh - 32px);display:flex;flex-direction:column;background:#0d0d0d;border-radius:14px;overflow:hidden;box-shadow:0 24px 60px rgba(0,0,0,.45);transform:translateY(10px);transition:transform .25s}' +
      '#evp.on .evk{transform:none}' +
      '#evp a.evg{display:block;flex:1 1 auto;min-height:0}' +
      '#evp img{display:block;width:100%;height:100%;max-height:calc(100vh - 140px);object-fit:contain;background:#0d0d0d}' +
      '#evp .eva{display:flex;gap:10px;align-items:center;justify-content:space-between;padding:12px 14px;background:#0d0d0d;color:#e9e4da;font:500 .82rem/1.35 Inter,system-ui,sans-serif}' +
      '#evp .evb{flex:none;background:#d7261e;color:#fff;text-decoration:none;font-weight:600;font-size:.9rem;padding:10px 18px;border-radius:999px}' +
      '#evp .evb:hover{background:#b81e17}' +
      '#evp .evx{position:absolute;top:8px;right:8px;width:36px;height:36px;border:0;border-radius:50%;background:rgba(0,0,0,.6);color:#fff;font-size:22px;line-height:36px;cursor:pointer}' +
      '#evp .evx:focus-visible,#evp .evb:focus-visible{outline:2px solid #fff;outline-offset:2px}' +
      '@media(prefers-reduced-motion:reduce){#evp,#evp .evk{transition:none}}';
    document.head.appendChild(css);

    var d = document.createElement('div');
    d.id = 'evp';
    d.setAttribute('role', 'dialog');
    d.setAttribute('aria-modal', 'true');
    d.setAttribute('aria-label', EV.baslik);
    d.innerHTML =
      '<div class="evk">' +
        '<button type="button" class="evx" aria-label="Kapat">&times;</button>' +
        '<a class="evg" href="' + EV.url + '" target="_blank" rel="noopener">' +
          '<picture><source srcset="' + EV.img + '.webp" type="image/webp">' +
          '<img src="' + EV.img + '.jpg" width="' + EV.w + '" height="' + EV.h + '" alt="' + EV.alt + '"></picture></a>' +
        '<div class="eva"><span>' + EV.bilgi + '</span>' +
        '<a class="evb" href="' + EV.url + '" target="_blank" rel="noopener">' + EV.buton + '</a></div>' +
      '</div>';
    document.body.appendChild(d);

    var once = document.activeElement, x = d.querySelector('.evx');
    function kapat(kalici) {
      try { localStorage.setItem(K, kalici ? 'tamam' : String(Date.now() + 3 * 864e5)); } catch (e) {}
      d.classList.remove('on');
      document.removeEventListener('keydown', tus);
      setTimeout(function () { d.remove(); css.remove(); }, 250);
      if (once && once.focus) once.focus();
    }
    function tus(e) {
      if (e.key === 'Escape') { olay('kapat'); kapat(false); }
      if (e.key === 'Tab') {
        var f = d.querySelectorAll('button,a'), i = f[0], s = f[f.length - 1];
        if (e.shiftKey && document.activeElement === i) { e.preventDefault(); s.focus(); }
        else if (!e.shiftKey && document.activeElement === s) { e.preventDefault(); i.focus(); }
      }
    }
    x.addEventListener('click', function () { olay('kapat'); kapat(false); });
    d.addEventListener('click', function (e) { if (e.target === d) { olay('kapat'); kapat(false); } });
    d.querySelectorAll('a').forEach(function (a) { a.addEventListener('click', function () { olay('bilet'); kapat(true); }); });
    document.addEventListener('keydown', tus);
    requestAnimationFrame(function () { d.classList.add('on'); x.focus(); });
    olay('goster');
  }

  function kaydir() {
    var h = document.documentElement.scrollHeight - innerHeight;
    if (h > 0 && scrollY / h > 0.35) ac();
  }
  window.addEventListener('scroll', kaydir, { passive: true });
  setTimeout(ac, 6000);
})();
