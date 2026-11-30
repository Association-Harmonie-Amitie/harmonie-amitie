/* Mesure d'audience anonyme, sans cookie ni stockage local (GoatCounter).
   匿名访问统计：不使用 Cookie，不在浏览器中保存任何数据。
   Counts, without any personal data: clicks on booking (rendez-vous) / form / e-mail / copy / newsletter / language links,
   outbound links, QR-code campaigns (?utm_campaign=...), pages read to the end, missing pages (404).
   Event names: <type>/<detail>/<page language>. Read them in GoatCounter > Paths (events are marked). */
(function () {
  var L = (document.documentElement.lang || 'fr').slice(0, 2);
  var P = location.pathname;
  var PAGE = (/actions/.test(P) ? 'actions' : /gouvernance/.test(P) ? 'gouvernance' : /mentions-legales/.test(P) ? 'mentions-legales' : 'accueil');
  var pending = [];
  function ev(path) {
    var g = window.goatcounter;
    if (window.GC_DEBUG) console.log('[stats] ' + path);
    if (g && g.count) g.count({path: path, title: path, event: true});
    else pending.push(path);
  }
  window.addEventListener('load', function () { var q = pending; pending = []; q.forEach(ev); });

  // 1. clicks (one listener for the whole page)
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a,button');
    if (!a) return;
    var h = a.getAttribute('href') || '';
    if (a.matches('button.copy')) return ev((a.dataset.copyFrom ? 'copie-modele' : 'copie-email') + '/' + L);
    if (a.classList.contains('sub-open')) return ev('abonnement-fenetre/' + L);
    if (/^mailto:/i.test(h)) return ev('email/' + h.slice(7).split('@')[0] + '/' + L);
    if (a.closest('.langs') && a.getAttribute('hreflang')) return ev('langue/' + L + '-vers-' + a.getAttribute('hreflang').slice(0, 2));
    if (a.dataset.gc && /^rdv|^rendez-vous/.test(a.dataset.gc) || /bookings|calendly\.com|cal\.com|zcal\.co|doodle\.com/i.test(h)) return ev('rendez-vous/' + (a.dataset.gc || 'reservation') + '/' + L);
    if (/forms\.(cloud\.)?microsoft|forms\.office|forms\.gle/i.test(h)) return ev('formulaire/' + (a.dataset.gc || 'autre') + '/' + L);
    if (/^https?:/i.test(h) && a.host && a.host !== location.host) return ev('sortie/' + a.host.replace(/^www\./, ''));
  }, true);

  // 2. QR codes and campaign links: ?utm_campaign=... (or ?campaign=...)
  try {
    var q = new URLSearchParams(location.search), c = q.get('utm_campaign') || q.get('campaign');
    if (c) ev('campagne/' + c.replace(/[^\w.-]/g, '').slice(0, 40) + '/' + L + '/' + PAGE);
  } catch (err) {}

  // 3. missing page: which address was asked for
  if (document.documentElement.dataset.notfound !== undefined) ev('page-introuvable' + P.slice(0, 80));

  // 4. page read to the end: footer reached after the visitor has scrolled
  var done = false;
  function onScroll() {
    if (done) return;
    var f = document.querySelector('footer');
    if (!f) return;
    if (f.getBoundingClientRect().top < innerHeight) { done = true; window.removeEventListener('scroll', onScroll); ev('lu-jusqu-au-bout/' + PAGE + '/' + L); }
  }
  window.addEventListener('scroll', onScroll, {passive: true});
})();
