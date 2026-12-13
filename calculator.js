/* ==========================================================================
   Nami Studio Spec — Milanese Architectural Atelier Calculator Engine
   Live dynamic SVG Laying-Pattern Blueprint, Clickable Pattern Schematics,
   One-Click Format Presets, Tactile Alabaster Specification Dossier,
   EN/HU Localization, Metric/Imperial, Multi-Brand Distributor BOM & Embed.
   ========================================================================== */

(function () {
  'use strict';

  const LANG = document.documentElement.lang === 'hu' ? 'hu' : 'en';
  const M2FT = 10.76391, MFT = 3.28084, KGLB = 2.20462;
  const $ = (id) => document.getElementById(id);

  const T = LANG === 'hu' ? {
    tileDisc: 'Burkolat & Kő', floorDisc: 'Padló', wpDisc: 'Tapéta',
    boxes: 'doboz', packs: 'csomag', rolls: 'tekercs', pcs: 'db', strips: 'sáv',
    len: 'Hosszúság', wid: 'Szélesség', ded: 'Levonás', doors: 'Ajtók', wallW: 'Fal hossza', ceilH: 'Belmagasság', openW: 'Ajtó / Ablak',
    netArea: 'Nettó felület', grossArea: 'Bruttó felület', estPcs: 'Becsült lapszám', adh: 'Flex ragasztó (S1)', grout: 'Fugázó',
    skirting: 'Szegélyléc (+10%)', msGlue: 'Padlóragasztó (MS)', underlay: 'Alátétfólia (úsztatott)',
    match: 'Mintaillesztés', dropH: 'Sáv vágási magasság', dropsRoll: 'Sáv / tekercs', paste: 'Tapétaragasztó', pasteU: 'csomag',
    emptyBom: 'Még nincs hozzáadott helyiség. Kattints a „+ Hozzáadás” vagy a „200 m² Minta” gombra.',
    copied: 'Beágyazási kód vágólapra másolva.', copyHint: 'Másold ki a jobb oldali iframe kódot.',
    defTileRoom: 'Szülői fürdőszoba', defFloorRoom: 'Nappali & étkező', defWpRoom: 'Hálószoba díszfal',
    cutLoss: 'vágási ráhagyás', bags: 'zsák', buckets: 'vödör'
  } : {
    tileDisc: 'Tile & Stone', floorDisc: 'Floors', wpDisc: 'Wallpaper',
    boxes: 'boxes', packs: 'packs', rolls: 'rolls', pcs: 'pcs', strips: 'strips',
    len: 'Length', wid: 'Width', ded: 'Deductions', doors: 'Doorways', wallW: 'Wall Width', ceilH: 'Ceiling Height', openW: 'Doors / Windows',
    netArea: 'Net Surface Area', grossArea: 'Gross Area', estPcs: 'Estimated Tile Count', adh: 'Flex Adhesive (S1)', grout: 'Rectified Grout',
    skirting: 'Skirting / Baseboard (+10%)', msGlue: 'MS-Polymer Adhesive', underlay: 'Acoustic Underlayment',
    match: 'Pattern Match', dropH: 'Cut Drop Height', dropsRoll: 'Drops / Roll', paste: 'Wallpaper Paste', pasteU: 'pack(s)',
    emptyBom: 'Add spaces above or click “200 m² Sample” to preview a multi-brand showroom specification.',
    copied: 'Embed snippet copied to clipboard.', copyHint: 'Copy the iframe snippet on the right.',
    defTileRoom: 'Master Bathroom', defFloorRoom: 'Living & Dining Salon', defWpRoom: 'Master Suite Feature Wall',
    cutLoss: 'cut allowance', bags: 'bags', buckets: 'buckets'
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
      { label: '60 × 120 cm', w: 60, l: 120, box: 1.44 },
      { label: '60 × 60 cm', w: 60, l: 60, box: 1.44 },
      { label: '120 × 120 cm', w: 120, l: 120, box: 2.88 },
      { label: '120 × 260 Slab', w: 120, l: 260, box: 3.12 },
      { label: '10 × 30 Zellige', w: 10, l: 30, box: 0.90 }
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

  let tab = 'tile', unit = 'metric', activePat = 'slab', activeFmt = 0, bom = [], latest = null;
  const fmt = (n, d = 2) => n.toLocaleString(LANG === 'hu' ? 'hu-HU' : 'en-US', { minimumFractionDigits: d, maximumFractionDigits: d });
  const cur = () => (unit === 'imperial' ? '$' : '€');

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
    wrap.innerHTML = list.map((f, i) => `<button type="button" data-fi="${i}" class="arch-chip${i === activeFmt ? ' is-active' : ''}">${f.label}</button>`).join('');
    wrap.querySelectorAll('[data-fi]').forEach((b) => b.addEventListener('click', () => {
      activeFmt = parseInt(b.dataset.fi, 10);
      const f = FORMATS[tab][activeFmt];
      if (f.box) $('packYield').value = (unit === 'imperial' ? f.box * M2FT : f.box).toFixed(2);
      renderFormats();
      calc();
    }));
  }

  function drawBlueprint(a, b, patId) {
    const svg = $('blueprintSvg');
    const ratio = Math.max(0.5, Math.min(2.35, a / Math.max(0.5, b)));
    const maxW = 248, maxH = 104;
    let rw = maxW, rh = maxW / ratio;
    if (rh > maxH) { rh = maxH; rw = maxH * ratio; }
    const x0 = Math.max(22, (316 - rw) / 2), y0 = Math.round((156 - rh) / 2) + 8, ul = unit === 'imperial' ? 'ft' : 'm';

    let patDef = '';
    if (patId === 'straight' || patId === 'slab') {
      const s = patId === 'slab' ? 36 : 22;
      patDef = `<pattern id="ap" width="${s}" height="${s * 0.65}" patternUnits="userSpaceOnUse"><path d="M ${s} 0 L 0 0 0 ${s * 0.65}" fill="none" stroke="rgba(231,224,212,0.22)" stroke-width="0.9"/></pattern>`;
    } else if (patId === 'brick' || patId === 'plank') {
      const h = patId === 'plank' ? 14 : 18, w = 36;
      patDef = `<pattern id="ap" width="${w}" height="${h * 2}" patternUnits="userSpaceOnUse"><path d="M0 0 H${w} M0 ${h} H${w} M${w/2} 0 V${h} M0 ${h} V${h*2}" fill="none" stroke="rgba(231,224,212,0.22)" stroke-width="0.9"/></pattern>`;
    } else if (patId === 'chevron') {
      patDef = `<pattern id="ap" width="26" height="13" patternUnits="userSpaceOnUse"><path d="M0 13 L13 3 L26 13 M13 0 V13" fill="none" stroke="rgba(181,152,122,0.48)" stroke-width="0.9"/></pattern>`;
    } else if (patId === 'herring') {
      patDef = `<pattern id="ap" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M0 12 L12 0 L24 12 M0 24 L12 12 L24 24 M12 0 V24" fill="none" stroke="rgba(181,152,122,0.45)" stroke-width="0.9"/></pattern>`;
    } else {
      patDef = `<pattern id="ap" width="20" height="20" patternUnits="userSpaceOnUse"><line x1="20" y1="0" x2="20" y2="20" stroke="rgba(231,224,212,0.22)" stroke-width="0.9"/>${patId !== 'free' ? '<circle cx="10" cy="10" r="1.2" fill="rgba(181,152,122,0.5)"/>' : ''}</pattern>`;
    }

    svg.innerHTML = `<defs>${patDef}</defs>
      <rect x="${x0}" y="${y0}" width="${rw}" height="${rh}" fill="url(#ap)" stroke="rgba(231,224,212,0.72)" stroke-width="1.15"/>
      <path d="M${x0-6} ${y0} H${x0} V${y0-6} M${x0+rw+6} ${y0} H${x0+rw} V${y0-6} M${x0-6} ${y0+rh} H${x0} V${y0+rh+6} M${x0+rw+6} ${y0+rh} H${x0+rw} V${y0+rh+6}" fill="none" stroke="#b5987a" stroke-width="1"/>
      <line x1="${x0}" y1="${y0-11}" x2="${x0+rw}" y2="${y0-11}" stroke="rgba(231,224,212,0.32)" stroke-width="0.75"/>
      <text x="${x0+rw/2}" y="${y0-16}" text-anchor="middle" fill="#e7e0d4" font-size="10.5" letter-spacing="1.6">${fmt(a, 2)} ${ul}</text>
      <line x1="${x0+rw+12}" y1="${y0}" x2="${x0+rw+12}" y2="${y0+rh}" stroke="rgba(231,224,212,0.32)" stroke-width="0.75"/>
      <text x="${x0+rw+19}" y="${y0+rh/2+3.5}" fill="#b5987a" font-size="10.5" letter-spacing="1.2">${fmt(b, 2)} ${ul}</text>`;
  }

  function switchTab(t) {
    tab = t;
    activeFmt = 0;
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
      $('lblExtraParam').textContent = LANG === 'hu' ? 'Fugaszélesség (mm)' : 'Grout Joint (mm)'; $('extraParam').value = '2.0';
      $('unitPrice').value = unit === 'imperial' ? '8.83' : '95';
    } else if (t === 'floor') {
      $('roomLabel').value = T.defFloorRoom; $('skuLabel').value = 'Smoked European Oak';
      $('dimA').value = unit === 'imperial' ? '27.9' : '8.5'; $('dimB').value = unit === 'imperial' ? '17.7' : '5.4'; $('dimC').value = '2';
      $('lblDimA').textContent = T.len; $('lblDimB').textContent = T.wid; $('lblDimC').textContent = T.doors; $('unitDimC').textContent = T.pcs;
      $('wasteRange').value = 18; $('packYield').value = unit === 'imperial' ? '23.25' : '2.16';
      $('lblExtraParam').textContent = LANG === 'hu' ? 'Fülkék (+) m²' : 'Alcoves (+) m²'; $('extraParam').value = '4.0';
      $('unitPrice').value = unit === 'imperial' ? '10.68' : '115';
    } else {
      $('roomLabel').value = T.defWpRoom; $('skuLabel').value = 'Belgian Natural Linen';
      $('dimA').value = unit === 'imperial' ? '47.9' : '14.6'; $('dimB').value = unit === 'imperial' ? '9.35' : '2.85'; $('dimC').value = unit === 'imperial' ? '5.9' : '1.8';
      $('lblDimA').textContent = T.wallW; $('lblDimB').textContent = T.ceilH; $('lblDimC').textContent = T.openW; $('unitDimC').textContent = unit === 'imperial' ? 'ft' : 'm';
      $('lblExtraParam').textContent = LANG === 'hu' ? 'Rapport (cm)' : 'Pattern Repeat (cm)'; $('extraParam').value = '53';
      $('unitPrice').value = '140';
    }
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
    const fObj = FORMATS[tab][activeFmt];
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
      latest = { rm, br, sk: `${sk} (${fObj.label})`, qty: `${boxes} ${T.boxes} (${fmt(ord, 1)} ${au})`, aux: `${bags}× 25kg · ${dGr} ${wu}`, bud };
      $('dosDiscipline').textContent = T.tileDisc;
      $('dosPrimaryVal').textContent = boxes; $('dosPrimaryUnit').textContent = T.boxes; $('dosExactArea').textContent = `${fmt(ord, 2)} ${au}`;
      $('row1L').textContent = T.netArea; $('row1V').textContent = `${fmt(net, 2)} ${au}`;
      $('row2L').textContent = `${T.grossArea} (+${wPct}%)`; $('row2V').textContent = `${fmt(gross, 2)} ${au}`;
      $('row3L').textContent = T.estPcs; $('row3V').textContent = `${pcs} ${T.pcs}`;
      $('row4L').textContent = T.adh; $('row4V').textContent = `${dAdh} ${wu} · ${bags}× 25kg ${T.bags}`;
      $('row5L').textContent = `${T.grout} (${extra} mm)`; $('row5V').textContent = `${dGr} ${wu}`;
      $('dosBudget').textContent = `${cur()} ${Math.round(bud).toLocaleString(LANG === 'hu' ? 'hu-HU' : 'en-US')}`;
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
      latest = { rm, br, sk: `${sk} (${pName})`, qty: `${packs} ${T.packs} (${fmt(ord, 1)} ${au})`, aux: `${bucks}× 15kg · ${fmt(dSk, 1)} ${lSk}`, bud };
      $('dosDiscipline').textContent = T.floorDisc;
      $('dosPrimaryVal').textContent = packs; $('dosPrimaryUnit').textContent = T.packs; $('dosExactArea').textContent = `${fmt(ord, 2)} ${au}`;
      $('row1L').textContent = T.netArea; $('row1V').textContent = `${fmt(net, 2)} ${au}`;
      $('row2L').textContent = `${T.grossArea} (+${wPct}%)`; $('row2V').textContent = `${fmt(gross, 2)} ${au}`;
      $('row3L').textContent = T.skirting; $('row3V').textContent = `${fmt(dSk, 1)} ${lSk}`;
      $('row4L').textContent = T.msGlue; $('row4V').textContent = `${dGlue} ${wu} · ${bucks}× 15kg ${T.buckets}`;
      $('row5L').textContent = T.underlay; $('row5V').textContent = `${Math.max(1, Math.ceil(om2 / 15))} ${T.rolls}`;
      $('dosBudget').textContent = `${cur()} ${Math.round(bud).toLocaleString(LANG === 'hu' ? 'hu-HU' : 'en-US')}`;
    } else {
      const perM = unit === 'imperial' ? a / MFT : a, hM = unit === 'imperial' ? b / MFT : b, dedM = unit === 'imperial' ? c / MFT : c;
      const netW = Math.max(0.5, perM - dedM), repM = activePat === 'free' ? 0 : extra / 100;
      let drop = hM + 0.10;
      if (repM > 0) drop = Math.ceil(drop / repM) * repM + (activePat === 'half' ? repM * 0.5 : 0);
      const dpr = Math.max(1, Math.floor(fObj.rl / drop)), strips = Math.ceil(netW / (fObj.rw / 100));
      const rolls = Math.max(1, Math.ceil(strips / dpr)), paste = Math.max(1, Math.ceil(rolls / 5));
      const areaM2 = netW * hM, dArea = unit === 'imperial' ? areaM2 * M2FT : areaM2, bud = rolls * price;
      latest = { rm, br, sk: `${sk} (${fObj.label})`, qty: `${rolls} ${T.rolls} (${strips} ${T.strips})`, aux: `${paste} ${T.pasteU}`, bud };
      $('dosDiscipline').textContent = T.wpDisc;
      $('dosPrimaryVal').textContent = rolls; $('dosPrimaryUnit').textContent = T.rolls; $('dosExactArea').textContent = `${strips} ${T.strips}`;
      $('row1L').textContent = T.netArea; $('row1V').textContent = `${fmt(dArea, 2)} ${au}`;
      $('row2L').textContent = T.match; $('row2V').textContent = pName;
      $('row3L').textContent = T.dropH; $('row3V').textContent = `${fmt(drop, 2)} m`;
      $('row4L').textContent = T.dropsRoll; $('row4V').textContent = `${dpr}`;
      $('row5L').textContent = T.paste; $('row5V').textContent = `${paste} ${T.pasteU}`;
      $('dosBudget').textContent = `${cur()} ${Math.round(bud).toLocaleString(LANG === 'hu' ? 'hu-HU' : 'en-US')}`;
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
      $('unitPrice').value = ((+$('unitPrice').value || 0) / af).toFixed(2);
    }
    unit = u;
    document.querySelectorAll('.u-len').forEach((e) => (e.textContent = imp ? 'ft' : 'm'));
    document.querySelectorAll('.u-area').forEach((e) => (e.textContent = imp ? 'sq ft' : 'm²'));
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
      return `<tr><td style="font-weight:500;color:var(--paper-pure);">${esc(r.rm)}</td><td style="color:var(--light-55);">${esc(r.br)}</td><td>${esc(r.sk)}</td><td class="tabular" style="font-weight:500;color:var(--paper-pure);">${esc(r.qty)}</td><td style="font-size:0.8rem;color:var(--light-55);">${esc(r.aux)}</td><td class="tabular" style="text-align:right;color:var(--clay);font-weight:500;">${cur()} ${Math.round(r.bud).toLocaleString(LANG === 'hu' ? 'hu-HU' : 'en-US')}</td></tr>`;
    }).join('');
    $('bomTotalItems').textContent = `${bom.length} ${LANG === 'hu' ? 'helyiség' : 'spaces'}`;
    $('bomTotalBudget').textContent = `${cur()} ${Math.round(tot).toLocaleString(LANG === 'hu' ? 'hu-HU' : 'en-US')}`;
    tf.hidden = false;
  }

  function updatePartnerSnippets() {
    const name = ($('partnerNameInput').value || 'Partner Showroom').trim();
    const base = LANG === 'hu' ? 'https://namihome.design/hu/anyagkalkulator/' : 'https://namihome.design/calculator/';
    const url = `${base}?partner=${encodeURIComponent(name)}&tab=${tab}&unit=${unit}`;
    $('embedCodeBox').textContent = `<iframe\n  src="${url}"\n  title="${name} — Powered by Nami Home Studio"\n  width="100%"\n  height="960"\n  style="border:1px solid #2b2723;background:#0c0b0a;"\n  loading="lazy"\n></iframe>`;
    $('partnerLinkBox').textContent = url;
  }

  document.querySelectorAll('.disc-tab').forEach((b) => b.addEventListener('click', () => switchTab(b.dataset.calcTab)));
  ['roomLabel','brandLabel','skuLabel','dimA','dimB','dimC','wasteRange','packYield','extraParam','unitPrice'].forEach((id) => {
    const el = $(id); if (el) { el.addEventListener('input', calc); el.addEventListener('change', calc); }
  });
  $('unitMetricBtn').addEventListener('click', () => setUnit('metric'));
  $('unitImperialBtn').addEventListener('click', () => setUnit('imperial'));
  $('addToScheduleBtn').addEventListener('click', () => { calc(); if (latest) { bom.push({ ...latest }); drawBom(); $('schedule-section').scrollIntoView({ behavior: 'smooth', block: 'nearest' }); } });
  $('clearScheduleBtn').addEventListener('click', () => { bom = []; drawBom(); });
  $('loadSampleProjectBtn').addEventListener('click', () => {
    bom = [
      { rm: T.defTileRoom, br: 'Italian Stone Line', sk: 'Honed Travertine (60 × 120 cm)', qty: `26 ${T.boxes} (37.4 m²)`, aux: `8× 25kg · 14 kg`, bud: 3557 },
      { rm: T.defFloorRoom, br: 'European Oak Line', sk: 'Smoked Oak (French Chevron)', qty: `46 ${T.packs} (99.4 m²)`, aux: `9× 15kg · 48.2 fm`, bud: 11426 },
      { rm: T.defWpRoom, br: 'Belgian Textile Line', sk: 'Natural Linen (70 cm)', qty: `5 ${T.rolls} (13 ${T.strips})`, aux: `1 ${T.pasteU}`, bud: 750 }
    ];
    drawBom();
    $('schedule-section').scrollIntoView({ behavior: 'smooth' });
  });
  $('printSpecBtn').addEventListener('click', () => window.print());
  $('exportCsvBtn').addEventListener('click', () => {
    const rows = bom.length ? bom : (latest ? [latest] : []);
    if (!rows.length) return;
    const csv = ['Room,Brand,Material,Order Qty,Supplies,Budget'].concat(rows.map((r) => [r.rm, r.br, r.sk, r.qty, r.aux, Math.round(r.bud || 0)].map((v) => `"${String(v).replace(/"/g, '""')}"`).join(','))).join('\n');
    const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([csv], { type: 'text/csv;charset=utf-8;' })); a.download = 'nami-studio-spec.csv';
    document.body.appendChild(a); a.click(); document.body.removeChild(a);
  });
  $('partnerNameInput').addEventListener('input', updatePartnerSnippets);
  $('previewPartnerBtn').addEventListener('click', () => {
    $('partnerBannerName').textContent = ($('partnerNameInput').value || 'Partner Showroom').trim();
    $('partnerBanner').style.display = 'block';
    updatePartnerSnippets();
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });
  $('copyEmbedBtn').addEventListener('click', async () => {
    try { await navigator.clipboard.writeText($('embedCodeBox').textContent); $('copyEmbedStatus').textContent = T.copied; }
    catch (_) { $('copyEmbedStatus').textContent = T.copyHint; }
  });

  const params = new URLSearchParams(window.location.search);
  if (params.get('partner')) { $('partnerBannerName').textContent = params.get('partner'); $('partnerBanner').style.display = 'block'; $('partnerNameInput').value = params.get('partner'); }
  if (['tile', 'floor', 'wp'].includes(params.get('tab'))) switchTab(params.get('tab'));
  else switchTab('tile');
  if (params.get('unit') === 'imperial') setUnit('imperial');
  drawBom();
  updatePartnerSnippets();
})();
