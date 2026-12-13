/* ==========================================================================
   Nami Studio Spec — Architectural Material Estimator Engine
   Features:
   - Live Dynamic SVG Laying-Pattern Schematic
   - Multi-Currency (HUF Ft / EUR € / USD $) + Metric / Imperial (m² / ft²)
   - Dedicated SEO Tab Auto-Init (data-default-tab="tile|floor|wp")
   - Nami Studio PRO Student Mode (Access Code Unlock, White-Label Studio Logo
     & Contact in PDF Dossier, Expanded Trade Chemistry Ledger, Persistent BOM)
   - Multi-Brand Distributor Co-Brand Mode & Iframe Embed Generator
   ========================================================================== */

(function () {
  'use strict';

  const LANG = document.documentElement.lang === 'hu' ? 'hu' : 'en';
  const M2FT = 10.76391, MFT = 3.28084, KGLB = 2.20462;
  const CURRENCIES = {
    HUF: { sym: 'Ft', rateFromEur: 400, suffix: true },
    EUR: { sym: '€',  rateFromEur: 1,   suffix: false },
    USD: { sym: '$',  rateFromEur: 1.08, suffix: false }
  };
  const VALID_PRO_CODES = ['NAMI-PRO', 'SKETCHUP-2026', 'LUCA-STUDIO', 'NAMI2026'];
  const $ = (id) => document.getElementById(id);

  const T = LANG === 'hu' ? {
    tileDisc: 'Burkolat & Kő', floorDisc: 'Padló', wpDisc: 'Tapéta',
    boxes: 'doboz', packs: 'csomag', rolls: 'tekercs', pcs: 'db', strips: 'sáv',
    len: 'Hosszúság', wid: 'Szélesség', ded: 'Levonás', doors: 'Ajtók', wallW: 'Fal hossza', ceilH: 'Belmagasság', openW: 'Ajtó / Ablak',
    netArea: 'Nettó felület', grossArea: 'Bruttó felület', estPcs: 'Becsült lapszám', adh: 'Flex ragasztó (S1)', grout: 'Fugázó',
    skirting: 'Szegélyléc (+10%)', msGlue: 'Padlóragasztó (MS)', underlay: 'Alátétfólia (úsztatott)',
    match: 'Mintaillesztés', dropH: 'Sáv vágási magasság', dropsRoll: 'Sáv / tekercs', paste: 'Tapétaragasztó', pasteU: 'csomag',
    proPrimer: 'PRO · Mélyalapozó', proWaterproof: 'PRO · Folyékony fólia (2 réteg)', proLevel: 'PRO · Aljzatkiegyenlítő (3 mm)',
    proWallPrimer: 'PRO · Tapéta alapozó',
    emptyBom: 'Még nincs hozzáadott helyiség. Kattints a „+ Hozzáadás” vagy a „200 m² Minta” gombra.',
    copied: 'Beágyazási kód vágólapra másolva.', copyHint: 'Másold ki a jobb oldali iframe kódot.',
    defTileRoom: 'Szülői fürdőszoba', defFloorRoom: 'Nappali & étkező', defWpRoom: 'Hálószoba díszfal',
    cutLoss: 'vágási ráhagyás', bags: 'zsák', buckets: 'vödör',
    proUnlocked: 'Nami Studio PRO aktív — saját logós PDF és teljes építési kémia feloldva.',
    proInvalid: 'Érvénytelen kód. Próbáld a kurzus kódodat (pl. SKETCHUP-2026 vagy NAMI-PRO).',
    proBtnActive: 'PRO AKTÍV', proBtnLocked: 'PRO (Kurzus)',
    tipTile: 'Vond le a nem burkolandó fix felületeket — pl. kád (~1,4 m²), zuhanytálca (~0,8 m²), konyhasziget alapterülete vagy falon ajtó/ablak nyílás. Teljes felületnél hagyd 0-n.',
    tipFloor: 'Az ajtók NEM a parketta m²-ét csökkentik, hanem a szegélyléc (fm) hosszából vonnak le kb. 0,9 m-t ajtónként — így pontosan annyi szegélylécet rendelsz, amennyi kell.',
    tipWp: 'A tapétázandó falakon lévő ajtók és ablakok együttes szélessége méterben — levonjuk a falhosszból, hogy ne vegyél felesleges sávokat.'
  } : {
    tileDisc: 'Tile & Stone', floorDisc: 'Floors', wpDisc: 'Wallpaper',
    boxes: 'boxes', packs: 'packs', rolls: 'rolls', pcs: 'pcs', strips: 'strips',
    len: 'Length', wid: 'Width', ded: 'Deductions', doors: 'Doorways', wallW: 'Wall Width', ceilH: 'Ceiling Height', openW: 'Doors / Windows',
    netArea: 'Net Surface Area', grossArea: 'Gross Area', estPcs: 'Estimated Tile Count', adh: 'Flex Adhesive (S1)', grout: 'Rectified Grout',
    skirting: 'Skirting / Baseboard (+10%)', msGlue: 'MS-Polymer Adhesive', underlay: 'Acoustic Underlayment',
    match: 'Pattern Match', dropH: 'Cut Drop Height', dropsRoll: 'Drops / Roll', paste: 'Wallpaper Paste', pasteU: 'pack(s)',
    proPrimer: 'PRO · Deep Primer', proWaterproof: 'PRO · Liquid Waterproofing (2 coats)', proLevel: 'PRO · Self-Leveling (3 mm)',
    proWallPrimer: 'PRO · Wall Sizing Primer',
    emptyBom: 'Add spaces above or click “200 m² Sample” to preview a multi-brand showroom specification.',
    copied: 'Embed snippet copied to clipboard.', copyHint: 'Copy the iframe snippet on the right.',
    defTileRoom: 'Master Bathroom', defFloorRoom: 'Living & Dining', defWpRoom: 'Bedroom Feature Wall',
    cutLoss: 'cut allowance', bags: 'bags', buckets: 'buckets',
    proUnlocked: 'Nami Studio PRO active — white-label studio PDF & full site chemistry unlocked.',
    proInvalid: 'Invalid code. Try your course code (e.g. SKETCHUP-2026 or NAMI-PRO).',
    proBtnActive: 'PRO ACTIVE', proBtnLocked: 'PRO Mode',
    tipTile: 'Subtract fixed areas you will not tile—such as a bathtub (~1.4 m²), shower tray (~0.8 m²), island footprint, or wall door/window opening. Leave 0 for full wall-to-wall coverage.',
    tipFloor: 'Doorways do NOT reduce parquet m²—they subtract ~0.9 m each from your room perimeter so Skirting / Baseboard length (fm / lf) is exact.',
    tipWp: 'Combined width of doors and windows along the wallpapered walls—subtracted from total wall width so you do not over-order extra drops.'
  };

  const PATTERNS = {
    tile: [
      { id: 'straight', en: 'Straight Grid', hu: 'Hálós', waste: 10, svg: '<rect x="4" y="4" width="28" height="28" fill="none" stroke-width="1.2"/><line x1="18" y1="4" x2="18" y2="32" stroke-width="1"/><line x1="4" y1="18" x2="32" y2="18" stroke-width="1"/>' },
      { id: 'brick', en: 'Running Bond', hu: 'Félkötés', waste: 12, svg: '<rect x="4" y="4" width="28" height="28" fill="none" stroke-width="1.2"/><line x1="4" y1="13" x2="32" y2="13" stroke-width="1"/><line x1="4" y1="23" x2="32" y2="23" stroke-width="1"/><line x1="18" y1="4" x2="18" y2="13" stroke-width="1"/><line x1="11" y1="13" x2="11" y2="23" stroke-width="1"/><line x1="25" y1="13" x2="25" y2="23" stroke-width="1"/><line x1="18" y1="23" x2="18" y2="32" stroke-width="1"/>' },
      { id: 'slab', en: 'Large Slab', hu: 'Nagylap', waste: 15, svg: '<rect x="4" y="4" width="28" height="28" fill="none" stroke-width="1.2"/><line x1="18" y1="4" x2="18" y2="32" stroke-width="1"/><path d="M7 26 C11 20 14 16 17 11 M19 25 C23 19 26 14 29 9" fill="none" stroke-width="0.9" opacity="0.6"/>' },
      { id: 'herring', en: 'Herringbone', hu: 'Halszálka', waste: 18, svg: '<rect x="4" y="4" width="28" height="28" fill="none" stroke-width="1.2"/><path d="M4 18 L18 4 M12 32 L32 12 M4 10 L26 32 M18 4 L32 18" fill="none" stroke-width="1"/>' }
    ],
    floor: [
      { id: 'plank', en: 'Wide Plank', hu: 'Svédpadló', waste: 8, svg: '<rect x="4" y="4" width="28" height="28" fill="none" stroke-width="1.2"/><line x1="4" y1="11" x2="32" y2="11" stroke-width="1"/><line x1="4" y1="18" x2="32" y2="18" stroke-width="1"/><line x1="4" y1="25" x2="32" y2="25" stroke-width="1"/>' },
      { id: 'brick', en: 'Staggered', hu: 'Kötésben', waste: 10, svg: '<rect x="4" y="4" width="28" height="28" fill="none" stroke-width="1.2"/><line x1="4" y1="13" x2="32" y2="13" stroke-width="1"/><line x1="4" y1="23" x2="32" y2="23" stroke-width="1"/><line x1="15" y1="4" x2="15" y2="13" stroke-width="1"/><line x1="23" y1="13" x2="23" y2="23" stroke-width="1"/><line x1="11" y1="23" x2="11" y2="32" stroke-width="1"/>' },
      { id: 'herring', en: 'Herringbone', hu: 'Halszálka', waste: 15, svg: '<rect x="4" y="4" width="28" height="28" fill="none" stroke-width="1.2"/><path d="M6 16 L16 6 L26 16 M6 26 L16 16 L26 26 M16 6 L16 32" fill="none" stroke-width="1"/>' },
      { id: 'chevron', en: 'French Chevron', hu: 'Francia halszálka', waste: 18, svg: '<rect x="4" y="4" width="28" height="28" fill="none" stroke-width="1.2"/><line x1="18" y1="4" x2="18" y2="32" stroke-width="1"/><path d="M4 12 L18 6 L32 12 M4 20 L18 14 L32 20 M4 28 L18 22 L32 28" fill="none" stroke-width="1"/>' }
    ],
    wp: [
      { id: 'free', en: 'Free Match', hu: 'Illesztésmentes', waste: 0, svg: '<rect x="4" y="4" width="28" height="28" fill="none" stroke-width="1.2"/><line x1="13" y1="4" x2="13" y2="32" stroke-width="1"/><line x1="23" y1="4" x2="23" y2="32" stroke-width="1"/>' },
      { id: 'straight', en: 'Straight Match', hu: 'Egyenes illesztés', waste: 53, svg: '<rect x="4" y="4" width="28" height="28" fill="none" stroke-width="1.2"/><line x1="18" y1="4" x2="18" y2="32" stroke-width="1"/><circle cx="11" cy="14" r="2.2" fill="none" stroke-width="1"/><circle cx="25" cy="14" r="2.2" fill="none" stroke-width="1"/><circle cx="11" cy="24" r="2.2" fill="none" stroke-width="1"/><circle cx="25" cy="24" r="2.2" fill="none" stroke-width="1"/>' },
      { id: 'half', en: 'Half-Drop', hu: 'Eltolt illesztés', waste: 53, svg: '<rect x="4" y="4" width="28" height="28" fill="none" stroke-width="1.2"/><line x1="18" y1="4" x2="18" y2="32" stroke-width="1"/><circle cx="11" cy="12" r="2.2" fill="none" stroke-width="1"/><circle cx="25" cy="18" r="2.2" fill="none" stroke-width="1"/><circle cx="11" cy="24" r="2.2" fill="none" stroke-width="1"/>' }
    ]
  };

  const FORMATS = {
    tile: [
      { label: '30 × 60 cm', w: 30, l: 60, box: 1.44 },
      { label: '60 × 60 cm', w: 60, l: 60, box: 1.44 },
      { label: '60 × 120 cm', w: 60, l: 120, box: 1.44 },
      { label: '80 × 80 cm', w: 80, l: 80, box: 1.28 },
      { label: '120 × 120 cm', w: 120, l: 120, box: 2.88 },
      { label: '120 × 260 Slab', w: 120, l: 260, box: 3.12 },
      { label: '10 × 30 Zellige', w: 10, l: 30, box: 0.90 },
      { label: LANG === 'hu' ? '+ Egyedi méret' : '+ Custom Size', w: 45, l: 90, box: 1.44, custom: true }
    ],
    floor: [
      { label: 'French Chevron (2.16 m²)', box: 2.16 },
      { label: 'Herringbone (1.80 m²)', box: 1.80 },
      { label: 'Wide Oak Plank (2.60 m²)', box: 2.60 },
      { label: 'LVT / SPC Click (2.20 m²)', box: 2.20 }
    ],
    wp: [
      { label: 'Euro 53 cm × 10.05 m', rw: 53, rl: 10.05 },
      { label: 'Wide 70 cm × 10.05 m', rw: 70, rl: 10.05 },
      { label: 'Linen 106 cm × 10.05 m', rw: 106, rl: 10.05 }
    ]
  };

  const DEFAULT_EUR_PRICES = { tile: 95, floor: 115, wp: 140 };

  let tab = 'tile', unit = 'metric', currency = LANG === 'hu' ? 'HUF' : 'EUR';
  let activePat = 'slab', activeFmt = 2, bom = [], latest = null;
  let proActive = false, proBrandName = '', proContact = '', proLogoData = '';

  const fmt = (n, d = 2) => n.toLocaleString(LANG === 'hu' ? 'hu-HU' : 'en-US', { minimumFractionDigits: d, maximumFractionDigits: d });
  function fmtMoney(amount) {
    const c = CURRENCIES[currency] || CURRENCIES.EUR;
    const rounded = Math.round(amount).toLocaleString(LANG === 'hu' ? 'hu-HU' : 'en-US');
    return c.suffix ? `${rounded} ${c.sym}` : `${c.sym} ${rounded}`;
  }
  function defaultPriceFor(t) {
    const eur = DEFAULT_EUR_PRICES[t] || 95;
    const val = eur * CURRENCIES[currency].rateFromEur;
    const perUnit = (t !== 'wp' && unit === 'imperial') ? (val / M2FT) : val;
    return currency === 'HUF' ? Math.round(perUnit / 100) * 100 : (unit === 'imperial' && t !== 'wp' ? Number(perUnit.toFixed(2)) : Math.round(perUnit));
  }

  function loadProState() {
    try {
      proActive = localStorage.getItem('nami_pro_active') === '1';
      proBrandName = localStorage.getItem('nami_pro_studio') || '';
      proContact = localStorage.getItem('nami_pro_contact') || '';
      proLogoData = localStorage.getItem('nami_pro_logo') || '';
      const savedBom = localStorage.getItem('nami_spec_bom');
      if (savedBom) bom = JSON.parse(savedBom) || [];
    } catch (_) {}
  }

  function saveBom() {
    try { localStorage.setItem('nami_spec_bom', JSON.stringify(bom)); } catch (_) {}
  }

  function applyProUi() {
    const btn = $('proToggleBtn');
    if (btn) {
      btn.textContent = proActive ? T.proBtnActive : T.proBtnLocked;
      btn.classList.toggle('is-pro-active', proActive);
    }
    const proUnlockedBox = $('proUnlockedFields');
    const proLockBox = $('proLockFields');
    if (proUnlockedBox) proUnlockedBox.hidden = !proActive;
    if (proLockBox) proLockBox.hidden = proActive;

    const proRows = $('proExtraRows');
    if (proRows) proRows.hidden = !proActive;

    // White-label Specification Dossier letterhead
    const dosLogo = $('dosBrandLogo');
    const dosTitle = $('dosBrandTitle');
    const dosContact = $('dosBrandContact');
    if (proActive && proBrandName) {
      if (dosTitle) dosTitle.textContent = proBrandName;
      if (dosContact) { dosContact.textContent = proContact; dosContact.hidden = !proContact; }
      if (dosLogo && proLogoData) dosLogo.src = proLogoData;
    } else {
      if (dosTitle) dosTitle.textContent = 'Specification Dossier';
      if (dosContact) dosContact.hidden = true;
      if (dosLogo && dosLogo.dataset.defaultSrc) dosLogo.src = dosLogo.dataset.defaultSrc;
    }

    if ($('proStudioNameInput') && proBrandName) $('proStudioNameInput').value = proBrandName;
    if ($('proStudioContactInput') && proContact) $('proStudioContactInput').value = proContact;
  }

  function setCurrency(nextCur) {
    if (!CURRENCIES[nextCur]) return;
    const oldRate = CURRENCIES[currency].rateFromEur;
    const newRate = CURRENCIES[nextCur].rateFromEur;
    const curPrice = parseFloat($('unitPrice').value) || 0;
    if (curPrice > 0 && nextCur !== currency) {
      const converted = (curPrice / oldRate) * newRate;
      $('unitPrice').value = nextCur === 'HUF' ? Math.round(converted / 100) * 100 : (converted < 20 ? converted.toFixed(2) : Math.round(converted));
    }
    if (bom.length && nextCur !== currency) {
      bom = bom.map((r) => ({ ...r, bud: ((r.bud || 0) / oldRate) * newRate }));
      saveBom();
    }
    currency = nextCur;
    document.querySelectorAll('[data-cur]').forEach((b) => {
      const on = b.dataset.cur === currency;
      b.style.background = on ? 'rgba(181,152,122,0.2)' : 'transparent';
      b.style.color = on ? '#e7e0d4' : 'var(--light-75)';
      b.style.fontWeight = on ? '500' : '400';
    });
    const priceSymEl = $('priceCurTag');
    if (priceSymEl) priceSymEl.textContent = CURRENCIES[currency].sym;
    calc();
    drawBom();
  }

  function renderPatterns() {
    const list = PATTERNS[tab];
    const grid = $('patternGrid');
    grid.className = tab === 'wp' ? 'pat-grid pat-grid--3' : 'pat-grid';
    grid.innerHTML = list.map((p) => {
      const on = p.id === activePat;
      const pct = tab === 'wp' ? (p.id === 'free' ? '0 cm' : p.id === 'half' ? '½ offset' : '1:1') : `+${p.waste}%`;
      return `<button type="button" data-pat="${p.id}" class="pat-card${on ? ' is-active' : ''}">
        <svg width="28" height="28" viewBox="0 0 36 36">${p.svg}</svg>
        <span class="pat-card__name">${LANG === 'hu' ? p.hu : p.en}</span>
        <span class="pat-card__pct tabular">${pct}</span>
      </button>`;
    }).join('');
    grid.querySelectorAll('[data-pat]').forEach((b) => b.addEventListener('click', () => {
      activePat = b.dataset.pat;
      const item = PATTERNS[tab].find((x) => x.id === activePat);
      if (tab !== 'wp' && item) $('wasteRange').value = item.waste;
      renderPatterns();
      calc();
    }));
  }

  function renderFormats() {
    const list = FORMATS[tab];
    const wrap = $('formatChips');
    wrap.innerHTML = list.map((f, i) => `<button type="button" data-fi="${i}" class="arch-chip${f.custom ? ' arch-chip--custom' : ''}${i === activeFmt ? ' is-active' : ''}">${f.label}</button>`).join('');
    const customRow = $('customTileRow');
    const customHint = $('customSizeHint');
    const activeObj = list[activeFmt] || list[0];
    if (customRow) customRow.hidden = !(tab === 'tile' && activeObj && activeObj.custom);
    if (customHint) customHint.hidden = tab !== 'tile';

    wrap.querySelectorAll('[data-fi]').forEach((b) => b.addEventListener('click', () => {
      activeFmt = parseInt(b.dataset.fi, 10);
      const f = FORMATS[tab][activeFmt];
      if (f && f.box && !f.custom) $('packYield').value = (unit === 'imperial' ? f.box * M2FT : f.box).toFixed(2);
      renderFormats();
      if (f && f.custom && $('customTileW')) $('customTileW').focus();
      calc();
    }));
  }

  function drawBlueprint(a, b, patId) {
    const svg = $('blueprintSvg');
    const ratio = Math.max(0.55, Math.min(2.35, a / Math.max(0.5, b)));
    const maxW = 286, maxH = 132;
    let rw = maxW, rh = maxW / ratio;
    if (rh > maxH) { rh = maxH; rw = maxH * ratio; }
    const x0 = Math.round(Math.max(20, (342 - rw) / 2));
    const y0 = Math.round((198 - rh) / 2) + 8;
    const ul = unit === 'imperial' ? 'ft' : 'm';

    let patDef = '';
    if (patId === 'straight' || patId === 'slab') {
      const s = patId === 'slab' ? 40 : 24;
      patDef = `<pattern id="ap" width="${s}" height="${s * 0.65}" patternUnits="userSpaceOnUse"><path d="M ${s} 0 L 0 0 0 ${s * 0.65}" fill="none" stroke="rgba(242,236,226,0.28)" stroke-width="0.95"/></pattern>`;
    } else if (patId === 'brick' || patId === 'plank') {
      const h = patId === 'plank' ? 15 : 20, w = 40;
      patDef = `<pattern id="ap" width="${w}" height="${h * 2}" patternUnits="userSpaceOnUse"><path d="M0 0 H${w} M0 ${h} H${w} M${w/2} 0 V${h} M0 ${h} V${h*2}" fill="none" stroke="rgba(242,236,226,0.28)" stroke-width="0.95"/></pattern>`;
    } else if (patId === 'chevron') {
      patDef = `<pattern id="ap" width="28" height="14" patternUnits="userSpaceOnUse"><path d="M0 14 L14 3 L28 14 M14 0 V14" fill="none" stroke="rgba(201,171,139,0.58)" stroke-width="0.95"/></pattern>`;
    } else if (patId === 'herring') {
      patDef = `<pattern id="ap" width="26" height="26" patternUnits="userSpaceOnUse"><path d="M0 13 L13 0 L26 13 M0 26 L13 13 L26 26 M13 0 V26" fill="none" stroke="rgba(201,171,139,0.56)" stroke-width="0.95"/></pattern>`;
    } else {
      patDef = `<pattern id="ap" width="22" height="22" patternUnits="userSpaceOnUse"><line x1="22" y1="0" x2="22" y2="22" stroke="rgba(242,236,226,0.28)" stroke-width="0.95"/>${patId !== 'free' ? '<circle cx="11" cy="11" r="1.4" fill="rgba(201,171,139,0.62)"/>' : ''}</pattern>`;
    }

    svg.innerHTML = `<defs>${patDef}</defs>
      <rect x="${x0}" y="${y0}" width="${rw}" height="${rh}" fill="url(#ap)" stroke="rgba(242,236,226,0.84)" stroke-width="1.25"/>
      <path d="M${x0-7} ${y0} H${x0} V${y0-7} M${x0+rw+7} ${y0} H${x0+rw} V${y0-7} M${x0-7} ${y0+rh} H${x0} V${y0+rh+7} M${x0+rw+7} ${y0+rh} H${x0+rw} V${y0+rh+7}" fill="none" stroke="#c9ab8b" stroke-width="1.15"/>
      <line x1="${x0}" y1="${y0-13}" x2="${x0+rw}" y2="${y0-13}" stroke="rgba(242,236,226,0.42)" stroke-width="0.8"/>
      <text x="${x0+rw/2}" y="${y0-19}" text-anchor="middle" fill="#f4efe6" font-size="11.5" letter-spacing="1.6">${fmt(a, 2)} ${ul}</text>
      <line x1="${x0+rw+13}" y1="${y0}" x2="${x0+rw+13}" y2="${y0+rh}" stroke="rgba(242,236,226,0.42)" stroke-width="0.8"/>
      <text x="${x0+rw+21}" y="${y0+rh/2+4}" fill="#c9ab8b" font-size="11.5" letter-spacing="1.2">${fmt(b, 2)} ${ul}</text>`;
  }

  function switchTab(t) {
    tab = t;
    activeFmt = t === 'tile' ? 2 : 0;
    activePat = t === 'tile' ? 'slab' : t === 'floor' ? 'chevron' : 'straight';
    document.querySelectorAll('.disc-tab').forEach((b) => {
      const on = b.dataset.calcTab === t;
      b.classList.toggle('is-active', on);
      b.setAttribute('aria-selected', String(on));
    });
    if (t === 'tile') {
      $('roomLabel').value = T.defTileRoom; $('skuLabel').value = 'Honed Roman Travertine';
      $('dimA').value = unit === 'imperial' ? '17.1' : '5.2'; $('dimB').value = unit === 'imperial' ? '13.1' : '4.0'; $('dimC').value = unit === 'imperial' ? '19.4' : '1.8';
      $('lblDimA').textContent = T.len; $('lblDimB').textContent = T.wid; $('lblDimC').textContent = T.ded; $('unitDimC').textContent = unit === 'imperial' ? 'sq ft' : 'm²';
      $('wasteRange').value = 15; $('packYield').value = unit === 'imperial' ? '15.50' : '1.44';
      $('lblExtraParam').textContent = LANG === 'hu' ? 'Fugaszélesség' : 'Grout Joint';
      if ($('unitExtraParam')) $('unitExtraParam').textContent = 'mm';
      if ($('dimCTipText')) $('dimCTipText').textContent = T.tipTile;
      $('extraParam').value = '2.0';
      $('unitPrice').value = defaultPriceFor('tile');
    } else if (t === 'floor') {
      $('roomLabel').value = T.defFloorRoom; $('skuLabel').value = 'Smoked European Oak';
      $('dimA').value = unit === 'imperial' ? '27.9' : '8.5'; $('dimB').value = unit === 'imperial' ? '17.7' : '5.4'; $('dimC').value = '2';
      $('lblDimA').textContent = T.len; $('lblDimB').textContent = T.wid; $('lblDimC').textContent = T.doors; $('unitDimC').textContent = T.pcs;
      $('wasteRange').value = 18; $('packYield').value = unit === 'imperial' ? '23.25' : '2.16';
      $('lblExtraParam').textContent = LANG === 'hu' ? 'Fülkék (+)' : 'Alcoves (+)';
      if ($('unitExtraParam')) $('unitExtraParam').textContent = unit === 'imperial' ? 'sq ft' : 'm²';
      if ($('dimCTipText')) $('dimCTipText').textContent = T.tipFloor;
      $('extraParam').value = '4.0';
      $('unitPrice').value = defaultPriceFor('floor');
    } else {
      $('roomLabel').value = T.defWpRoom; $('skuLabel').value = 'Belgian Natural Linen';
      $('dimA').value = unit === 'imperial' ? '47.9' : '14.6'; $('dimB').value = unit === 'imperial' ? '9.35' : '2.85'; $('dimC').value = unit === 'imperial' ? '5.9' : '1.8';
      $('lblDimA').textContent = T.wallW; $('lblDimB').textContent = T.ceilH; $('lblDimC').textContent = T.openW; $('unitDimC').textContent = unit === 'imperial' ? 'ft' : 'm';
      $('lblExtraParam').textContent = LANG === 'hu' ? 'Rapport' : 'Pattern Repeat';
      if ($('unitExtraParam')) $('unitExtraParam').textContent = 'cm';
      if ($('dimCTipText')) $('dimCTipText').textContent = T.tipWp;
      $('extraParam').value = '53';
      $('unitPrice').value = defaultPriceFor('wp');
    }
    if ($('wasteControl')) $('wasteControl').style.display = t === 'wp' ? 'none' : 'flex';
    if ($('packField')) $('packField').hidden = t === 'wp';
    if ($('band3ParamsRow')) $('band3ParamsRow').className = t === 'wp' ? 'arch-row-2' : 'arch-row-3';
    if ($('lblUnitPrice')) $('lblUnitPrice').textContent = t === 'wp' ? (LANG === 'hu' ? 'Ár / tekercs' : 'Price / Roll') : (LANG === 'hu' ? 'Egységár' : 'Unit Price');
    renderPatterns();
    renderFormats();
    calc();
  }

  function calc() {
    const a = Math.max(0.1, +$('dimA').value || 0);
    const b = Math.max(0.1, +$('dimB').value || 0);
    const c = Math.max(0, +$('dimC').value || 0);
    const wPct = +$('wasteRange').value || 15;
    const pack = Math.max(0.1, +$('packYield').value || 1.44);
    const extra = Math.max(0, +$('extraParam').value || 0);
    const price = Math.max(0, +$('unitPrice').value || 0);
    const au = unit === 'imperial' ? 'sq ft' : 'm²', lu = unit === 'imperial' ? 'ft' : 'm', wu = unit === 'imperial' ? 'lb' : 'kg';
    const rm = $('roomLabel').value.trim() || T.defTileRoom;
    const br = $('brandLabel').value.trim() || 'Multi-Brand';
    const sk = $('skuLabel').value.trim() || 'Surface';
    const rawFmt = FORMATS[tab][activeFmt] || FORMATS[tab][0];
    let fObj = rawFmt;
    if (tab === 'tile' && rawFmt.custom) {
      const cw = Math.max(2, Math.min(320, +($('customTileW') && $('customTileW').value) || 45));
      const cl = Math.max(2, Math.min(320, +($('customTileL') && $('customTileL').value) || 90));
      fObj = { label: `${cw} × ${cl} cm`, w: cw, l: cl, box: pack, custom: true };
    }
    const pObj = PATTERNS[tab].find((x) => x.id === activePat) || PATTERNS[tab][0];
    const pName = LANG === 'hu' ? pObj.hu : pObj.en;

    $('wastePctTag').textContent = `${wPct}%`;
    $('wasteReadout').textContent = tab === 'wp' ? `${pName} · ${extra} cm` : `+${wPct}% ${T.cutLoss}`;
    $('bpMeta').textContent = `${fmt(a, 2)} × ${fmt(b, 2)} ${lu} · ${pName}` + (tab === 'wp' ? '' : ` +${wPct}%`);
    $('dosRoom').textContent = rm;
    $('dosSku').textContent = `${br !== 'Multi-Brand' ? br + ' · ' : ''}${sk} · ${fObj.label}`;
    drawBlueprint(a, b, activePat);

    if (tab === 'tile') {
      const net = Math.max(0, a * b - c), gross = net * (1 + wPct / 100);
      const boxes = Math.max(1, Math.ceil(gross / pack)), ord = boxes * pack;
      const om2 = unit === 'imperial' ? ord / M2FT : ord;
      const pcs = Math.ceil(om2 / ((fObj.w / 100) * (fObj.l / 100)));
      const adhKg = Math.ceil(om2 * (Math.max(fObj.w, fObj.l) >= 100 ? 6.5 : 5.0));
      const bags = Math.ceil(adhKg / 25);
      const grKg = Math.max(1, Math.ceil(om2 * (((fObj.l * 10 + fObj.w * 10) / (fObj.l * 10 * fObj.w * 10)) * extra * 10 * 1.6) * 1.15));
      const dAdh = Math.round(unit === 'imperial' ? adhKg * KGLB : adhKg);
      const dGr = Math.round(unit === 'imperial' ? grKg * KGLB : grKg);
      const bud = ord * price;
      const primerL = Math.max(1, Math.ceil(om2 * 0.15));
      const wpKg = Math.max(2, Math.ceil(om2 * 1.4));
      latest = { rm, br, sk: `${sk} (${fObj.label})`, qty: `${boxes} ${T.boxes} (${fmt(ord, 1)} ${au})`, aux: `${bags}× 25kg · ${dGr} ${wu}` + (proActive ? ` · ${wpKg}kg mem` : ''), bud };
      $('dosDiscipline').textContent = T.tileDisc;
      $('dosPrimaryVal').textContent = boxes; $('dosPrimaryUnit').textContent = T.boxes; $('dosExactArea').textContent = `${fmt(ord, 2)} ${au}`;
      $('row1L').textContent = T.netArea; $('row1V').textContent = `${fmt(net, 2)} ${au}`;
      $('row2L').textContent = `${T.grossArea} (+${wPct}%)`; $('row2V').textContent = `${fmt(gross, 2)} ${au}`;
      $('row3L').textContent = T.estPcs; $('row3V').textContent = `${pcs} ${T.pcs}`;
      $('row4L').textContent = T.adh; $('row4V').textContent = `${dAdh} ${wu} · ${bags}× 25kg ${T.bags}`;
      $('row5L').textContent = `${T.grout} (${extra} mm)`; $('row5V').textContent = `${dGr} ${wu}`;
      if ($('proRow1L')) { $('proRow1L').textContent = T.proPrimer; $('proRow1V').textContent = `${primerL} L`; }
      if ($('proRow2L')) { $('proRow2L').textContent = T.proWaterproof; $('proRow2V').textContent = `${wpKg} kg`; }
      $('dosBudget').textContent = fmtMoney(bud);
    } else if (tab === 'floor') {
      const alc = unit === 'imperial' ? extra * M2FT : extra;
      const net = a * b + alc, gross = net * (1 + wPct / 100);
      const packs = Math.max(1, Math.ceil(gross / pack)), ord = packs * pack;
      const om2 = unit === 'imperial' ? ord / M2FT : ord;
      const lenM = unit === 'imperial' ? a / MFT : a, widM = unit === 'imperial' ? b / MFT : b;
      const skM = Math.max(0, (2 * (lenM + widM) - c * 0.9) * 1.1);
      const dSk = unit === 'imperial' ? skM * MFT : skM, lSk = unit === 'imperial' ? 'lf' : 'fm';
      const glueKg = Math.ceil(om2 * 1.25), bucks = Math.ceil(glueKg / 15);
      const dGlue = Math.round(unit === 'imperial' ? glueKg * KGLB : glueKg);
      const bud = ord * price;
      const primerL = Math.max(1, Math.ceil(om2 * 0.18));
      const levelBags = Math.max(1, Math.ceil((om2 * 4.8) / 25));
      latest = { rm, br, sk: `${sk} (${pName})`, qty: `${packs} ${T.packs} (${fmt(ord, 1)} ${au})`, aux: `${bucks}× 15kg · ${fmt(dSk, 1)} ${lSk}` + (proActive ? ` · ${levelBags}× lvl` : ''), bud };
      $('dosDiscipline').textContent = T.floorDisc;
      $('dosPrimaryVal').textContent = packs; $('dosPrimaryUnit').textContent = T.packs; $('dosExactArea').textContent = `${fmt(ord, 2)} ${au}`;
      $('row1L').textContent = T.netArea; $('row1V').textContent = `${fmt(net, 2)} ${au}`;
      $('row2L').textContent = `${T.grossArea} (+${wPct}%)`; $('row2V').textContent = `${fmt(gross, 2)} ${au}`;
      $('row3L').textContent = T.skirting; $('row3V').textContent = `${fmt(dSk, 1)} ${lSk}`;
      $('row4L').textContent = T.msGlue; $('row4V').textContent = `${dGlue} ${wu} · ${bucks}× 15kg ${T.buckets}`;
      $('row5L').textContent = T.underlay; $('row5V').textContent = `${Math.max(1, Math.ceil(om2 / 15))} ${T.rolls}`;
      if ($('proRow1L')) { $('proRow1L').textContent = T.proPrimer; $('proRow1V').textContent = `${primerL} L`; }
      if ($('proRow2L')) { $('proRow2L').textContent = T.proLevel; $('proRow2V').textContent = `${levelBags}× 25kg ${T.bags}`; }
      $('dosBudget').textContent = fmtMoney(bud);
    } else {
      const perM = unit === 'imperial' ? a / MFT : a, hM = unit === 'imperial' ? b / MFT : b, dedM = unit === 'imperial' ? c / MFT : c;
      const netW = Math.max(0.5, perM - dedM), repM = activePat === 'free' ? 0 : extra / 100;
      let drop = hM + 0.10;
      if (repM > 0) drop = Math.ceil(drop / repM) * repM + (activePat === 'half' ? repM * 0.5 : 0);
      const dpr = Math.max(1, Math.floor(fObj.rl / drop)), strips = Math.ceil(netW / (fObj.rw / 100));
      const rolls = Math.max(1, Math.ceil(strips / dpr)), paste = Math.max(1, Math.ceil(rolls / 5));
      const areaM2 = netW * hM, dArea = unit === 'imperial' ? areaM2 * M2FT : areaM2, bud = rolls * price;
      const wallPrimerL = Math.max(1, Math.ceil(areaM2 * 0.12));
      latest = { rm, br, sk: `${sk} (${fObj.label})`, qty: `${rolls} ${T.rolls} (${strips} ${T.strips})`, aux: `${paste} ${T.pasteU}`, bud };
      $('dosDiscipline').textContent = T.wpDisc;
      $('dosPrimaryVal').textContent = rolls; $('dosPrimaryUnit').textContent = T.rolls; $('dosExactArea').textContent = `${strips} ${T.strips}`;
      $('row1L').textContent = T.netArea; $('row1V').textContent = `${fmt(dArea, 2)} ${au}`;
      $('row2L').textContent = T.match; $('row2V').textContent = pName;
      $('row3L').textContent = T.dropH; $('row3V').textContent = `${fmt(drop, 2)} m`;
      $('row4L').textContent = T.dropsRoll; $('row4V').textContent = `${dpr}`;
      $('row5L').textContent = T.paste; $('row5V').textContent = `${paste} ${T.pasteU}`;
      if ($('proRow1L')) { $('proRow1L').textContent = T.proWallPrimer; $('proRow1V').textContent = `${wallPrimerL} L`; }
      if ($('proRow2L')) { $('proRow2L').textContent = LANG === 'hu' ? 'PRO · Tartalék sáv' : 'PRO · Spare Drop Allowance'; $('proRow2V').textContent = '+1 roll rec.'; }
      $('dosBudget').textContent = fmtMoney(bud);
    }
  }

  function setUnit(u) {
    if (u === unit) return;
    const imp = u === 'imperial', lf = imp ? MFT : 1 / MFT, af = imp ? M2FT : 1 / M2FT;
    $('dimA').value = ((+$('dimA').value || 0) * lf).toFixed(2);
    $('dimB').value = ((+$('dimB').value || 0) * lf).toFixed(2);
    if (tab === 'tile') $('dimC').value = ((+$('dimC').value || 0) * af).toFixed(2);
    if (tab === 'wp') $('dimC').value = ((+$('dimC').value || 0) * lf).toFixed(2);
    if (tab !== 'wp') {
      $('packYield').value = ((+$('packYield').value || 1) * af).toFixed(2);
      $('unitPrice').value = ((+$('unitPrice').value || 0) / af).toFixed(currency === 'HUF' ? 0 : 2);
    }
    unit = u;
    document.querySelectorAll('.u-len').forEach((e) => (e.textContent = imp ? 'ft' : 'm'));
    document.querySelectorAll('.u-area').forEach((e) => (e.textContent = imp ? 'sq ft' : 'm²'));
    if (tab === 'floor' && $('unitExtraParam')) $('unitExtraParam').textContent = imp ? 'sq ft' : 'm²';
    $('unitMetricBtn').style.background = !imp ? 'rgba(181,152,122,0.2)' : 'transparent';
    $('unitMetricBtn').style.color = !imp ? '#e7e0d4' : 'var(--light-75)';
    $('unitImperialBtn').style.background = imp ? 'rgba(181,152,122,0.2)' : 'transparent';
    $('unitImperialBtn').style.color = imp ? '#e7e0d4' : 'var(--light-75)';
    calc();
  }

  function drawBom() {
    const tb = $('bomBody'), tf = $('bomFoot');
    if (!bom.length) {
      tb.innerHTML = `<tr><td colspan="6" style="text-align:center;color:var(--light-55);padding:2.25rem;font-size:0.84rem;">${T.emptyBom}</td></tr>`;
      tf.hidden = true; return;
    }
    let tot = 0;
    const esc = (s) => String(s).replace(/</g, '&lt;').replace(/>/g, '&gt;');
    tb.innerHTML = bom.map((r) => {
      tot += r.bud || 0;
      return `<tr><td style="font-weight:500;color:#e7e0d4;">${esc(r.rm)}</td><td style="color:var(--light-55);">${esc(r.br)}</td><td>${esc(r.sk)}</td><td class="tabular" style="font-weight:500;color:#e7e0d4;">${esc(r.qty)}</td><td style="font-size:0.8rem;color:var(--light-55);">${esc(r.aux)}</td><td class="tabular" style="text-align:right;color:var(--clay);font-weight:500;">${fmtMoney(r.bud || 0)}</td></tr>`;
    }).join('');
    $('bomTotalItems').textContent = `${bom.length} ${LANG === 'hu' ? 'helyiség' : 'spaces'}`;
    $('bomTotalBudget').textContent = fmtMoney(tot);
    tf.hidden = false;
  }

  function updatePartnerSnippets() {
    const inp = $('partnerNameInput');
    if (!inp) return;
    const name = (inp.value || 'Partner Showroom').trim();
    const base = LANG === 'hu' ? 'https://namihome.design/hu/anyagkalkulator/' : 'https://namihome.design/calculator/';
    const url = `${base}?partner=${encodeURIComponent(name)}&tab=${tab}&unit=${unit}&cur=${currency}`;
    $('embedCodeBox').textContent = `<iframe\n  src="${url}"\n  title="${name} — Powered by Nami Home Studio"\n  width="100%"\n  height="860"\n  style="border:1px solid #2b2723;background:#11100e;"\n  loading="lazy"\n></iframe>`;
    $('partnerLinkBox').textContent = url;
  }

  // Analytics & B2B Showroom Protection helpers
  let calcUsedFired = false;
  function track(evt, payload) {
    if (typeof window.namiTrack === 'function') window.namiTrack(evt, payload);
  }
  function markCalcUsed() {
    if (calcUsedFired) return;
    calcUsedFired = true;
    track('calc_used', { discipline: tab, currency, unit });
  }
  let partnerPreviewOn = false;
  function isB2bMode() {
    let inIframe = false;
    try { inIframe = window.self !== window.top; } catch (_) { inIframe = true; }
    const hasPartner = new URLSearchParams(window.location.search).has('partner');
    return inIframe || hasPartner || partnerPreviewOn;
  }
  function applyB2bProtection() {
    const hideCourse = isB2bMode();
    const banner = $('huCourseBanner');
    const postExp = $('postExportTrigger');
    const proLink = $('proCourseLink');
    if (banner) banner.hidden = hideCourse;
    if (postExp && hideCourse) postExp.hidden = true;
    if (proLink) proLink.hidden = hideCourse;
  }
  function triggerPostExport() {
    if (LANG !== 'hu' || isB2bMode()) return;
    const toast = $('postExportTrigger');
    if (toast) toast.hidden = false;
  }

  // Event bindings
  document.querySelectorAll('.disc-tab').forEach((b) => b.addEventListener('click', () => { switchTab(b.dataset.calcTab); markCalcUsed(); }));
  document.querySelectorAll('[data-cur]').forEach((b) => b.addEventListener('click', () => { setCurrency(b.dataset.cur); markCalcUsed(); }));
  ['roomLabel','brandLabel','skuLabel','dimA','dimB','dimC','wasteRange','packYield','extraParam','unitPrice','customTileW','customTileL'].forEach((id) => {
    const el = $(id); if (el) {
      el.addEventListener('input', () => { calc(); markCalcUsed(); });
      el.addEventListener('change', () => { calc(); markCalcUsed(); });
    }
  });
  $('unitMetricBtn').addEventListener('click', () => { setUnit('metric'); markCalcUsed(); });
  $('unitImperialBtn').addEventListener('click', () => { setUnit('imperial'); markCalcUsed(); });
  $('addToScheduleBtn').addEventListener('click', () => {
    calc();
    markCalcUsed();
    if (latest) {
      bom.push({ ...latest });
      saveBom();
      drawBom();
      $('schedule-section').scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }
  });
  $('clearScheduleBtn').addEventListener('click', () => { bom = []; saveBom(); drawBom(); });
  $('loadSampleProjectBtn').addEventListener('click', () => {
    markCalcUsed();
    const r = CURRENCIES[currency].rateFromEur;
    bom = [
      { rm: T.defTileRoom, br: 'Italian Stone Line', sk: 'Honed Travertine (60 × 120 cm)', qty: `26 ${T.boxes} (37.4 m²)`, aux: `8× 25kg · 14 kg`, bud: 3557 * r },
      { rm: T.defFloorRoom, br: 'European Oak Line', sk: 'Smoked Oak (French Chevron)', qty: `46 ${T.packs} (99.4 m²)`, aux: `9× 15kg · 48.2 fm`, bud: 11426 * r },
      { rm: T.defWpRoom, br: 'Belgian Textile Line', sk: 'Natural Linen (70 cm)', qty: `5 ${T.rolls} (13 ${T.strips})`, aux: `1 ${T.pasteU}`, bud: 750 * r }
    ];
    saveBom();
    drawBom();
    $('schedule-section').scrollIntoView({ behavior: 'smooth' });
  });
  $('printSpecBtn').addEventListener('click', () => {
    track('calc_export', { format: 'pdf', discipline: tab, currency });
    triggerPostExport();
    window.print();
  });
  $('exportCsvBtn').addEventListener('click', () => {
    const rows = bom.length ? bom : (latest ? [latest] : []);
    if (!rows.length) return;
    track('calc_export', { format: 'csv', discipline: tab, currency });
    const csv = [`Room,Brand,Material,Order Qty,Supplies,Budget (${currency})`].concat(rows.map((r) => [r.rm, r.br, r.sk, r.qty, r.aux, Math.round(r.bud || 0)].map((v) => `"${String(v).replace(/"/g, '""')}"`).join(','))).join('\n');
    const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([csv], { type: 'text/csv;charset=utf-8;' })); a.download = 'nami-studio-spec.csv';
    document.body.appendChild(a); a.click(); document.body.removeChild(a);
    triggerPostExport();
  });
  if ($('postExportClose')) {
    $('postExportClose').addEventListener('click', () => { if ($('postExportTrigger')) $('postExportTrigger').hidden = true; });
  }
  const tipBtn = $('dimCTipBtn');
  if (tipBtn) {
    tipBtn.addEventListener('click', (e) => {
      e.preventDefault();
      e.stopPropagation();
      tipBtn.classList.toggle('is-open');
    });
    document.addEventListener('click', (e) => {
      if (!tipBtn.contains(e.target)) tipBtn.classList.remove('is-open');
    });
  }

  // Nami Studio PRO Student Mode bindings
  const proToggleBtn = $('proToggleBtn');
  const proPanel = $('proDrawer');
  if (proToggleBtn && proPanel) {
    proToggleBtn.addEventListener('click', () => { proPanel.hidden = !proPanel.hidden; });
  }
  const proUnlockBtn = $('proUnlockBtn');
  if (proUnlockBtn) {
    proUnlockBtn.addEventListener('click', () => {
      const code = ($('proCodeInput').value || '').trim().toUpperCase();
      if (VALID_PRO_CODES.includes(code)) {
        proActive = true;
        try { localStorage.setItem('nami_pro_active', '1'); } catch (_) {}
        if ($('proStatusMsg')) $('proStatusMsg').textContent = T.proUnlocked;
        applyProUi();
        calc();
      } else if ($('proStatusMsg')) {
        $('proStatusMsg').textContent = T.proInvalid;
      }
    });
  }
  const proStudioInp = $('proStudioNameInput');
  const proContactInp = $('proStudioContactInput');
  const proLogoInp = $('proLogoUpload');
  if (proStudioInp) {
    proStudioInp.addEventListener('input', () => {
      proBrandName = proStudioInp.value.trim();
      try { localStorage.setItem('nami_pro_studio', proBrandName); } catch (_) {}
      applyProUi();
    });
  }
  if (proContactInp) {
    proContactInp.addEventListener('input', () => {
      proContact = proContactInp.value.trim();
      try { localStorage.setItem('nami_pro_contact', proContact); } catch (_) {}
      applyProUi();
    });
  }
  if (proLogoInp) {
    proLogoInp.addEventListener('change', (e) => {
      const file = e.target.files && e.target.files[0];
      if (!file) return;
      const reader = new FileReader();
      reader.onload = () => {
        proLogoData = String(reader.result || '');
        try { localStorage.setItem('nami_pro_logo', proLogoData); } catch (_) {}
        applyProUi();
      };
      reader.readAsDataURL(file);
    });
  }
  const proResetBtn = $('proResetBtn');
  if (proResetBtn) {
    proResetBtn.addEventListener('click', () => {
      proActive = false; proBrandName = ''; proContact = ''; proLogoData = '';
      try {
        localStorage.removeItem('nami_pro_active');
        localStorage.removeItem('nami_pro_studio');
        localStorage.removeItem('nami_pro_contact');
        localStorage.removeItem('nami_pro_logo');
      } catch (_) {}
      if ($('proStudioNameInput')) $('proStudioNameInput').value = '';
      if ($('proStudioContactInput')) $('proStudioContactInput').value = '';
      applyProUi();
      calc();
    });
  }

  // Partner embed bindings
  if ($('partnerNameInput')) $('partnerNameInput').addEventListener('input', updatePartnerSnippets);
  if ($('previewPartnerBtn')) {
    $('previewPartnerBtn').addEventListener('click', () => {
      partnerPreviewOn = true;
      $('partnerBannerName').textContent = ($('partnerNameInput').value || 'Partner Showroom').trim();
      $('partnerBanner').style.display = 'block';
      applyB2bProtection();
      updatePartnerSnippets();
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }
  if ($('copyEmbedBtn')) {
    $('copyEmbedBtn').addEventListener('click', async () => {
      try { await navigator.clipboard.writeText($('embedCodeBox').textContent); $('copyEmbedStatus').textContent = T.copied; }
      catch (_) { $('copyEmbedStatus').textContent = T.copyHint; }
    });
  }

  // Initialization
  loadProState();
  const params = new URLSearchParams(window.location.search);
  if (params.get('pro') === '1' || VALID_PRO_CODES.includes((params.get('code') || '').toUpperCase())) {
    proActive = true;
    try { localStorage.setItem('nami_pro_active', '1'); } catch (_) {}
  }
  if (params.get('partner') && $('partnerBannerName')) {
    $('partnerBannerName').textContent = params.get('partner');
    $('partnerBanner').style.display = 'block';
    if ($('partnerNameInput')) $('partnerNameInput').value = params.get('partner');
  }
  const curParam = (params.get('cur') || '').toUpperCase();
  if (CURRENCIES[curParam]) currency = curParam;

  const appRoot = $('calculator-app');
  const defaultTab = (appRoot && appRoot.dataset.defaultTab) || 'tile';
  const initTab = ['tile', 'floor', 'wp'].includes(params.get('tab')) ? params.get('tab') : defaultTab;

  applyProUi();
  applyB2bProtection();
  setCurrency(currency);
  switchTab(initTab);
  if (params.get('unit') === 'imperial') setUnit('imperial');
  drawBom();
  updatePartnerSnippets();
})();
