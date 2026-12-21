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

  // 0. Ceremonial Architectural Double-Door Preloader (Nami Emblem Parts Left & Right)
  const preloader = document.getElementById('preloader');
  let preloaderOpenReady = Promise.resolve();
  if (preloader) {
    const navEntry = performance.getEntriesByType && performance.getEntriesByType('navigation')[0];
    const isBackForward = navEntry && navEntry.type === 'back_forward';
    const isReload = navEntry && navEntry.type === 'reload';
    const isInternalNav = !isReload && document.referrer && document.referrer.indexOf(window.location.origin) === 0;
    const rm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (isBackForward || isInternalNav || rm) {
      preloader.classList.add('is-done');
    } else {
      preloaderOpenReady = new Promise((resolve) => {
        let opened = false;
        const openNow = () => {
          if (opened) return;
          opened = true;
          window.clearTimeout(timer);
          ['pointerdown', 'wheel', 'keydown'].forEach((ev) => window.removeEventListener(ev, openNow));
          preloader.classList.add('is-opening');
          resolve();
          window.setTimeout(() => {
            preloader.classList.add('is-done');
          }, 1120);
        };
        const timer = window.setTimeout(openNow, 600);
        ['pointerdown', 'wheel', 'keydown'].forEach((ev) => window.addEventListener(ev, openNow, { passive: true, once: true }));
      });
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

  // 2. Interactive 100vh SketchUp Lines -> Clay -> Render 3D Orbit Hero Slideshow
  const slides = Array.from(document.querySelectorAll('.hero-slide'));
  const dots = Array.from(document.querySelectorAll('.hero-dot'));
  const cornerLabel = document.getElementById('heroSlideLabel');
  const heroCount = document.getElementById('heroCount');
  const heroSection = document.querySelector('.hero-cinema--drafting');
  const draftGrid = document.querySelector('.hero-draft-grid');

  if (slides.length > 1) {
    const reducedMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    const ANIM_MS = 5200;
    const HOLD_MS = 2400;
    let idx = 0;
    let progress = 0;
    let holdElapsed = 0;
    let lastTs = null;
    let timer = null;

    const clamp01 = (v) => Math.max(0, Math.min(1, v));
    const easeOut = (t) => 1 - Math.pow(1 - clamp01(t), 3);
    const easeInOut = (t) => { t = clamp01(t); return t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2; };

    const slideData = slides.map((slide) => ({
      el: slide,
      stage: slide.querySelector('.hero-slide__stage'),
      clay: slide.querySelector('.hero-layer--clay'),
      finalEl: slide.querySelector('.hero-layer--final'),
      sketch: slide.querySelector('.hero-layer--sketch'),
      shell: Array.from(slide.querySelectorAll('.g-shell *')),
      arch: Array.from(slide.querySelectorAll('.g-arch *')),
      detail: Array.from(slide.querySelectorAll('.g-detail *')),
      dims: Array.from(slide.querySelectorAll('.g-dims *')),
      labels: slide.querySelector('.cad-labels'),
    }));

    const setGroupOffset = (els, p) => {
      const off = (1 - easeOut(p)).toFixed(4);
      for (let i = 0; i < els.length; i++) els[i].style.strokeDashoffset = off;
    };

    const applyState = (d, p) => {
      if (!d.sketch || !d.finalEl) return;
      setGroupOffset(d.shell,  p / 0.22);
      setGroupOffset(d.arch,   (p - 0.12) / 0.24);
      setGroupOffset(d.detail, (p - 0.24) / 0.24);
      setGroupOffset(d.dims,   (p - 0.30) / 0.20);

      const sketchOut = 1 - easeInOut((p - 0.64) / 0.30);
      d.sketch.style.opacity = sketchOut.toFixed(3);
      if (d.labels) d.labels.style.opacity = (easeInOut((p - 0.34) / 0.14) * sketchOut).toFixed(3);

      const clayIn = easeInOut((p - 0.44) / 0.24);
      const clayOut = 1 - easeInOut((p - 0.72) / 0.26);
      if (d.clay) d.clay.style.opacity = (clayIn * 0.85 * Math.max(0.2, clayOut)).toFixed(3);

      const finalIn = easeInOut((p - 0.60) / 0.36);
      d.finalEl.style.opacity = finalIn.toFixed(3);

      if (draftGrid) draftGrid.style.opacity = (0.55 * (1 - finalIn)).toFixed(3);
    };

    let leaveTimer = null;
    const goTo = (next) => {
      const prevIdx = idx;
      const nextIdx = (next + slides.length) % slides.length;
      if (prevIdx === nextIdx) return;

      slides.forEach((s) => s.classList.remove('is-leaving'));
      slides[prevIdx].classList.remove('is-active');
      slides[prevIdx].classList.add('is-leaving');
      if (dots[prevIdx]) dots[prevIdx].classList.remove('is-active');

      idx = nextIdx;
      slides[idx].classList.add('is-active');
      if (dots[idx]) dots[idx].classList.add('is-active');
      if (cornerLabel && slides[idx].dataset.slideTitle) {
        cornerLabel.textContent = slides[idx].dataset.slideTitle;
      }
      if (heroCount) {
        heroCount.textContent = `0${idx + 1} / 0${slides.length}`;
      }
      if (leaveTimer) clearTimeout(leaveTimer);
      leaveTimer = setTimeout(() => {
        slides[prevIdx].classList.remove('is-leaving');
      }, 1450);

      if (heroSection && !reducedMotion) {
        const d = slideData[idx];
        if (d.stage) {
          d.stage.style.animation = 'none';
          void d.stage.offsetWidth;
          d.stage.style.animation = '';
        }
        progress = 0;
        holdElapsed = 0;
        lastTs = null;
        applyState(d, 0);
      }
    };

    dots.forEach((d, i) => d.addEventListener('click', () => {
      goTo(i);
      if (!heroSection || reducedMotion) {
        if (timer) clearInterval(timer);
        timer = setInterval(() => goTo(idx + 1), 4000);
      }
    }));

    if (heroSection && !reducedMotion) {
      const decodeImg = (img) => {
        if (!img || typeof img.decode !== 'function') return Promise.resolve();
        return img.decode().catch(() => {});
      };
      const startLoop = () => {
        // Restart Slide 1 camera cleanly right as animation begins (post-decode)
        const s0 = slideData[0];
        if (s0.stage) {
          s0.stage.style.animation = 'none';
          void s0.stage.offsetWidth;
          s0.stage.style.animation = '';
        }
        applyState(s0, 0);
        // Pre-decode slides 2-4 quietly in background so transitions never hitch
        slideData.slice(1).forEach((d) => {
          decodeImg(d.finalEl);
          decodeImg(d.clay);
        });
        const tick = (ts) => {
          if (document.hidden) {
            lastTs = null;
            requestAnimationFrame(tick);
            return;
          }
          if (lastTs === null) lastTs = ts;
          const dt = Math.min(34, ts - lastTs);
          lastTs = ts;
          if (progress < 1) {
            progress = clamp01(progress + dt / ANIM_MS);
            applyState(slideData[idx], progress);
          } else {
            holdElapsed += dt;
            if (holdElapsed >= HOLD_MS) goTo(idx + 1);
          }
          requestAnimationFrame(tick);
        };
        requestAnimationFrame(tick);
      };

      applyState(slideData[0], 0);
      const firstReady = Promise.all([
        preloaderOpenReady,
        Promise.race([
          Promise.all([decodeImg(slideData[0].finalEl), decodeImg(slideData[0].clay)]),
          new Promise((r) => setTimeout(r, 450))
        ])
      ]);
      firstReady.then(startLoop);
    } else {
      timer = setInterval(() => goTo(idx + 1), 4000);
    }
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

  // 7. Contact Project Brief Form (Formspree primary + optional Web3Forms/custom webhook, strict 8s timeout)
  const NAMI_WEB3FORMS_KEY = (window.NAMI_WEB3FORMS_KEY || '').trim();
  const DEFAULT_FORM_ENDPOINT = (window.NAMI_FORM_ENDPOINT || '').trim() || 'https://formspree.io/f/xgaykzla';

  async function submitFormPayload(customEndpoint, payload, timeoutMs = 8000, web3Key = '') {
    const activeWeb3Key = (web3Key || NAMI_WEB3FORMS_KEY || '').trim();
    const useWeb3 = !customEndpoint && !!activeWeb3Key;
    const url = customEndpoint || (useWeb3 ? 'https://api.web3forms.com/submit' : DEFAULT_FORM_ENDPOINT);
    const isFormspree = /formspree\.io/i.test(url);
    const bodyObj = useWeb3
      ? Object.assign({ access_key: activeWeb3Key, from_name: payload.from_name || 'Nami Home Website', replyto: payload.email || '', botcheck: false }, payload)
      : Object.assign({}, payload);
    if (useWeb3) {
      if (bodyObj._subject && !bodyObj.subject) bodyObj.subject = bodyObj._subject;
      delete bodyObj._subject;
      delete bodyObj._cc;
      delete bodyObj._template;
      delete bodyObj._captcha;
    } else if (isFormspree) {
      delete bodyObj._cc;
      delete bodyObj._template;
      delete bodyObj._captcha;
    }
    const ctrl = typeof AbortController !== 'undefined' ? new AbortController() : null;
    const timer = ctrl ? setTimeout(() => ctrl.abort(), timeoutMs) : null;
    try {
      const res = await fetch(url, {
        method: 'POST',
        headers: { 'Accept': 'application/json', 'Content-Type': 'application/json' },
        body: JSON.stringify(bodyObj),
        signal: ctrl ? ctrl.signal : undefined
      });
      if (timer) clearTimeout(timer);
      let data = null;
      try { data = await res.json(); } catch (_) {}
      if (!res.ok) return { ok: false, status: res.status, data };
      if (data && (data.success === false || data.success === 'false' || data.ok === false)) {
        return { ok: false, message: data.message || '', data };
      }
      return { ok: true, data };
    } catch (err) {
      if (timer) clearTimeout(timer);
      return { ok: false, aborted: err && err.name === 'AbortError' };
    }
  }

  const form = document.getElementById('briefForm');
  const fb = document.getElementById('briefFeedback');
  if (form && fb) {
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      const honeypot = form.querySelector('input[name="_gotcha"]');
      if (honeypot && honeypot.value) { form.reset(); return; }
      const esc = (s) => String(s).replace(/</g, '&lt;').replace(/>/g, '&gt;');
      const target = isHu ? 'info@namihome.hu' : 'info@namihome.design';
      const customEndpoint = (form.dataset.endpoint || '').trim();
      const submitBtn = form.querySelector('button[type="submit"]');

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

      const prevLabel = submitBtn ? submitBtn.textContent : '';
      if (submitBtn) {
        submitBtn.disabled = true;
        submitBtn.textContent = isHu ? 'Küldés...' : 'Sending...';
      }

      const result = await submitFormPayload(customEndpoint, {
        name,
        email,
        location: loc,
        area,
        scope,
        message: notes,
        lang: isHu ? 'HU' : 'EN',
        page: window.location.href,
        _subject: `Nami Home Megkeresés — ${loc} (${name})`
      }, 8000);

      if (submitBtn) {
        submitBtn.disabled = false;
        submitBtn.textContent = prevLabel;
      }

      if (result.ok) {
        window.namiTrack('contact_submit', { scope, location: loc });
        fb.innerHTML = isHu
          ? `<strong>Köszönjük, ${esc(name)}!</strong> Megkeresésedet megkaptuk (${esc(loc)}) — 24 órán belül válaszolunk. Sürgős esetben írj közvetlenül <a href="https://wa.me/36702329444" target="_blank" rel="noopener noreferrer" style="text-decoration:underline;">WhatsApp-on (+36 70 232 9444)</a>.`
          : `<strong>Thank you, ${esc(name)}!</strong> Your brief for ${esc(loc)} has been received—we reply within 24 hours. For urgent inquiries, message us directly on <a href="https://wa.me/36702329444" target="_blank" rel="noopener noreferrer" style="text-decoration:underline;">WhatsApp (+36 70 232 9444)</a>.`;
        fb.style.display = 'block';
        form.reset();
        return;
      }

      const plainSummary = `Nami Home — ${loc} (${name})\nEmail: ${email}\nArea: ${area}\nScope: ${scope}\nNotes: ${notes}`;
      const subject = encodeURIComponent(`Nami Home — ${loc} (${name})`);
      const body = encodeURIComponent(plainSummary);
      const waLink = `https://wa.me/36702329444?text=${encodeURIComponent(plainSummary)}`;
      fb.innerHTML = isHu
        ? `<strong>Köszönjük, ${esc(name)}!</strong> Az automatikus űrlapküldő szerver most lassan válaszolt, de adataid megmaradtak — küldd el egy kattintással:<br/><span style="display:inline-flex; flex-wrap:wrap; gap:0.85rem; margin-top:0.6rem;"><a href="${waLink}" target="_blank" rel="noopener noreferrer" style="text-decoration:underline; font-weight:500;">Küldés WhatsApp-on (+36 70 232 9444) →</a> <a href="mailto:${target}?subject=${subject}&body=${body}" style="text-decoration:underline; font-weight:500;">Küldés e-mailben →</a></span>`
        : `<strong>Thank you, ${esc(name)}.</strong> Our mail relay took longer than expected, but your brief is ready—send it in one click:<br/><span style="display:inline-flex; flex-wrap:wrap; gap:0.85rem; margin-top:0.6rem;"><a href="${waLink}" target="_blank" rel="noopener noreferrer" style="text-decoration:underline; font-weight:500;">Send via WhatsApp (+36 70 232 9444) →</a> <a href="mailto:${target}?subject=${subject}&body=${body}" style="text-decoration:underline; font-weight:500;">Send via email →</a></span>`;
      fb.style.display = 'block';
    });
  }

  // 8. GDPR Cookie Consent + GA4 Consent Mode v2 (G-CKWW4WPLB7) + Meta Pixel (1130404743321892)
  const NAMI_GA4_ID = window.NAMI_GA4_ID || 'G-CKWW4WPLB7';
  const NAMI_META_PIXEL_ID = window.NAMI_META_PIXEL_ID || '1130404743321892';
  let analyticsLoaded = false;

  function initAnalytics() {
    if (analyticsLoaded) return;
    analyticsLoaded = true;
    window.dataLayer = window.dataLayer || [];
    if (typeof window.gtag !== 'function') {
      window.gtag = function () { window.dataLayer.push(arguments); };
    }
    // Grant Consent Mode v2 for GA4 G-CKWW4WPLB7 (already loaded in <head>)
    window.gtag('consent', 'update', {
      ad_storage: 'granted',
      ad_user_data: 'granted',
      ad_personalization: 'granted',
      analytics_storage: 'granted'
    });
    // Meta Pixel (strictly consent-first)
    if (NAMI_META_PIXEL_ID && !/^0+$/.test(NAMI_META_PIXEL_ID)) {
      !(function (f, b, e, v, n, t, s) {
        if (f.fbq) return;
        n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); };
        if (!f._fbq) f._fbq = n; n.push = n; n.loaded = true; n.version = '2.0'; n.queue = [];
        t = b.createElement(e); t.async = true; t.src = v;
        s = b.getElementsByTagName(e)[0]; s.parentNode.insertBefore(t, s);
      })(window, document, 'script', 'https://connect.facebook.net/en_US/fbevents.js');
      window.fbq('init', NAMI_META_PIXEL_ID);
      window.fbq('track', 'PageView');
    }
  }

  window.namiTrack = function (eventName, params) {
    const p = Object.assign({ page: window.location.pathname, lang: isHu ? 'hu' : 'en' }, params || {});
    const consent = (() => { try { return localStorage.getItem('nami_cookie_consent'); } catch (_) { return null; } })();
    if (consent !== 'granted') return;
    if (Array.isArray(window.dataLayer)) {
      window.dataLayer.push(Object.assign({ event: eventName }, p));
    }
    if (typeof window.gtag === 'function') window.gtag('event', eventName, p);
    if (typeof window.fbq === 'function') {
      if (eventName === 'waitlist_submit' || eventName === 'contact_submit') window.fbq('track', 'Lead', p);
      window.fbq('trackCustom', eventName, p);
    }
  };

  function showCookieBanner() {
    if (document.getElementById('cookieBanner')) return;
    const basePrefix = window.location.pathname.startsWith('/namihome-premium/') ? '/namihome-premium' : '';
    const privacyUrl = `${basePrefix}${isHu ? '/hu/adatkezeles/' : '/privacy/'}`;
    const bar = document.createElement('div');
    bar.id = 'cookieBanner';
    bar.className = 'cookie-bar no-print';
    bar.setAttribute('role', 'dialog');
    bar.setAttribute('aria-label', isHu ? 'Süti beállítások' : 'Cookie preferences');
    bar.innerHTML = isHu
      ? `<p class="cookie-bar__text">A weboldal opcionális analitikai sütiket használ (Google Analytics, Meta Pixel), csak hozzájárulásoddal. <a href="${privacyUrl}" style="color:#b5987a; text-decoration:underline; text-underline-offset:3px;">Adatkezelési tájékoztató</a></p>
         <div class="cookie-bar__actions">
           <button type="button" id="ckReject" class="btn btn--outline-white btn--sm" style="padding:0.55rem 0.95rem; font-size:0.64rem;">Csak szükségesek</button>
           <button type="button" id="ckAccept" class="btn btn--sand btn--sm" style="padding:0.55rem 1.05rem; font-size:0.64rem;">Elfogadom</button>
         </div>`
      : `<p class="cookie-bar__text">We use optional analytics cookies (Google Analytics, Meta Pixel) strictly with your consent. <a href="${privacyUrl}" style="color:#b5987a; text-decoration:underline; text-underline-offset:3px;">Privacy Policy</a></p>
         <div class="cookie-bar__actions">
           <button type="button" id="ckReject" class="btn btn--outline-white btn--sm" style="padding:0.55rem 0.95rem; font-size:0.64rem;">Essential Only</button>
           <button type="button" id="ckAccept" class="btn btn--sand btn--sm" style="padding:0.55rem 1.05rem; font-size:0.64rem;">Accept</button>
         </div>`;
    document.body.appendChild(bar);
    document.getElementById('ckAccept').addEventListener('click', () => {
      try { localStorage.setItem('nami_cookie_consent', 'granted'); } catch (_) {}
      bar.remove();
      initAnalytics();
    });
    document.getElementById('ckReject').addEventListener('click', () => {
      try { localStorage.setItem('nami_cookie_consent', 'denied'); } catch (_) {}
      bar.remove();
    });
  }

  // Show GDPR Cookie Banner only when a real analytics ID is configured (skip inside partner iframes)
  const hasRealAnalytics =
    (NAMI_GA4_ID && !NAMI_GA4_ID.includes('XXXX')) ||
    (NAMI_META_PIXEL_ID && !/^0+$/.test(NAMI_META_PIXEL_ID));
  const inIframe = (() => { try { return window.self !== window.top; } catch (_) { return true; } })();
  const savedConsent = (() => { try { return localStorage.getItem('nami_cookie_consent'); } catch (_) { return null; } })();
  if (hasRealAnalytics) {
    if (savedConsent === 'granted') {
      initAnalytics();
    } else if (!savedConsent && !inIframe) {
      showCookieBanner();
    }
  }

  // Allow resetting cookie consent from /privacy/ or /hu/adatkezeles/
  const resetCkBtn = document.getElementById('resetCookieConsentBtn');
  if (resetCkBtn) {
    resetCkBtn.addEventListener('click', () => {
      try { localStorage.removeItem('nami_cookie_consent'); } catch (_) {}
      showCookieBanner();
    });
  }

  // Declarative event tracking for course_cta_click & pdf_download
  document.addEventListener('click', (e) => {
    const el = e.target.closest('[data-track]');
    if (!el) return;
    const evt = el.getAttribute('data-track');
    const label = el.getAttribute('data-track-label') || el.getAttribute('href') || '';
    window.namiTrack(evt, { label });
  });

  // 9. /hu/kurzus/ Interactive Workflow & Time-Saver Simulator (2–15 projects/year)
  const wfRange = document.getElementById('wfProjRange');
  if (wfRange) {
    const updateWf = () => {
      const proj = Math.max(2, Math.min(15, parseInt(wfRange.value, 10) || 6));
      const hours = proj * 18;
      const days = Math.max(1, Math.round(hours / 8));
      const projEl = document.getElementById('wfProjVal');
      const hrsEl = document.getElementById('wfHoursVal');
      const daysEl = document.getElementById('wfDaysVal');
      if (projEl) projEl.textContent = `${proj} projekt`;
      if (hrsEl) hrsEl.textContent = `${hours.toLocaleString('hu-HU')} óra`;
      if (daysEl) daysEl.textContent = `~${days} munkanap`;
    };
    wfRange.addEventListener('input', updateWf);
    wfRange.addEventListener('change', updateWf);
    updateWf();
  }

  // 10. /hu/kurzus/ VIP Waitlist Form + Instant 10-Page PDF Gyorspuska Unlock
  const kwForm = document.getElementById('kurzusWaitlistForm');
  if (kwForm) {
    const pills = Array.from(kwForm.querySelectorAll('.interest-pill'));
    const syncPills = () => {
      pills.forEach((lbl) => {
        const inp = lbl.querySelector('input[type="radio"]');
        lbl.classList.toggle('is-selected', !!(inp && inp.checked));
      });
    };
    pills.forEach((lbl) => lbl.addEventListener('change', syncPills));
    syncPills();

    // Workshop button shortcut pre-selects workshop option & scrolls to form
    const wsBtn = document.getElementById('selectWorkshopBtn');
    if (wsBtn) {
      wsBtn.addEventListener('click', () => {
        const wsRadio = kwForm.querySelector('input[value="workshop"]');
        if (wsRadio) { wsRadio.checked = true; syncPills(); }
      });
    }

    kwForm.addEventListener('submit', async (e) => {
      e.preventDefault();
      const name = (document.getElementById('kwName').value || '').trim();
      const email = (document.getElementById('kwEmail').value || '').trim();
      const gdpr = document.getElementById('kwGdpr').checked;
      const chosen = kwForm.querySelector('input[name="kwInterest"]:checked');
      const interest = chosen ? chosen.value : 'ipad_vr';
      const errBox = document.getElementById('kwError');

      if (!name || !email.includes('@')) {
        errBox.textContent = 'Kérjük, add meg a keresztneved és egy érvényes e-mail címet.';
        errBox.hidden = false;
        return;
      }
      if (!gdpr) {
        errBox.textContent = 'A jelentkezéshez és a Gyorspuska letöltéséhez fogadd el az adatkezelési tájékoztatót (GDPR).';
        errBox.hidden = false;
        return;
      }
      errBox.hidden = true;

      const botcheck = kwForm.querySelector('input[name="botcheck"]');
      if (botcheck && botcheck.checked) return;

      const customEndpoint = (kwForm.dataset.endpoint || '').trim();
      const courseWeb3Key = (kwForm.dataset.web3formsKey || 'e6355201-d24e-452b-b5c8-c8104d4d19c3').trim();
      const utm = new URLSearchParams(window.location.search);
      const payload = {
        from_name: 'Nami Home Kurzus',
        form: 'HU Kurzus VIP Waitlist',
        name,
        email,
        interest,
        utm_source: utm.get('utm_source') || 'direct',
        utm_medium: utm.get('utm_medium') || 'organic',
        subject: `Nami Home Kurzus VIP Előjegyzés — ${name} (${interest})`
      };

      // Unlock instant Thank You screen + PDF download immediately without blocking the user
      window.namiTrack('waitlist_submit', { interest, utm_source: payload.utm_source, utm_medium: payload.utm_medium });
      const successCard = document.getElementById('kwSuccessCard');
      const nameSpan = document.getElementById('kwSuccessName');
      if (nameSpan) nameSpan.textContent = name;
      kwForm.hidden = true;
      if (successCard) {
        successCard.hidden = false;
        successCard.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
      }

      // Send lead to Web3Forms (250/mo free, separate from studio Formspree quota)
      submitFormPayload(customEndpoint, payload, 10000, courseWeb3Key).catch(() => {});
    });
  }
})();

