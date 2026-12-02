// file: site/assets/js/site.js — Cơ Điện REAL (Real M&E) · bản 3
(() => {
  const d = document, root = d.documentElement;
  const $ = (s, c = d) => c.querySelector(s), $$ = (s, c = d) => [...c.querySelectorAll(s)];
  root.classList.add('js');
  const hdr = $('.hdr'), burger = $('.burger');
  const MAIL = 'dienmayreal.hvac@gmail.com';
  const calm = matchMedia('(prefers-reduced-motion:reduce)').matches;
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));

  /* cuộn mượt có quán tính; thiếu thư viện hoặc người dùng giảm chuyển động thì cuộn thường */
  const lenis = (!calm && window.Lenis) ? new window.Lenis({ lerp: 0.11, wheelMultiplier: 1 }) : null;
  if (lenis) { const raf = t => { lenis.raf(t); requestAnimationFrame(raf); }; requestAnimationFrame(raf); }
  const jump = (t, now) => lenis ? lenis.scrollTo(t, { offset: typeof t === 'number' ? 0 : -100, immediate: !!now }) : (typeof t === 'number' ? scrollTo({ top: t, behavior: 'instant' }) : t.scrollIntoView());

  let last = 0, current = location.pathname, lifeEl, pars = [], draws = [], hsList = [];

  function frame() {
    const y = scrollY, vh = innerHeight;
    hdr.classList.toggle('is-hidden', y > last && y > 360 && !root.classList.contains('nav-open'));
    last = y;
    if (lifeEl) {
      const r = lifeEl.getBoundingClientRect();
      const p = clamp(innerWidth < 900 ? (vh * 0.75 - r.top) / r.height : (vh * 0.86 - r.top) / (vh * 0.5));
      lifeEl.style.setProperty('--prog', p.toFixed(3));
      const li = $$('li', lifeEl), n = innerWidth < 900 ? li.length - 1 : li.length;
      li.forEach((el, i) => el.classList.toggle('is-lit', p > 0.02 && p >= (i / n) * 0.98));
    }
    if (!calm) {
      /* các lớp trôi lệch tốc độ */
      pars.forEach(el => {
        const r = el.parentNode.getBoundingClientRect ? el.closest('svg,section').getBoundingClientRect() : null;
        if (!r || r.bottom < -200 || r.top > vh + 200) return;
        el.style.transform = `translate3d(0,${((r.top + r.height / 2 - vh / 2) * +el.dataset.par).toFixed(1)}px,0)`;
      });
      /* nét vẽ theo cuộn */
      draws.forEach(svg => {
        const r = svg.getBoundingClientRect(); if (r.bottom < 0 || r.top > vh) return;
        const p = clamp((vh * 0.92 - r.top) / (vh * 0.62));
        $$('[data-d]', svg).forEach(el => { const a = +el.dataset.d, q = clamp((p - a) / (1 - a - 0.02)); el.style.strokeDashoffset = (1 - q).toFixed(3); el.style.opacity = el.tagName === 'circle' ? q : 1; });
      });
    }
    /* dải công trình ghim lại và trượt ngang */
    hsList.forEach(sec => {
      const track = $('.hs__track', sec), bar = $('.hs__bar', sec);
      if (innerWidth <= 900 || calm) { track.style.transform = ''; return; }
      const r = sec.getBoundingClientRect(), p = clamp(-r.top / (r.height - vh));
      track.style.transform = `translate3d(${(-p * Math.max(0, track.scrollWidth - innerWidth)).toFixed(1)}px,0,0)`;
      bar && bar.style.setProperty('--p', p.toFixed(3));
    });
  }
  let tick = false;
  const onScroll = () => { if (!tick) { tick = true; requestAnimationFrame(() => { tick = false; frame(); }); } };
  addEventListener('scroll', onScroll, { passive: true });
  addEventListener('resize', onScroll, { passive: true });

  /* menu */
  const closeSubs = () => $$('.nav button').forEach(b => b.setAttribute('aria-expanded', 'false'));
  const closeNav = () => { root.classList.remove('nav-open'); burger.setAttribute('aria-expanded', 'false'); closeSubs(); lenis && lenis.start(); };
  burger.addEventListener('click', () => { const o = root.classList.toggle('nav-open'); burger.setAttribute('aria-expanded', String(o)); lenis && (o ? lenis.stop() : lenis.start()); });
  $$('.nav button').forEach(b => b.addEventListener('click', () => { const open = b.getAttribute('aria-expanded') === 'true'; closeSubs(); b.setAttribute('aria-expanded', String(!open)); }));
  d.addEventListener('click', e => { if (!e.target.closest('.nav')) closeSubs(); });
  d.addEventListener('keydown', e => { if (e.key === 'Escape') closeNav(); });
  const fileOf = href => (href.split('#')[0].split('?')[0].split('/').pop() || 'index.html');
  const markCurrent = file => $$('.nav a').forEach(a => {
    const on = fileOf(a.getAttribute('href')) === file;
    on ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current');
    const top = a.closest('.sub') && a.closest('.nav>li').querySelector('button');
    if (top && on) top.classList.add('is-here');
  });

  /* form: kiểm tra rồi đưa nội dung ra; bản xem thử không gửi đi đâu */
  function initForm(form) {
    const out = $('.result', form.parentNode), pre = $('pre', out);
    const rules = {
      name: v => v.trim().length >= 2 || 'Vui lòng nhập họ tên để chúng tôi biết cách xưng hô.',
      phone: v => /^[0-9+().\s-]{9,16}$/.test(v.trim()) || 'Số điện thoại chưa đúng. Hãy nhập 9 đến 11 chữ số, ví dụ 0789 757 979.',
      email: v => !v.trim() || /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v.trim()) || 'Email chưa đúng định dạng, ví dụ ten@congty.vn. Có thể để trống.'
    };
    const check = el => {
      const res = rules[el.name] ? rules[el.name](el.value) : true, err = $('#' + el.id + '-err', form);
      el.setAttribute('aria-invalid', String(res !== true)); if (err) err.textContent = res === true ? '' : res;
      return res === true;
    };
    $$('input,textarea', form).forEach(el => el.addEventListener('blur', () => { if (el.hasAttribute('aria-invalid')) check(el); }));
    form.addEventListener('submit', e => {
      e.preventDefault();
      const bad = ['name', 'phone', 'email'].map(n => form.elements[n]).filter(el => el && !check(el));
      if (bad.length) { bad[0].focus(); return; }
      const f = form.elements, sys = $$('input[name=sys]:checked', form).map(i => i.value).join(', ') || 'Chưa chọn';
      const text = ['YÊU CẦU TƯ VẤN CƠ ĐIỆN MEPF', '', 'Loại công trình: ' + f.kind.value, 'Hệ cần làm: ' + sys, 'Họ tên: ' + f.name.value.trim(), 'Điện thoại: ' + f.phone.value.trim(), 'Email: ' + (f.email.value.trim() || 'Không có'), '', 'Mô tả: ' + (f.note.value.trim() || 'Chưa có')].join('\n');
      pre.textContent = text;
      $('.js-mail', out).href = 'mailto:' + MAIL + '?subject=' + encodeURIComponent('Yêu cầu tư vấn cơ điện MEPF') + '&body=' + encodeURIComponent(text);
      out.hidden = false; out.focus();
    });
    $('.js-copy', out).addEventListener('click', async ev => {
      const b = ev.currentTarget;
      try { await navigator.clipboard.writeText(pre.textContent); b.textContent = 'Đã sao chép'; }
      catch { b.textContent = 'Không sao chép được, hãy bôi chọn nội dung ở trên'; }
    });
  }

  /* chạy lúc tải trang và sau mỗi lần chuyển trang trong site */
  let io;
  function init() {
    const main = $('#main');
    io && io.disconnect();
    io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
    $$('[data-r=wipe]').forEach(el => { if (!el.firstElementChild || !el.firstElementChild.classList.contains('w')) { const w = d.createElement('span'); w.className = 'w'; w.append(...el.childNodes); el.append(w); } });
    $$('[data-r]').forEach(el => io.observe(el));
    lifeEl = $('.life', main); pars = $$('[data-par]', main); draws = $$('svg[data-draw]', main); hsList = $$('.hs', main);
    if (!calm) draws.forEach(svg => $$('[data-d]', svg).forEach(el => { el.style.strokeDasharray = 1; el.style.strokeDashoffset = 1; }));
    $$('form.js-rfq', main).forEach(initForm);
    markCurrent(fileOf(current));
    lenis && lenis.resize();
    frame();
  }

  /* chuyển trang không tải lại; lỗi thì quay về liên kết thường */
  const sameSite = a => a.origin === location.origin && /\.html$/.test(a.pathname) && !a.target && !a.hasAttribute('download');
  async function go(url, push = true) {
    const main = $('#main');
    try {
      const res = await fetch(url.pathname, { credentials: 'same-origin' });
      if (!res.ok) throw 0;
      const doc = new DOMParser().parseFromString(await res.text(), 'text/html'), next = $('#main', doc);
      if (!next) throw 0;
      const swap = () => {
        main.replaceWith(next); d.title = doc.title;
        if (push) { try { history.pushState({}, '', url.href); } catch { /* khung bị giới hạn */ } }
        closeNav(); $$('.nav .is-here').forEach(b => b.classList.remove('is-here'));
        current = url.pathname; init();
        const t = url.hash && d.getElementById(url.hash.slice(1));
        t ? jump(t, true) : jump(0, true);
        hdr.classList.remove('is-hidden');
      };
      d.startViewTransition ? d.startViewTransition(swap) : swap();
    } catch { location.href = url.href; }
  }
  d.addEventListener('click', e => {
    const a = e.target.closest('a[href]');
    if (!a || e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    const raw = a.getAttribute('href');
    if (raw.startsWith('#')) { const t = d.getElementById(raw.slice(1)); if (t) { e.preventDefault(); closeNav(); jump(t); } return; }
    if (location.protocol === 'file:' || !sameSite(a)) return;
    const url = new URL(a.href);
    e.preventDefault();
    const here = fileOf(url.pathname) === fileOf(current), t = url.hash && d.getElementById(url.hash.slice(1));
    if (here && t) { closeNav(); jump(t); return; }
    if (here && !url.hash) { closeNav(); jump(0); return; }
    go(url);
  });
  if (location.protocol !== 'file:') addEventListener('popstate', () => go(new URL(location.href), false));

  init();
  if (location.hash) { const t = d.getElementById(location.hash.slice(1)); t && setTimeout(() => jump(t, true), 60); }
})();
