// Shared script for every page: mobile menu + footer year.
(function () {
  var btn = document.querySelector('.menu-btn');
  if (btn) {
    btn.addEventListener('click', function () {
      var open = document.body.classList.toggle('menu-open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    document.querySelectorAll('.nav a').forEach(function (a) {
      a.addEventListener('click', function () { document.body.classList.remove('menu-open'); });
    });
  }
  var yr = document.getElementById('yr');
  if (yr) yr.textContent = new Date().getFullYear();
})();
// soft shadow under the header once the page scrolls
(function () {
  var h = document.querySelector('.site-header');
  if (!h) return;
  var f = function () { h.classList.toggle('scrolled', window.scrollY > 8); };
  window.addEventListener('scroll', f, { passive: true }); f();
})();
// Articles page: topic buttons + 12 per page (all articles stay in the page for search engines)
(function () {
  var list = document.querySelector('.art-rows');
  if (!list) return;
  var rows = [].slice.call(list.querySelectorAll('.art-row'));
  var chips = [].slice.call(document.querySelectorAll('.chip'));
  var pager = document.querySelector('.pager');
  var PER = 12;
  var q = new URLSearchParams(location.search);
  var topic = q.get('topic') || 'all';
  var page = Math.max(1, parseInt(q.get('page') || '1', 10));
  var match = rows.filter(function (r) { return topic === 'all' || r.dataset.topic === topic; });
  var pages = Math.max(1, Math.ceil(match.length / PER));
  if (page > pages) page = pages;
  rows.forEach(function (r) { r.hidden = true; });
  match.slice((page - 1) * PER, page * PER).forEach(function (r) { r.hidden = false; });
  chips.forEach(function (c) { c.classList.toggle('on', c.dataset.topic === topic); });
  function link(p) { var s = new URLSearchParams(); if (topic !== 'all') s.set('topic', topic); if (p > 1) s.set('page', p); var t = s.toString(); return t ? '?' + t : './'; }
  var html = '';
  if (page > 1) html += '<a href="' + link(page - 1) + '">\u2190 Newer</a>';
  html += '<span>Page ' + page + ' of ' + pages + '</span>';
  if (page < pages) html += '<a href="' + link(page + 1) + '">Older \u2192</a>';
  pager.innerHTML = html; pager.hidden = false;
})();

// Click-to-play YouTube: swap the thumbnail for the player only when someone clicks
document.querySelectorAll('.vid-play').forEach(function (b) {
  b.addEventListener('click', function () {
    if (b.dataset.src) {
      var v = document.createElement('video');
      v.src = b.dataset.src; v.controls = true; v.autoplay = true; v.playsInline = true;
      v.setAttribute('aria-label', b.getAttribute('aria-label').replace('Play video: ', ''));
      b.replaceWith(v); v.play && v.play().catch(function(){});
      return;
    }
    var f = document.createElement('iframe');
    f.src = 'https://www.youtube-nocookie.com/embed/' + b.dataset.yt + '?autoplay=1&rel=0';
    f.title = b.getAttribute('aria-label').replace('Play video: ', '');
    f.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture';
    f.allowFullscreen = true;
    b.replaceWith(f);
  });
});

// Newsletter signup: box at the bottom of every page + a small pop-up, both post to Phil's Google Sheet
(function () {
  var KEY_DONE = 'pf_signed_up', KEY_SHUT = 'pf_pop_closed';
  function store(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  function read(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }

  document.querySelectorAll('.signup-form').forEach(function (f) {
    f.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var msg = f.querySelector('.signup-msg'), btn = f.querySelector('button');
      var email = f.email.value.trim();
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) { msg.textContent = 'Please check the email address.'; return; }
      var body = new URLSearchParams();
      body.set('email', email);
      body.set('website', f.website ? f.website.value : '');
      body.set('source', (f.dataset.source || 'box') + ' ' + location.pathname);
      btn.disabled = true; msg.textContent = 'Signing you up…';
      fetch(f.action, { method: 'POST', mode: 'no-cors', body: body })
        .then(function () {
          f.classList.add('done');
          msg.textContent = 'Thank you! You’re on the list.';
          store(KEY_DONE, '1');
          var pop = document.getElementById('signup-pop');
          if (pop && !pop.hidden && pop.contains(f)) setTimeout(function () { pop.classList.remove('show'); setTimeout(function () { pop.hidden = true; }, 300); }, 2500);
        })
        .catch(function () { btn.disabled = false; msg.textContent = 'Sorry, that didn’t go through. Please try again.'; });
    });
  });

  // pop-up: once, after 25 seconds or halfway down a page; not for people who signed up or closed it in the last 60 days
  var pop = document.getElementById('signup-pop');
  if (!pop) return;
  var shut = parseInt(read(KEY_SHUT) || '0', 10);
  if (read(KEY_DONE) || (Date.now() - shut) < 60 * 864e5) return;
  if (/\/(contact|privacy)\//.test(location.pathname)) return;
  var shown = false;
  function show() {
    if (shown) return; shown = true;
    var box = document.getElementById('signup');
    if (box && box.getBoundingClientRect().top < window.innerHeight) return; // bottom box already in view
    pop.hidden = false; requestAnimationFrame(function () { pop.classList.add('show'); });
  }
  function close() { pop.classList.remove('show'); store(KEY_SHUT, String(Date.now())); setTimeout(function () { pop.hidden = true; }, 300); }
  pop.querySelector('.pop-x').addEventListener('click', close);
  document.addEventListener('mousedown', function (e) { if (!pop.hidden && pop.classList.contains('show') && !pop.contains(e.target)) { e.preventDefault(); close(); } }, true);
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !pop.hidden) close(); });
  setTimeout(show, 25000);
  window.addEventListener('scroll', function () {
    var h = document.documentElement;
    if ((h.scrollTop + window.innerHeight) / h.scrollHeight > 0.5) show();
  }, { passive: true });
})();