;(() => {
  const footer = document.querySelector('footer.site-footer');
  if (!footer || footer.querySelector('a[href^="https://tett.digital/"]')) return;
  const hu = document.documentElement.lang.startsWith('hu');
  const credit = document.createElement('div');
  credit.className = 'wrap';
  credit.style.cssText = 'font-size:13px;text-align:center;letter-spacing:.02em';
  const link = document.createElement('a');
  link.href = hu ? 'https://tett.digital/' : 'https://tett.digital/en/';
  link.target = '_blank';
  link.rel = 'noopener noreferrer';
  link.style.cssText = 'color:inherit;display:inline-block;padding:12px 0;text-decoration:underline;text-underline-offset:3px';
  link.textContent = 'TETT.digital';
  credit.append(hu ? 'Webdesign és fejlesztés ' : 'Website by ', link);
  footer.append(credit);
})();
;(()=>{function pulse(){for(const a of document.querySelectorAll('a[href^="https://tett.digital/"]')){if(!/^https:\/\/tett\.digital\/(en\/)?$/.test(a.href)||!a.textContent.includes('TETT.digital')||a.querySelector('.tett-pulse'))continue;const w=document.createTreeWalker(a,4);let n;while(n=w.nextNode()){let i=n.data.indexOf('TETT.digital');if(i<0&&n.data!=='.')continue;const dot=document.createElement('span');dot.className='tett-pulse';dot.textContent='.';dot.style.cssText='display:inline-block;position:relative;color:transparent;width:.28em;line-height:inherit;vertical-align:baseline;text-shadow:none';const bead=document.createElement('span');bead.style.cssText='position:absolute;left:50%;top:50%;margin:-.1em 0 0 -.1em;transform:translateY(.24em);width:.2em;height:.2em;border-radius:50%;background:#c8ac86;pointer-events:none';dot.append(bead);const part=i<0?n:n.splitText(i+4);part.splitText(1);part.replaceWith(dot);const motion=matchMedia('(prefers-reduced-motion: reduce)');let fx,visible=false;function update(){fx?.cancel();fx=null;if(!visible||motion.matches||!bead.animate)return;fx=bead.animate([{boxShadow:'0 0 0 0 #c8ac8600',scale:1},{boxShadow:'0 0 .36em .1em #c8ac8688',scale:1.26},{boxShadow:'0 0 0 0 #c8ac8600',scale:1}],{duration:3600,iterations:Infinity,easing:'ease-in-out'})}motion.addEventListener?.('change',update);if('IntersectionObserver' in window)new IntersectionObserver(([e])=>{visible=e.isIntersecting;update()}).observe(a);for(const event of ['mouseenter','focus','mouseleave','blur'])a.addEventListener(event,()=>{bead.style.filter=a.matches(':hover,:focus-visible')?'drop-shadow(0 0 .18em #c8ac86)':''});break}}}if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',pulse,{once:true});else pulse()})();

/* Lazy-load 3D WebGL2 Nami particles only when scrolled near below-the-fold sections */
;(() => {
  const targets = document.querySelectorAll('canvas[data-nami-particles]');
  if (!targets.length) return;
  let loaded = false;
  const loadParticles = () => {
    if (loaded) return;
    loaded = true;
    const appScript = document.querySelector('script[src*="app.min.js"]');
    const src = appScript
      ? appScript.getAttribute('src').replace(/app\.min\.js.*/, 'nami-particles.min.js?v=1')
      : '/nami-particles.min.js?v=1';
    const s = document.createElement('script');
    s.src = src;
    s.async = true;
    document.body.appendChild(s);
  };
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries) => {
      if (entries.some((e) => e.isIntersecting)) {
        io.disconnect();
        loadParticles();
      }
    }, { rootMargin: '320px' });
    targets.forEach((el) => io.observe(el));
  } else {
    window.addEventListener('load', loadParticles, { once: true });
  }
})();

