(function(){
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function(s){ return document.querySelector(s); };
  var $$ = function(s){ return Array.prototype.slice.call(document.querySelectorAll(s)); };

  /* Suchwort-Abgleich: Büro-Seiten nennen die Leistung so, wie gesucht wurde (utm_term aus der Anzeige).
     Nur feste Wörter, nie das Suchwort selbst einsetzen. */
  try{
    var t = (new URLSearchParams(location.search).get('utm_term') || '').toLowerCase(), wort = '';
    if (/gewerbe/.test(t)) wort = 'Gewerbereinigung';
    else if (/unterhalt/.test(t)) wort = 'Unterhaltsreinigung';
    else if (/geb(ä|ae)ude/.test(t)) wort = 'Gebäudereinigung';
    if (wort) $$('[data-kw]').forEach(function(el){ el.textContent = wort; });
  }catch(e){}

  /* Kopf und mobile Leiste */
  var kopf = $('#kopf'), mob = $('#leiste-mobil'), anfrage = $('#anfrage');
  function scroll(){
    var y = window.scrollY;
    kopf.classList.toggle('s', y > 30);
    var r = anfrage.getBoundingClientRect();
    var imFormular = r.top < window.innerHeight && r.bottom > 0;
    mob.classList.toggle('an', y > 420 && !imFormular);
  }
  window.addEventListener('scroll', scroll, {passive:true});
  scroll();

  /* FAQ */
  $$('.fq-btn').forEach(function(btn){
    btn.addEventListener('click', function(){
      var box = btn.closest('.fq'), open = !box.classList.contains('open');
      box.classList.toggle('open', open);
      btn.setAttribute('aria-expanded', open);
    });
  });

  /* Einblenden */
  if(!('IntersectionObserver' in window) || reduce){
    $$('.rv').forEach(function(el){ el.classList.add('in'); });
  } else {
    var io = new IntersectionObserver(function(entries){
      entries.forEach(function(en){ if(en.isIntersecting){ en.target.classList.add('in'); io.unobserve(en.target); } });
    }, {threshold:.1});
    $$('.rv').forEach(function(el){ io.observe(el); });
  }
})();

/* Formular: Prüfung und Versand (Web3Forms wie auf der Startseite) */
(function(){
  var form = document.getElementById('form'), btn = document.getElementById('f-btn'), box = document.getElementById('f-msg-box');
  /* Suchwort und Anzeige aus dem Final-URL-Suffix (utm_term, utm_campaign/utm_content) in die Anfrage,
     damit jede Anfrage-Mail zeigt, über welches Keyword sie kam. Nur aus der aufgerufenen Adresse, nichts gespeichert. */
  try{
    var q = new URLSearchParams(location.search), kurz = function(x){ return (x || '').slice(0, 80); };
    document.getElementById('f-suchwort').value = kurz(q.get('utm_term'));
    document.getElementById('f-anzeige').value = kurz([q.get('utm_campaign'), q.get('utm_content')].filter(Boolean).join(' / '));
  }catch(e){}
  var fb = document.getElementById('f-bild'); if (fb) fb.value = window.LP_BILD || '';
  var rules = [
    {id:'f-name', err:'e-name', test:function(v){ return v.length >= 2; }, msg:'Bitte geben Sie Ihren Namen an.'},
    {id:'f-firma', err:'e-firma', test:function(v){ return v.length >= 2; }, msg:'Bitte geben Sie Ihre Firma, Praxis oder Hausverwaltung an.'},
    {id:'f-tel', err:'e-tel', test:function(v){ return /^[+()\d\s\/.-]{6,}$/.test(v) && v.replace(/\D/g,'').length >= 6; }, msg:'Bitte geben Sie eine gültige Telefonnummer an.'},
    {id:'f-mail', err:'e-mail', test:function(v){ return v === '' || /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v); }, msg:'Bitte prüfen Sie Ihre E-Mail-Adresse.'}
  ];
  function check(r){
    var el = document.getElementById(r.id), ok = r.test(el.value.trim());
    el.setAttribute('aria-invalid', ok ? 'false' : 'true');
    document.getElementById(r.err).textContent = ok ? '' : r.msg;
    return ok;
  }
  rules.forEach(function(r){
    var el = document.getElementById(r.id);
    el.addEventListener('blur', function(){ if(el.value.trim() !== '' || el.getAttribute('aria-invalid') === 'true') check(r); });
    el.addEventListener('input', function(){ if(el.getAttribute('aria-invalid') === 'true') check(r); });
  });
  function show(kind, html){ box.className = 'fmsg ' + kind; box.innerHTML = html; box.hidden = false; box.focus(); }

  form.addEventListener('submit', async function(e){
    e.preventDefault();
    box.hidden = true;
    var firstBad = null;
    rules.forEach(function(r){ if(!check(r) && !firstBad) firstBad = document.getElementById(r.id); });
    if(firstBad){ firstBad.focus(); return; }
    var label = btn.innerHTML;
    btn.disabled = true; btn.textContent = 'Wird gesendet ...';
    try{
      var fd = new FormData(form);
      fd.append('access_key', LP.key);
      var res = await fetch('https://api.web3forms.com/submit', {method:'POST', body:fd, headers:{'Accept':'application/json'}});
      var data = await res.json();
      if(!data.success) throw new Error(data.message || 'Fehler');
      if (window.ccZaehle) window.ccZaehle('Formular', {formular: 'ads-lp', objektart: LP.leistung, variante: LP.seite});
      form.querySelectorAll('input:not([type=hidden]):not([type=checkbox]), textarea').forEach(function(el){ el.value = ''; el.removeAttribute('aria-invalid'); });
      show('ok', '<strong>Vielen Dank, Ihre Anfrage ist bei uns eingegangen.</strong><br>Wir melden uns innerhalb von 24 Stunden an Werktagen bei Ihnen.');
    }catch(err){
      show('bad', 'Das Senden hat leider nicht geklappt. Bitte rufen Sie uns an unter <a href="tel:' + LP.telLink + '">' + LP.tel + '</a> oder schreiben Sie an <a href="mailto:' + LP.mail + '">' + LP.mail + '</a>.');
    }finally{
      btn.disabled = false; btn.innerHTML = label;
    }
  });
})();

/* Bildtest: Seite und gezeigtes Bild an jedes Ereignis hängen (statistik.js lädt per defer nach diesem Skript) */
document.addEventListener('DOMContentLoaded', function(){
  var orig = window.ccZaehle;
  if (!orig || orig._lp) return;
  window.ccZaehle = function(name, daten, beimVerlassen){
    var d = {}; for (var k in (daten || {})) d[k] = daten[k];
    if (!d.variante) d.variante = LP.seite;
    d.bild = window.LP_BILD || '';
    return orig(name, d, beimVerlassen);
  };
  window.ccZaehle._lp = true;
});