// Home hero: line the bottom social icon (Instagram) up with "See the book"
(function () {
  var bar = document.querySelector('.social-hero'), link = document.querySelector('.hero .arrow-link');
  if (!bar || !link) return;
  function align() {
    if (getComputedStyle(bar).display === 'none') return;
    bar.style.top = '';
    var icons = bar.querySelectorAll('a'), last = icons[icons.length - 1];
    var a = last.getBoundingClientRect(), b = link.getBoundingClientRect();
    var shift = (b.top + b.height / 2) - (a.top + a.height / 2);
    bar.style.top = (bar.offsetTop + shift) + 'px';
  }
  window.addEventListener('load', align);
  window.addEventListener('resize', align);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(align);
  align();
})();

// Book Phil form (Speaking page): posts to the same Google script as the signup, marked kind=booking
(function () {
  var f = document.querySelector('.book-form');
  if (!f) return;
  f.addEventListener('submit', function (ev) {
    ev.preventDefault();
    var msg = f.querySelector('.book-msg'), btn = f.querySelector('button');
    if (!f.elements.name.value.trim()) { msg.textContent = 'Please add your name.'; f.elements.name.focus(); return; }
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(f.elements.email.value.trim())) { msg.textContent = 'Please check the email address.'; f.elements.email.focus(); return; }
    var body = new URLSearchParams(new FormData(f));
    body.set('kind', 'booking');
    btn.disabled = true; msg.textContent = 'Sending…';
    fetch(f.action, { method: 'POST', mode: 'no-cors', body: body })
      .then(function () { f.classList.add('done'); msg.textContent = 'Thank you! Phil will be in touch soon.'; })
      .catch(function () { btn.disabled = false; msg.textContent = 'Sorry, that didn’t go through. Please try again, or email info@ebooleant.com.'; });
  });
})();
