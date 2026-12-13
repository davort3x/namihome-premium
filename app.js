/* ==========================================================================
   Nami Home — Luxury Gallery Interactive Engine
   Handles: Ceremonial once-per-session preloader, smart floating header,
   interactive 100vh hero slideshow (with 01/04 indicators), gentle scroll
   reveals, museum Lightbox with Prev/Next arrows & counter, room tabs,
   mobile drawer, Calendly modal, and direct project brief form.
   ========================================================================== */

(function () {
  'use strict';

  const isHu = document.documentElement.lang === 'hu';

  // 0. Ceremonial Preloader (once per session, fast 750ms reveal)
  const preloader = document.getElementById('preloader');
  if (preloader) {
    const seen = (() => { try { return sessionStorage.getItem('nami_pre'); } catch (_) { return null; } })();
    if (seen) {
      preloader.classList.add('is-done');
    } else {
      window.setTimeout(() => {
        preloader.classList.add('is-done');
        try { sessionStorage.setItem('nami_pre', '1'); } catch (_) {}
      }, 750);
    }
  }

  // 1. Smart Floating Header (transparent over 100vh hero, frosted obsidian on scroll)
  const header = document.getElementById('siteHeader');
  let lastY = 0;
  if (header && !header.classList.contains('is-solid')) {
    const onScroll = () => {
      const y = window.scrollY || 0;
      header.classList.toggle('is-scrolled', y > 40);
      if (y > 260 && y > lastY + 8) header.classList.add('is-hidden');
      else if (y < lastY - 8 || y < 120) header.classList.remove('is-hidden');
      lastY = y;
    };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  // 2. Interactive 100vh Cinematic Hero Slideshow with 01/04 Controls
  const slides = Array.from(document.querySelectorAll('.hero-slide'));
  const dots = Array.from(document.querySelectorAll('.hero-dot'));
  const cornerLabel = document.getElementById('heroSlideLabel');
  const heroCount = document.getElementById('heroCount');
  if (slides.length > 1) {
    let idx = 0;
    let timer = null;
    const goTo = (next) => {
      slides[idx].classList.remove('is-active');
      if (dots[idx]) dots[idx].classList.remove('is-active');
      idx = (next + slides.length) % slides.length;
      slides[idx].classList.add('is-active');
      if (dots[idx]) dots[idx].classList.add('is-active');
      if (cornerLabel && slides[idx].dataset.slideTitle) {
        cornerLabel.textContent = slides[idx].dataset.slideTitle;
      }
      if (heroCount) {
        heroCount.textContent = `0${idx + 1} / 0${slides.length}`;
      }
    };
    const resetTimer = () => {
      if (timer) clearInterval(timer);
      timer = setInterval(() => goTo(idx + 1), 4000);
    };
    dots.forEach((d, i) => d.addEventListener('click', () => { goTo(i); resetTimer(); }));
    resetTimer();
  }

  // 3. Gentle Scroll Reveals (content always remains in DOM for SEO/AI crawlers)
  const reveals = document.querySelectorAll('.reveal');
  if (reveals.length && 'IntersectionObserver' in window) {
    document.documentElement.classList.add('js-ready');
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        if (e.isIntersecting) {
          e.target.classList.add('is-in');
          io.unobserve(e.target);
        }
      });
    }, { threshold: 0.08, rootMargin: '0px 0px -40px 0px' });
    reveals.forEach((el) => io.observe(el));
  }

  // 4. Mobile Drawer
  const menuBtn = document.getElementById('menuBtn');
  const drawer = document.getElementById('mobileDrawer');
  const drawerClose = document.getElementById('drawerClose');
  const setDrawer = (open) => {
    if (!drawer) return;
    drawer.classList.toggle('is-open', open);
    if (menuBtn) menuBtn.setAttribute('aria-expanded', String(open));
    document.body.style.overflow = open ? 'hidden' : '';
  };
  if (menuBtn) menuBtn.addEventListener('click', () => setDrawer(true));
  if (drawerClose) drawerClose.addEventListener('click', () => setDrawer(false));
  if (drawer) drawer.querySelectorAll('a, button[data-open-booking]').forEach((el) => el.addEventListener('click', () => setDrawer(false)));

  // 5. Modals & Museum Lightbox with Keyboard Prev/Next + Counter
  const bookingModal = document.getElementById('bookingModal');
  const lightboxModal = document.getElementById('lightboxModal');
  const lightboxImg = document.getElementById('lightboxImg');
  const lightboxCap = document.getElementById('lightboxCap');
  const lightboxCounter = document.getElementById('lightboxCounter');
  const lbPrev = document.getElementById('lbPrev');
  const lbNext = document.getElementById('lbNext');

  let lbItems = [];
  let lbIdx = 0;

  function showLightboxAt(i) {
    if (!lbItems.length || !lightboxImg) return;
    lbIdx = (i + lbItems.length) % lbItems.length;
    const item = lbItems[lbIdx];
    lightboxImg.src = item.getAttribute('data-lightbox') || '';
    lightboxImg.alt = item.getAttribute('data-caption') || '';
    if (lightboxCap) lightboxCap.textContent = item.getAttribute('data-caption') || '';
    if (lightboxCounter) lightboxCounter.textContent = `${lbIdx + 1} / ${lbItems.length}`;
  }

  function closeModals() {
    [bookingModal, lightboxModal].forEach((m) => m && m.classList.remove('is-open'));
    document.body.style.overflow = '';
  }

  document.querySelectorAll('[data-open-booking]').forEach((b) => b.addEventListener('click', () => {
    if (!bookingModal) return;
    bookingModal.classList.add('is-open');
    document.body.style.overflow = 'hidden';
  }));
  document.querySelectorAll('[data-close-modal]').forEach((b) => b.addEventListener('click', closeModals));
  [bookingModal, lightboxModal].forEach((m) => m && m.addEventListener('click', (e) => { if (e.target === m) closeModals(); }));

  if (lbPrev) lbPrev.addEventListener('click', (e) => { e.stopPropagation(); showLightboxAt(lbIdx - 1); });
  if (lbNext) lbNext.addEventListener('click', (e) => { e.stopPropagation(); showLightboxAt(lbIdx + 1); });

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') closeModals();
    if (lightboxModal && lightboxModal.classList.contains('is-open')) {
      if (e.key === 'ArrowLeft') showLightboxAt(lbIdx - 1);
      if (e.key === 'ArrowRight') showLightboxAt(lbIdx + 1);
    }
  });

  document.querySelectorAll('[data-lightbox]').forEach((el) => {
    const open = () => {
      if (!lightboxModal) return;
      const panel = el.closest('[data-room-panel]');
      lbItems = Array.from((panel || document).querySelectorAll('[data-lightbox]')).filter((n) => !n.closest('[hidden]'));
      const start = Math.max(0, lbItems.indexOf(el));
      showLightboxAt(start);
      lightboxModal.classList.add('is-open');
      document.body.style.overflow = 'hidden';
    };
    el.addEventListener('click', open);
    el.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(); } });
  });

  // 6. Room Gallery Tabs (/projects/ & /hu/projektek/)
  const roomTabs = document.querySelectorAll('[data-room-tab]');
  const roomPanels = document.querySelectorAll('[data-room-panel]');
  roomTabs.forEach((tab) => tab.addEventListener('click', () => {
    const key = tab.getAttribute('data-room-tab');
    roomTabs.forEach((t) => {
      const on = t === tab;
      t.classList.toggle('is-active', on);
      t.setAttribute('aria-pressed', String(on));
    });
    roomPanels.forEach((p) => { p.hidden = p.getAttribute('data-room-panel') !== key; });
  }));

  // 7. Contact Brief & SketchUp Course Waitlist Forms
  const form = document.getElementById('briefForm');
  const fb = document.getElementById('briefFeedback');
  if (form && fb) {
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      const esc = (s) => String(s).replace(/</g, '&lt;').replace(/>/g, '&gt;');
      const isCourseForm = !!document.getElementById('bfName');
      const target = isHu ? 'info@namihome.hu' : 'info@namihome.design';
      const endpoint = (form.dataset.endpoint || '').trim();

      if (isCourseForm) {
        const name = (document.getElementById('bfName').value || '').trim();
        const email = (document.getElementById('bfEmail').value || '').trim();
        const level = (document.getElementById('bfMsg').value || '').trim() || '—';
        if (!name || !email.includes('@')) {
          fb.textContent = isHu
            ? 'Kérjük, add meg a neved és egy érvényes e-mail címet.'
            : 'Please enter your name and a valid email address.';
          fb.style.display = 'block';
          return;
        }
        if (endpoint) {
          try {
            const res = await fetch(endpoint, {
              method: 'POST',
              headers: { 'Accept': 'application/json', 'Content-Type': 'application/json' },
              body: JSON.stringify({ form: 'SketchUp Course Waitlist', lang: isHu ? 'hu' : 'en', name, email, level })
            });
            if (res.ok) {
              fb.innerHTML = isHu
                ? `<strong>Köszönjük, ${esc(name)}!</strong> Felkerültél a SketchUp kurzus előjegyzési listájára (${esc(email)}).`
                : `<strong>Thank you, ${esc(name)}!</strong> You are on the SketchUp course waitlist (${esc(email)}).`;
              fb.style.display = 'block';
              form.reset();
              return;
            }
          } catch (_) {}
        }
        const subject = encodeURIComponent(`SketchUp Kurzus Előjegyzés — ${name}`);
        const body = encodeURIComponent(`Név: ${name}\nE-mail: ${email}\nSzint / Cél: ${level}\nOldal: ${window.location.href}`);
        fb.innerHTML = isHu
          ? `<strong>Köszönjük, ${esc(name)}!</strong> Az előjegyzésed elkészült (${esc(email)}). Kattints ide a végleges elküldéshez: <a href="mailto:${target}?subject=${subject}&body=${body}" style="text-decoration:underline; color:#b5987a; font-weight:500;">Előjegyzés elküldése (${target}) →</a>`
          : `<strong>Thank you, ${esc(name)}!</strong> Your waitlist request is ready (${esc(email)}). Click to send directly: <a href="mailto:${target}?subject=${subject}&body=${body}" style="text-decoration:underline; color:#b5987a; font-weight:500;">Send Waitlist Email (${target}) →</a>`;
        fb.style.display = 'block';
        return;
      }

      const name = (document.getElementById('fName').value || '').trim();
      const email = (document.getElementById('fEmail').value || '').trim();
      const loc = (document.getElementById('fLoc').value || '').trim();
      const area = (document.getElementById('fArea').value || '').trim() || '—';
      const scope = document.getElementById('fScope').value;
      const notes = (document.getElementById('fNotes').value || '').trim() || '—';
      if (!name || !email.includes('@') || !loc) {
        fb.textContent = isHu
          ? 'Kérjük, add meg a neved, egy érvényes e-mail címet és a projekt helyszínét.'
          : 'Please enter your name, a valid email address, and project location.';
        fb.style.display = 'block';
        return;
      }
      if (endpoint) {
        try {
          const res = await fetch(endpoint, {
            method: 'POST',
            headers: { 'Accept': 'application/json', 'Content-Type': 'application/json' },
            body: JSON.stringify({ form: 'Project Brief', lang: isHu ? 'hu' : 'en', name, email, location: loc, area, scope, notes })
          });
          if (res.ok) {
            fb.innerHTML = isHu
              ? `<strong>Köszönjük, ${esc(name)}!</strong> Megkeresésedet megkaptuk (${esc(loc)}).`
              : `<strong>Thank you, ${esc(name)}!</strong> Your project brief (${esc(loc)}) has been received.`;
            fb.style.display = 'block';
            form.reset();
            return;
          }
        } catch (_) {}
      }
      const subject = encodeURIComponent(`Nami Home — ${loc} (${name})`);
      const body = encodeURIComponent(`Name: ${name}\nEmail: ${email}\nLocation: ${loc}\nArea: ${area}\nScope: ${scope}\n\nNotes:\n${notes}`);
      fb.innerHTML = isHu
        ? `<strong>Köszönjük, ${esc(name)}!</strong> Megkeresésed készen áll (${esc(loc)}). <a href="mailto:${target}?subject=${subject}&body=${body}" style="text-decoration:underline;">Küldés e-mailben →</a>`
        : `<strong>Thank you, ${esc(name)}.</strong> Your brief for ${esc(loc)} is ready. <a href="mailto:${target}?subject=${subject}&body=${body}" style="text-decoration:underline;">Send via email →</a>`;
      fb.style.display = 'block';
    });
  }
})();
