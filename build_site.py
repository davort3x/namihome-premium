#!/usr/bin/env python3
"""
Nami Home — Dark-Gallery Luxury Architectural Static Site Generator (18 EN/HU Pages)
Combines Hungary's #1 luxury gallery choreography (gdesign.hu benchmark)
with Nami Home's unique turnkey moat (Architecture + 1:1 VR + Execution + In-House Carpentry),
Luca Thomson's new editorial portrait, all 46 Google Drive renders,
and the Multi-Brand Distributor Material Calculator.
"""
import json
from pathlib import Path

ROOT = Path('/home/antigravity/namihome-premium')
DOMAIN = 'https://namihome.design'

ROUTES = [
    ('home',         '/',               '/hu/',                           'Home',                'Kezdőlap'),
    ('about',        '/about/',         '/hu/rolunk/',                    'Studio',              'Rólunk'),
    ('projects',     '/projects/',      '/hu/projektek/',                 'Projects',            'Munkáink'),
    ('design_build', '/design-build/',  '/hu/tervezes-es-kivitelezes/',   'Design & Build',      'Kivitelezés'),
    ('services',     '/services/',      '/hu/szolgaltatasok/',            'Services',            'Szolgáltatások'),
    ('process',      '/process/',       '/hu/folyamat/',                  'Process',             'Folyamat'),
    ('calculator',   '/calculator/',    '/hu/anyagkalkulator/',           'Calculator',          'Kalkulátor'),
    ('faq',          '/faq/',           '/hu/gyik/',                      'FAQ',                 'GYIK'),
    ('contact',      '/contact/',       '/hu/kapcsolat/',                 'Contact',             'Kapcsolat'),
]
ROUTE_MAP = {k: {'en': en, 'hu': hu, 'en_nav': en_n, 'hu_nav': hu_n} for k, en, hu, en_n, hu_n in ROUTES}

MANIFEST = json.loads((ROOT / 'assets/renders/manifest.json').read_text(encoding='utf-8'))
BY_CAT = {}
for m in MANIFEST:
    BY_CAT.setdefault(m['category'], []).append(m)

PREFERRED_ORDER = {
    'kitchen':  ['modern-oak-kitchen-with-stone-island-22', 'stone-island-kitchen-with-lounge-beyond-8', 'oak-kitchen-with-textured-glass-pendant-10', 'elegant-kitchen-view-toward-staircase-3', 'modern-kitchen-with-oak-cabinetry-and-pendant-12', 'reverse-kitchen-view-of-fireplace-and-dining-14'],
    'living':   ['open-plan-living-with-primavera-oak-5', 'oak-and-stone-modern-living-room-17', 'modern-oak-media-wall-and-fireplace-19', 'refined-modern-living-room-in-oak-18', 'refined-living-room-with-olive-accents-2', 'olive-horse-artwork-sofa-and-lights-7', 'modern-media-wall-and-olive-tree-13'],
    'dining':   ['oval-dining-room-with-ring-chandelier-11', 'oak-dining-room-with-panoramic-windows-20', 'sunlit-dining-room-with-glass-pendant-6', 'dining-room-with-ring-pendant-12', 'refined-dining-nook-with-framed-artwork-8'],
    'stair':    ['floating-staircase-with-mirror-and-glass-rail-11', 'smoky-glass-stair-in-modern-foyer-4', 'serene-modern-foyer-with-oak-details-13', 'mid-stair-oak-and-bronze-glass-1', 'oak-and-glass-stair-landing-24'],
    'bathroom': ['bathroom-1', 'bathroom-5', 'bathroom-3', 'bathroom-2', 'bathroom-4', 'bathroom-7', 'bathroom-10', 'bathroom-11'],
    'bedroom':  ['halo3', 'halo4', 'halo5', 'halo6', 'chatgpt-image-nov-27-2026-05-09-07-pm'],
}
for cat, items in BY_CAT.items():
    pref = PREFERRED_ORDER.get(cat, [])
    items.sort(key=lambda x: (pref.index(x['slug']) if x['slug'] in pref else 999, x['slug']))

ROOM_GROUPS = [
    ('living',   f'Living rooms ({len(BY_CAT.get("living", []))})',         f'Nappalik ({len(BY_CAT.get("living", []))})',           BY_CAT.get('living', [])),
    ('kitchen',  f'Bespoke kitchens ({len(BY_CAT.get("kitchen", []))})',     f'Egyedi konyhák ({len(BY_CAT.get("kitchen", []))})',    BY_CAT.get('kitchen', [])),
    ('dining',   f'Dining rooms ({len(BY_CAT.get("dining", []))})',         f'Étkezők ({len(BY_CAT.get("dining", []))})',            BY_CAT.get('dining', [])),
    ('stair',    f'Staircases & foyers ({len(BY_CAT.get("stair", []))})',   f'Lépcsők & előterek ({len(BY_CAT.get("stair", []))})',  BY_CAT.get('stair', [])),
    ('bathroom', f'Bathrooms ({len(BY_CAT.get("bathroom", []))})',          f'Fürdőszobák ({len(BY_CAT.get("bathroom", []))})',      BY_CAT.get('bathroom', [])),
    ('bedroom',  f'Bedrooms ({len(BY_CAT.get("bedroom", []))})',            f'Hálószobák ({len(BY_CAT.get("bedroom", []))})',        BY_CAT.get('bedroom', [])),
]

FAQ_EN = [
    ("Does Nami Home only design interiors, or do you execute the renovation and build custom furniture too?",
     "We deliver complete end-to-end projects under one roof. Alongside interior architecture, lighting engineering, and 1:1 VR walkthroughs, our own renovation team handles full site execution and our dedicated carpentry workshop manufactures custom kitchens, stone islands, wardrobes, and architectural furniture."),
    ("How do 1:1 VR walkthroughs prevent expensive construction mistakes?",
     "Renders show how a space will look; VR shows how it will feel at true human scale. Walking through your future rooms lets you verify ceiling heights, kitchen island clearances, storage ergonomics, and daylight before a single wall is moved."),
    ("Can Nami Home work on homes outside Hungary—across Europe, Dubai, or the United States?",
     "Yes. We provide full turnkey design, renovation execution, and bespoke joinery across Budapest, Hungary, and Central Europe. For Europe, Dubai (UAE), and the USA, we deliver remote interior architecture, 1:1 VR walkthrough reviews, shipped material palettes, and Metric/Imperial construction & millwork drawing sets."),
    ("What makes your carpenter-crafted kitchens different from modular showroom brands?",
     "Modular brands force architecture into standard widths and filler strips. Because our architects design directly for our own master joiners, every stone island, concealed appliance wall, fluted oak door, and recessed lighting cove aligns flush to the millimeter."),
    ("How does the Material Calculator help multi-brand tile, stone, and flooring distributors?",
     "Nami Studio Spec is completely brand-agnostic and free. Multi-brand showrooms can open a co-branded link (?partner=DistributorName) or embed it on their website to calculate exact boxes, pattern waste (diagonal, herringbone, French chevron), adhesive, grout, and wallpaper repeat drops across multi-room orders.")
]

FAQ_HU = [
    ("A Nami Home csak belsőépítészeti tervezést végez, vagy a kivitelezést és az egyedi bútorokat is vállaljátok?",
     "Teljes körű, egy kézben tartott megvalósítást nyújtunk. A belsőépítészeti tervezés, világítástechnika és 1:1 VR bejárás mellett saját kivitelező csapatunk végzi a felújítást, saját asztalosműhelyünk pedig elkészíti az egyedi tervezésű konyhákat, kőszigeteket, gardróbok és beépített bútorokat."),
    ("Hogyan előzi meg az 1:1 VR bejárás a költséges helyszíni hibákat?",
     "A látványterv megmutatja, hogyan fog kinézni a tér; a VR megmutatja, milyen benne élni. Valódi léptékben ellenőrizheted a belmagasságot, a konyhasziget arányait és a fényeket még a bontás előtt."),
    ("Vállaltok projekteket Magyarországon kívül (Európa, Dubaj, USA)?",
     "Igen. Budapesten, Magyarországon és Közép-Európában kulcsrakész tervezést, kivitelezést és egyedi asztalosmunkát vállalunk. Európa többi részén, Dubajban és az USA-ban távoli belsőépítészeti csomagot, 1:1 VR bejárást, postázott anyagminta-dobozt és metrikus/imperiális kiviteli rajzokat biztosítunk."),
    ("Miben más egy saját gyártású Nami Home konyha a moduláris konyhákhoz képest?",
     "A moduláris konyhák kötött elemekhez és takarólécekhez kényszerítik a teret. Saját asztalosműhelyünk közvetlenül építészeink gyártmánytervei alapján dolgozik, így minden kősziget, rejtett gépfal és lamellás front milliméterpontosan illeszkedik."),
    ("Hogyan segíti a Nami Studio Spec Anyagkalkulátor a több márkát forgalmazó bemutatótermeket?",
     "A kalkulátor teljesen márka-független és ingyenes. A több burkolat-, kő-, parketta- vagy tapétamárkát forgalmazó bemutatótermek saját nevükkel (?partner=Bemutatóterem) vagy weboldalukba ágyazva számolhatják ki a pontos dobozszámot, fektetési ráhagyást, ragasztót és fugát.")
]


def base_graph(lang):
    is_hu = lang == 'hu'
    return [
        {
            "@type": "Organization",
            "@id": f"{DOMAIN}/#organization",
            "name": "Nami Home",
            "url": f"{DOMAIN}/",
            "email": "info@namihome.hu" if is_hu else "info@namihome.design",
            "logo": f"{DOMAIN}/assets/brand/logo-full-light.png",
            "founder": {
                "@type": "Person",
                "name": "Luca Thomson",
                "jobTitle": "Alapító & Vezető Belsőépítész" if is_hu else "Founder & Principal Interior Architect",
                "image": f"{DOMAIN}/assets/team/luca.jpg"
            },
            "sameAs": [
                "https://www.instagram.com/namihome_design",
                "https://www.linkedin.com/in/namihome",
                "https://www.pinterest.com/namihomedesign",
                "https://namihome.hu/"
            ]
        },
        {
            "@type": "HomeAndConstructionBusiness",
            "@id": f"{DOMAIN}/#studio",
            "name": "Nami Home — Belsőépítészet, Kulcsrakész Kivitelezés & Egyedi Asztalosmunka" if is_hu else "Nami Home — Interior Architecture, Turnkey Execution & Bespoke Joinery",
            "url": f"{DOMAIN}/hu/" if is_hu else f"{DOMAIN}/",
            "image": f"{DOMAIN}/assets/renders/open-plan-living-with-primavera-oak-5.jpg",
            "email": "info@namihome.hu" if is_hu else "info@namihome.design",
            "priceRange": "$$$",
            "address": {"@type": "PostalAddress", "addressLocality": "Budapest", "addressCountry": "HU"},
            "areaServed": [
                {"@type": "City", "name": "Budapest"},
                {"@type": "Country", "name": "Hungary"},
                {"@type": "Continent", "name": "Europe"},
                {"@type": "City", "name": "Dubai"},
                {"@type": "Country", "name": "United States"}
            ]
        }
    ]


def render_shell(route_key, lang, title, description, body_html, extra_graph=None, solid_header=False, preload_hero=False, extra_scripts=''):
    is_hu = lang == 'hu'
    r = ROUTE_MAP[route_key]
    canonical = DOMAIN + r[lang]
    en_url = DOMAIN + r['en']
    hu_url = DOMAIN + r['hu']

    graph = base_graph(lang)
    if extra_graph:
        graph.extend(extra_graph)
    json_ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2)

    # Top nav keeps a clean 6-link luxury exhibition hierarchy (Contact is the right outlined button!)
    top_keys = ['home', 'about', 'projects', 'design_build', 'services', 'calculator']
    nav_html = "".join(
        f'<a href="{ROUTE_MAP[k]["hu" if is_hu else "en"]}"{" class=\"is-active\"" if k == route_key else ""}>{ROUTE_MAP[k]["hu_nav" if is_hu else "en_nav"]}</a>'
        for k in top_keys
    )
    mob_html = "".join(
        f'<a href="{ROUTE_MAP[k]["hu" if is_hu else "en"]}">{ROUTE_MAP[k]["hu_nav" if is_hu else "en_nav"]}</a>'
        for k, *_ in ROUTES
    )

    preload_tag = (
        '<link rel="preload" as="image" href="/assets/renders/open-plan-living-with-primavera-oak-5.jpg" type="image/jpeg" fetchpriority="high" />\n  '
        if preload_hero else ''
    )

    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <meta name="description" content="{description}" />
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1" />
  <meta name="theme-color" content="#0c0b0a" />
  <link rel="icon" type="image/png" href="/assets/brand/favicon.png" />

  <link rel="canonical" href="{canonical}" />
  <link rel="alternate" hreflang="en" href="{en_url}" />
  <link rel="alternate" hreflang="hu" href="{hu_url}" />
  <link rel="alternate" hreflang="x-default" href="{en_url}" />
  <link rel="alternate" type="text/markdown" title="Nami Home AI Index" href="{DOMAIN}/llms.txt" />

  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="Nami Home" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{description}" />
  <meta property="og:url" content="{canonical}" />
  <meta property="og:image" content="{DOMAIN}/assets/renders/open-plan-living-with-primavera-oak-5.jpg" />
  <meta property="og:locale" content="{'hu_HU' if is_hu else 'en_US'}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:image" content="{DOMAIN}/assets/renders/open-plan-living-with-primavera-oak-5.jpg" />

  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@200;300;400;500;600&display=swap" rel="stylesheet" />
  {preload_tag}<link rel="stylesheet" href="/styles.css?v=10" />
  <script type="application/ld+json">
{json_ld}
  </script>
</head>
<body>
  <a class="skip-link" href="#main">{'Ugrás a tartalomhoz' if is_hu else 'Skip to main content'}</a>

  <header class="site-header{' is-solid' if solid_header else ''}" id="siteHeader">
    <div class="header-inner">
      <a href="{'/hu/' if is_hu else '/'}" class="brand-logo" aria-label="Nami Home">
        <img src="/assets/brand/logo-full-light.png" alt="Nami Home Design" width="44" height="44" />
      </a>

      <nav class="header-nav" aria-label="{'Fő navigáció' if is_hu else 'Primary navigation'}">
        {nav_html}
      </nav>

      <div class="header-right">
        <button type="button" class="header-cta-btn" data-open-booking>{'Kapcsolat' if is_hu else 'Consultation'}</button>
        <div class="lang-switch" aria-label="Language">
          <a href="{r['hu']}" class="{'is-active' if is_hu else ''}" hreflang="hu">HU</a>
          <span class="lang-switch__sep">|</span>
          <a href="{r['en']}" class="{'is-active' if not is_hu else ''}" hreflang="en">EN</a>
        </div>
        <button type="button" class="menu-btn" id="menuBtn" aria-label="Menu" aria-expanded="false">
          <svg width="20" height="20" viewBox="0 0 20 20" fill="none"><line x1="2" y1="6" x2="18" y2="6" stroke="currentColor" stroke-width="1.4"/><line x1="2" y1="14" x2="18" y2="14" stroke="currentColor" stroke-width="1.4"/></svg>
        </button>
      </div>
    </div>
  </header>

  <div class="mobile-drawer" id="mobileDrawer">
    <button type="button" class="mobile-drawer__close" id="drawerClose" aria-label="Close">×</button>
    {mob_html}
    <button type="button" class="btn btn--white" style="margin-top:2rem;" data-open-booking>{'Ingyenes konzultáció' if is_hu else 'Book consultation'}</button>
  </div>

  <main id="main">
{body_html}
  </main>

  <footer class="site-footer">
    <div class="wrap footer-main">
      <div>
        <img src="/assets/brand/logo-full-light.png" alt="Nami Home" class="footer-logo" width="54" height="54" loading="lazy" />
        <p style="margin-top:1.15rem; max-width:22rem; font-size:0.9rem; color:var(--light-55); line-height:1.7;">
          {'Modern terek, kulcsrakész kivitelezés és egyedi asztalosmunkák egy kézből — Budapesttől Európán át Dubajig és az USA-ig.' if is_hu else 'Modern interior architecture, turnkey execution, and in-house bespoke joinery—from Budapest across Europe, Dubai, and the USA.'}
        </p>
      </div>
      <div>
        <p class="label-caps">{'Navigáció' if is_hu else 'Navigation'}</p>
        <ul class="footer-list">
          {"".join(f'<li><a href="{ROUTE_MAP[k]["hu" if is_hu else "en"]}">{ROUTE_MAP[k]["hu_nav" if is_hu else "en_nav"]}</a></li>' for k, *_ in ROUTES)}
        </ul>
      </div>
      <div>
        <p class="label-caps">{'Kapcsolat' if is_hu else 'Connect'}</p>
        <ul class="footer-list">
          <li>Budapest, {'Magyarország' if is_hu else 'Hungary'}</li>
          <li><a href="mailto:info@namihome.design">info@namihome.design</a></li>
          <li><a href="mailto:info@namihome.hu">info@namihome.hu</a></li>
          <li><a href="https://www.instagram.com/namihome_design" target="_blank" rel="noopener noreferrer">Instagram</a></li>
          <li><a href="https://www.pinterest.com/namihomedesign" target="_blank" rel="noopener noreferrer">Pinterest</a></li>
          <li><a href="https://www.linkedin.com/in/namihome" target="_blank" rel="noopener noreferrer">LinkedIn</a></li>
          <li><a href="/llms.txt">AI Index (llms.txt)</a></li>
        </ul>
      </div>
    </div>
    <div class="wrap footer-bar">
      <p>© 2026 Nami Home. {'Minden jog fenntartva.' if is_hu else 'All rights reserved.'}</p>
      <p>{'Belsőépítészet · Kulcsrakész kivitelezés · Egyedi konyhák & asztalosmunka' if is_hu else 'Interior Architecture · Turnkey Execution · Bespoke Kitchens & Joinery'}</p>
    </div>
  </footer>

  <!-- Consultation Modal -->
  <div class="modal" id="bookingModal" role="dialog" aria-modal="true" aria-labelledby="bkTitle">
    <div class="modal__box">
      <button type="button" class="modal__close" data-close-modal aria-label="Close">×</button>
      <p class="label-caps label-caps--dark" style="margin-bottom:1rem;">{'Ingyenes · 30 perc' if is_hu else 'Complimentary · 30 Minutes'}</p>
      <h2 id="bkTitle" class="display-md" style="color:var(--ink);">{'Kezdjük el a projekted.' if is_hu else 'Let’s discuss your residence.'}</h2>
      <p style="margin-top:1rem; color:var(--ink-muted); font-size:0.95rem;">
        {'Foglalj online videóhívást vagy budapesti stúdió-találkozót, és nézzük át az alaprajzot, a kivitelezést és az egyedi bútorokat.' if is_hu else 'Schedule a video call or Budapest studio meeting to discuss architecture, 1:1 VR, turnkey execution, or international design.'}
      </p>
      <div style="display:flex; flex-wrap:wrap; gap:0.75rem; margin-top:2rem;">
        <a href="https://calendly.com/namihome-info/30min" target="_blank" rel="noopener noreferrer" class="btn btn--dark-solid">{'Időpont foglalása (Calendly)' if is_hu else 'Open Calendly'}</a>
        <a href="{'/hu/kapcsolat/' if is_hu else '/contact/'}" class="btn btn--dark">{'Írásos megkeresés' if is_hu else 'Written Brief'}</a>
      </div>
    </div>
  </div>

  <!-- Fullscreen Museum Lightbox -->
  <div class="modal" id="lightboxModal" role="dialog" aria-modal="true" aria-label="Gallery preview">
    <button type="button" class="modal__close" data-close-modal aria-label="Close" style="color:var(--paper-pure); border-color:rgba(246,242,234,0.35);">×</button>
    <button type="button" class="lb-nav lb-nav--prev" id="lbPrev" aria-label="Previous">‹</button>
    <div class="modal__lightbox">
      <img id="lightboxImg" src="" alt="" style="max-height:80vh; margin-inline:auto; object-fit:contain;" />
      <div style="margin-top:1rem; display:flex; justify-content:space-between; align-items:center; gap:1rem; font-size:0.78rem; letter-spacing:0.18em; text-transform:uppercase; color:var(--light-75);">
        <span id="lightboxCap"></span>
        <span id="lightboxCounter" class="tabular"></span>
      </div>
    </div>
    <button type="button" class="lb-nav lb-nav--next" id="lbNext" aria-label="Next">›</button>
  </div>

  <script src="/app.js?v=6" defer></script>
  {extra_scripts}
</body>
</html>'''


def closing_cta_band(is_hu):
    return f'''
    <section class="band-charcoal" style="text-align:center;">
      <div class="wrap">
        <p class="label-caps" style="justify-content:center; margin-bottom:1.5rem;">{'Kapcsolat' if is_hu else 'Commission'}</p>
        <h2 class="display-lg">{'Van egy ötleted?' if is_hu else 'Have a residence in mind?'}</h2>
        <p style="margin:1.75rem auto 0; max-width:34rem; color:var(--light-75); font-size:1.05rem;">
          {'Az első 30 perces konzultáció ingyenes — akár budapesti kulcsrakész felújításról, akár európai, dubaji vagy amerikai belsőépítészeti projektről van szó.' if is_hu else 'Your initial 30-minute consultation is complimentary—whether for a Budapest turnkey build or an international commission across Europe, Dubai, or the USA.'}
        </p>
        <div style="margin-top:2.75rem; display:flex; flex-wrap:wrap; justify-content:center; gap:1rem;">
          <button type="button" class="btn btn--white" data-open-booking>{'Kapcsolatfelvétel' if is_hu else 'Book Consultation'}</button>
          <a href="{'/hu/anyagkalkulator/' if is_hu else '/calculator/'}" class="btn btn--outline-white">{'Anyagkalkulátor' if is_hu else 'Material Calculator'}</a>
        </div>
      </div>
    </section>'''


def page_home(lang):
    is_hu = lang == 'hu'
    lookbook = [
        ('open-plan-living-with-primavera-oak-5',            'NAPPALI & ÉTKEZŐ' if is_hu else 'OPEN-PLAN LIVING',   'Diósd Residence — Salon',             '200 m² · Architecture, 1:1 VR & Custom Millwork'),
        ('modern-oak-kitchen-with-stone-island-22',          'EGYEDI KONYHA' if is_hu else 'BESPOKE KITCHEN',       'Monolithic Stone & Fluted Oak',       'In-House Carpentry · Veined Natural Stone Island'),
        ('floating-staircase-with-mirror-and-glass-rail-11', 'ÉPÍTÉSZET & KIVITELEZÉS' if is_hu else 'ARCHITECTURE', 'Cantilevered Oak Staircase',          'Sculpted Illuminated Plinth & Bronze Mirror'),
        ('bathroom-1',                                       'FÜRDŐ & KŐBURKOLAT' if is_hu else 'SPA SANCTUARY',    'Reeded Glass & Veined Stone Bath',    'Bookmatched Slabs & Custom Floating Oak Vanity'),
        ('oval-dining-room-with-ring-chandelier-11',         'ÉTKEZŐ' if is_hu else 'DINING GALLERY',               'Panoramic Oak Dining Salon',          'Sculptural Dining Table & Crystal Ring Lighting'),
        ('halo3',                                            'HÁLÓSZOBA' if is_hu else 'MASTER SUITE',              'Curved Smoked Oak Sanctuary',         'Acoustic Timber Paneling & Natural Stone Feature Wall'),
    ]
    lookbook_html = "".join(
        f'''<article class="lookbook-card" tabindex="0" data-lightbox="/assets/renders/{slug}.jpg" data-caption="{title} — {meta}">
          <img src="/assets/renders/{slug}.jpg" alt="{title}" loading="lazy" />
          <div class="lookbook-card__overlay">
            <span class="lookbook-card__cat">{cat}</span>
            <h3 class="lookbook-card__title">{title}</h3>
            <p class="lookbook-card__meta">{meta}</p>
          </div>
        </article>'''
        for slug, cat, title, meta in lookbook
    )

    body = f'''
    <!-- Ceremonial Preloader (Official 3.png Emblem — Once Per Session) -->
    <div class="preloader" id="preloader" aria-hidden="true">
      <div class="preloader__frame">
        <div class="preloader__ring"></div>
        <div class="preloader__ring preloader__ring--outer"></div>
        <img src="/assets/brand/logo-mark-light.png" alt="" class="preloader__mark" />
      </div>
      <span class="preloader__word">NAMI HOME DESIGN</span>
    </div>

    <!-- 1. 100vh Full-Bleed Cinematic Cross-Fading Slideshow Hero -->
    <section class="hero-cinema" aria-label="Hero showcase">
      <div class="hero-slides">
        <div class="hero-slide is-active" data-slide-title="DIÓSD RESIDENCE · LIVING">
          <img src="/assets/renders/open-plan-living-with-primavera-oak-5.jpg" alt="Nami Home open-plan living room, custom dining and stone kitchen island" fetchpriority="high" decoding="sync" />
        </div>
        <div class="hero-slide" data-slide-title="BESPOKE OAK KITCHEN">
          <img src="/assets/renders/modern-oak-kitchen-with-stone-island-22.jpg" alt="Custom carpenter-crafted oak and stone kitchen island" decoding="async" />
        </div>
        <div class="hero-slide" data-slide-title="SCULPTED STAIRCASE">
          <img src="/assets/renders/floating-staircase-with-mirror-and-glass-rail-11.jpg" alt="Cantilevered floating oak staircase with sculpted glowing plinth" decoding="async" />
        </div>
        <div class="hero-slide" data-slide-title="STONE SPA SANCTUARY">
          <img src="/assets/renders/bathroom-1.jpg" alt="Fluted glass and bookmatched stone spa bathroom" decoding="async" />
        </div>
      </div>
      <div class="hero-vignette" aria-hidden="true"></div>

      <div class="hero-center">
        <p class="label-caps">{'Belsőépítészet · Kivitelezés · Egyedi Asztalosmunkák' if is_hu else 'Interior Architecture · Turnkey Execution · Bespoke Joinery'}</p>
        <h1 class="display-hero">
          <strong>{'Éld át leendő otthonod' if is_hu else 'Experience your future home'}</strong>
          {'még mielőtt felépül.' if is_hu else 'before a single wall is built.'}
        </h1>
        <div class="hero-actions">
          <a href="{'/hu/projektek/' if is_hu else '/projects/'}" class="btn btn--white">{'Munkáink' if is_hu else 'View Projects'}</a>
          <button type="button" class="btn btn--outline-white" data-open-booking>{'Konzultáció' if is_hu else 'Book Consultation'}</button>
        </div>
      </div>

      <div class="hero-controls" aria-label="Hero slides">
        <button type="button" class="hero-dot is-active" aria-label="Slide 1"></button>
        <button type="button" class="hero-dot" aria-label="Slide 2"></button>
        <button type="button" class="hero-dot" aria-label="Slide 3"></button>
        <button type="button" class="hero-dot" aria-label="Slide 4"></button>
        <span class="hero-count tabular" id="heroCount">01 / 04</span>
      </div>
      <div class="hero-corner-left">
        <span>Budapest · {'Európa · Dubaj · USA' if is_hu else 'Europe · Dubai · USA'}</span>
        <span>{'info@namihome.hu' if is_hu else 'info@namihome.design'}</span>
      </div>
      <div class="hero-scroll-cue" aria-hidden="true">
        <span>{'Görgess' if is_hu else 'Scroll'}</span>
        <div class="hero-scroll-cue__line"></div>
      </div>
      <a href="{'/hu/projektek/' if is_hu else '/projects/'}" class="hero-corner-right" id="heroSlideLabel">DIÓSD RESIDENCE · LIVING</a>
    </section>

    <!-- 2. Stark 50/50 Warm Alabaster Split — Studio & Founder Luca Thomson -->
    <section class="split-50 reveal">
      <div class="split-50__text">
        <p class="label-caps label-caps--dark">{'Rólunk · Stúdió' if is_hu else 'About · The Studio'}</p>
        <h2 class="display-md">{'Minden tér egy' if is_hu else 'Every space built'} <strong style="font-weight:500;">{'teljes megvalósítás.' if is_hu else 'without compromise.'}</strong></h2>
        <p class="split-50__copy">
          {'A legtöbb stúdió a látványtervnél megáll. A Nami Home egy kézben egyesíti a belsőépítészeti tervezést, az 1:1 arányú VR bejárást, a saját csapattal végzett teljes kivitelezést és a saját asztalosműhelyben készülő egyedi konyhákat és bútorokat.' if is_hu else 'Most studios stop at 3D renders. Nami Home unites interior architecture, 1:1 immersive VR walkthroughs, full turnkey construction by our own renovation team, and in-house bespoke carpentry for custom kitchens and furniture.'}
        </p>
        <blockquote class="split-50__quote">
          {'„Amikor az építész, a kivitelező és az asztalosmester egyetlen stúdióban dolgozik, a kész otthon pontosan olyan időtálló és nyugodt lesz, mint a terv.”' if is_hu else '“When the architect, builder, and master carpenter share one roof, nothing is ever lost between the vision and the finished home.”'}
        </blockquote>
        <div style="display:flex; flex-wrap:wrap; gap:0.85rem; margin-top:0.5rem;">
          <a href="{'/hu/rolunk/' if is_hu else '/about/'}" class="btn btn--dark">{'Ismerj meg minket' if is_hu else 'Meet the Studio'}</a>
          <a href="{'/hu/tervezes-es-kivitelezes/' if is_hu else '/design-build/'}" class="btn btn--dark-solid">{'Tervezés & Kivitelezés' if is_hu else 'Design & Build'}</a>
        </div>
      </div>
      <div class="split-50__media">
        <img src="/assets/team/luca.jpg" alt="Luca Thomson — Founder & Principal Interior Architect, Nami Home" width="750" height="937" loading="lazy" />
        <div class="split-50__caption">
          <span>Luca Thomson</span>
          <span>{'Alapító & Vezető Belsőépítész' if is_hu else 'Founder & Principal Architect'}</span>
        </div>
      </div>
    </section>

    <!-- 3. Obsidian Seamless Lookbook Showcase (gap: 0, Hover-Only Metadata) -->
    <section class="band-dark" style="padding-bottom:0;">
      <div class="wrap lookbook-head">
        <div>
          <p class="label-caps" style="margin-bottom:0.85rem;">{'Portfólió · 46 Látványterv' if is_hu else 'Portfolio · 46 Curated Renders'}</p>
          <h2 class="display-md">{'Kiemelt tereink.' if is_hu else 'Featured architecture.'}</h2>
        </div>
        <a href="{'/hu/projektek/' if is_hu else '/projects/'}" class="btn btn--outline-white">{'Összes kép (46)' if is_hu else 'Explore All 46 Renders'}</a>
      </div>

      <div class="wrap-gallery">
        <div class="lookbook-stack">
          {lookbook_html}
        </div>
      </div>
    </section>

    <!-- 4. 4-Column Obsidian Authority & Capabilities Proof Strip -->
    <section class="stats-strip reveal" aria-label="Studio Authority">
      <div class="wrap stats-grid">
        <div class="stat-cell">
          <p class="stat-cell__num tabular">1:1</p>
          <p class="stat-cell__lbl">{'VR Virtuális Bejárás' if is_hu else 'VR Scale Walkthrough'}</p>
        </div>
        <div class="stat-cell">
          <p class="stat-cell__num tabular">100%</p>
          <p class="stat-cell__lbl">{'Saját Asztalosműhely' if is_hu else 'In-House Carpentry'}</p>
        </div>
        <div class="stat-cell">
          <p class="stat-cell__num tabular">360°</p>
          <p class="stat-cell__lbl">{'Kulcsrakész Kivitelezés' if is_hu else 'Turnkey Execution'}</p>
        </div>
        <div class="stat-cell">
          <p class="stat-cell__num tabular">4</p>
          <p class="stat-cell__lbl">{'Régió · HU · EU · Dubaj · USA' if is_hu else 'Regions · HU · EU · Dubai · USA'}</p>
        </div>
      </div>
    </section>

    <!-- 4B. Dedicated 1:1 Immersive VR Walkthrough Showcase -->
    <section class="band-dark reveal" style="border-bottom:1px solid var(--rule-dark);">
      <div class="wrap vr-split">
        <div>
          <p class="label-caps" style="margin-bottom:1.25rem;">{'1:1 VR Technológia' if is_hu else '1:1 VR Walkthroughs'}</p>
          <h2 class="display-md">{'A látványterv megmutatja, hogyan néz ki.' if is_hu else 'Renders show how a room looks.'} <strong style="display:block; font-weight:500; color:var(--paper-pure);">{'A VR megmutatja, milyen benne élni.' if is_hu else 'VR reveals how it feels.'}</strong></h2>
          <p style="margin-top:1.5rem; color:var(--light-75); font-size:1.02rem; line-height:1.78; max-width:46ch;">
            {'Mielőtt egyetlen fal megmozdulna vagy kőlapot vágnánk, járd körbe otthonod valódi 1:1 méretarányban. Ellenőrizd a konyhasziget közlekedőit, a belmagasságot és a természetes fényeket — budapesti stúdiónkban vagy távolról, Európa, Dubaj és az USA bármely pontjáról.' if is_hu else 'Before a single wall moves or a slab of stone is cut, step inside your future residence at true 1:1 human scale. Test kitchen clearances, ceiling heights, and natural light—in our Budapest studio or remotely from Europe, Dubai, or the USA.'}
          </p>
          <div style="margin-top:2.25rem;">
            <button type="button" class="btn btn--outline-white" data-open-booking>{'VR bemutató kérése' if is_hu else 'Book a VR Preview'}</button>
          </div>
        </div>
        <div class="vr-frame">
          <img src="/assets/renders/halo3.jpg" alt="1:1 VR Master Suite Architectural Preview" loading="lazy" />
        </div>
      </div>
    </section>

    <!-- 5. Warm Alabaster 3-Pillar Moat + Quiet Bridge to Distributor Calculator -->
    <section class="band-paper reveal">
      <div class="wrap">
        <div class="grid-12" style="align-items:end; margin-bottom:4.5rem;">
          <div class="col-7">
            <p class="label-caps label-caps--dark" style="margin-bottom:1rem;">{'Egyetlen felelős stúdió' if is_hu else 'One Studio · Total Accountability'}</p>
            <h2 class="display-md">{'Belsőépítészet, kivitelezés és egyedi konyhagyártás egy kézben.' if is_hu else 'Architecture, site execution, and bespoke kitchens under one roof.'}</h2>
          </div>
          <p class="col-5" style="color:var(--ink-muted); font-size:1.05rem;">
            {'Magyarországon és Közép-Európában kulcsrakész megvalósítással, Európa többi részén, Dubajban és az Egyesült Államokban teljes belsőépítészeti, VR és gyártmánytervi csomaggal.' if is_hu else 'Turnkey build and custom joinery across Hungary & Central Europe; remote architecture, 1:1 VR, and Metric/Imperial millwork documentation across Europe, Dubai, and the USA.'}
          </p>
        </div>

        <div class="pillars-3">
          <article class="pillar">
            <div class="pillar__img"><img src="/assets/renders/oak-and-stone-modern-living-room-17.jpg" alt="Interior architecture & VR" loading="lazy" /></div>
            <p class="label-caps label-caps--dark">01 · {'Tervezés & VR' if is_hu else 'Architecture & VR'}</p>
            <h3 class="display-sm">{'Térszervezés & 1:1 VR séta' if is_hu else 'Spatial Design & 1:1 VR'}</h3>
            <p style="color:var(--ink-muted); font-size:0.95rem;">{'Alaprajzi optimalizálás, rétegzett világítás, természetes kő- és fapárosítások, valamint valós léptékű VR bejárás még a bontás előtt.' if is_hu else 'Spatial zoning, layered lighting, natural stone and oak curation, and full-scale VR reviews before construction begins.'}</p>
          </article>
          <article class="pillar">
            <div class="pillar__img"><img src="/assets/renders/stone-island-kitchen-with-lounge-beyond-8.jpg" alt="Bespoke stone kitchen & joinery" loading="lazy" /></div>
            <p class="label-caps label-caps--dark">02 · {'Asztalosműhely' if is_hu else 'Bespoke Joinery'}</p>
            <h3 class="display-sm">{'Egyedi konyhák & bútorok' if is_hu else 'Custom Kitchens & Millwork'}</h3>
            <p style="color:var(--ink-muted); font-size:0.95rem;">{'Saját mesterasztalosaink gyártják a monolit kőszigeteket, lamellás tölgy konyhákat, gardróbszobákat és beépített falakat.' if is_hu else 'In-house master joiners crafting monolithic stone islands, fluted oak kitchens, ceiling-height wardrobes, and integrated library walls.'}</p>
          </article>
          <article class="pillar">
            <div class="pillar__img"><img src="/assets/renders/smoky-glass-stair-in-modern-foyer-4.jpg" alt="Turnkey execution & foyer" loading="lazy" /></div>
            <p class="label-caps label-caps--dark">03 · {'Kivitelezés' if is_hu else 'Turnkey Build'}</p>
            <h3 class="display-sm">{'Saját kivitelező csapat' if is_hu else 'Full Site Execution'}</h3>
            <p style="color:var(--ink-muted); font-size:0.95rem;">{'Teljes körű felújítás bontástól a gépészeten, nagylapos burkoláson és parkettázáson át a kulcsátadásig.' if is_hu else 'Complete renovation execution—demolition, MEP, large-format stonework, chevron flooring, and handover under direct architectural control.'}</p>
          </article>
        </div>

        <!-- Subtle Editorial Bridge to Multi-Brand Distributor Calculator -->
        <div style="margin-top:5.5rem; padding-top:3.5rem; border-top:1px solid var(--rule-light);" class="grid-12">
          <div class="col-7">
            <p class="label-caps label-caps--dark" style="margin-bottom:0.85rem;">{'Nami Studio Spec · Többmárkás Anyagkalkulátor' if is_hu else 'Nami Studio Spec · Trade & Showroom Tool'}</p>
            <h2 class="display-sm">{'Burkolat-, kő-, parketta- és tapétakalkulátor forgalmazóknak és építkezőknek.' if is_hu else 'Precision Tile, Stone, Flooring & Wallpaper Calculator for Multi-Brand Distributors.'}</h2>
          </div>
          <div class="col-5" style="display:flex; flex-wrap:wrap; align-items:center; justify-content:flex-start; gap:1rem;">
            <a href="{'/hu/anyagkalkulator/' if is_hu else '/calculator/'}" class="btn btn--dark-solid">{'Kalkulátor megnyitása' if is_hu else 'Launch Calculator'}</a>
            <a href="{'/hu/anyagkalkulator/#partner-embed' if is_hu else '/calculator/#partner-embed'}" class="btn btn--dark">{'Bemutatótermeknek' if is_hu else 'For Showrooms'}</a>
          </div>
        </div>
      </div>
    </section>

    {closing_cta_band(is_hu)}
    '''
    title = "Nami Home — Luxus Belsőépítészet, Kulcsrakész Kivitelezés & Egyedi Konyhák | Budapest" if is_hu else "Nami Home — Luxury Interior Architecture, Turnkey Execution & Bespoke Joinery | Budapest · Europe · Dubai · USA"
    desc = "Prémium belsőépítészet Budapesten: 1:1 VR bejárás, kulcsrakész felújítás saját kivitelező csapattal és egyedi asztalos konyhák gyártása. Magyarország, Európa, Dubaj és USA." if is_hu else "Luxury interior architecture, 1:1 immersive VR walkthroughs, full turnkey renovation execution, and in-house bespoke kitchens & joinery across Budapest, Europe, Dubai, and the USA."
    return render_shell('home', lang, title, desc, body, solid_header=False, preload_hero=True)


def page_projects(lang):
    is_hu = lang == 'hu'
    tabs = "".join(
        f'<button type="button" class="room-tab{" is-active" if i == 0 else ""}" data-room-tab="{k}" aria-pressed="{"true" if i == 0 else "false"}">{hu_l if is_hu else en_l}</button>'
        for i, (k, en_l, hu_l, _) in enumerate(ROOM_GROUPS)
    )
    panels = "".join(
        f'''<div class="gallery-duo-wide" data-room-panel="{k}"{"" if i == 0 else " hidden"}>
          {"".join(f'<div class="gallery-tile" tabindex="0" data-lightbox="/assets/renders/{m["slug"]}.jpg" data-caption="{m["title"]} — Nami Home"><picture><source srcset="/assets/renders/{m["slug"]}.webp" type="image/webp" /><img src="/assets/renders/{m["slug"]}.jpg" alt="{m["title"]} — Nami Home" loading="lazy" /></picture></div>' for m in items)}
        </div>'''
        for i, (k, _, _, items) in enumerate(ROOM_GROUPS)
    )
    body = f'''
    <section class="hero-cinema" style="height:82vh; min-height:560px;">
      <div class="hero-slides">
        <div class="hero-slide is-active"><img src="/assets/renders/floating-staircase-with-mirror-and-glass-rail-11.jpg" alt="Diósd Family Residence cantilevered oak staircase" fetchpriority="high" /></div>
      </div>
      <div class="hero-vignette"></div>
      <div class="hero-center" style="text-align:left; max-width:1440px; width:100%; padding-inline:clamp(1.25rem,4vw,4rem); align-self:flex-end; padding-bottom:4rem;">
        <p class="label-caps" style="margin-bottom:1rem;">{'Családi ház · Teljes belsőépítészet & egyedi bútorok' if is_hu else 'Private Residence · Complete Architecture & Joinery'}</p>
        <h1 class="display-lg">{'Diósd Residence' if not is_hu else 'Diósd Családi Ház'}</h1>
      </div>
    </section>

    <div class="wrap project-meta-bar">
      <div class="project-meta-cell"><p class="label-caps">{'Helyszín' if is_hu else 'Location'}</p><p style="margin-top:0.5rem;">Diósd, Budapest, {'Magyarország' if is_hu else 'Hungary'}</p></div>
      <div class="project-meta-cell"><p class="label-caps">{'Alapterület' if is_hu else 'Area'}</p><p style="margin-top:0.5rem;" class="tabular">200 m² / 2,150 sq ft</p></div>
      <div class="project-meta-cell"><p class="label-caps">{'Megvalósítás' if is_hu else 'Scope'}</p><p style="margin-top:0.5rem;">{'Tervezés, 1:1 VR & Egyedi Asztalosmunka' if is_hu else 'Architecture, 1:1 VR & Bespoke Joinery'}</p></div>
      <div class="project-meta-cell"><p class="label-caps">{'Archívum' if is_hu else 'Archive'}</p><p style="margin-top:0.5rem;" class="tabular">46 {'látványterv' if is_hu else 'curated renders'}</p></div>
    </div>

    <section class="band-dark">
      <div class="wrap-gallery">
        <div class="wrap" style="padding-inline:0; margin-bottom:2rem;">
          <div class="room-tabs" role="tablist">{tabs}</div>
        </div>
        {panels}
      </div>
    </section>
    {closing_cta_band(is_hu)}
    '''
    title = "Munkáink — Diósd 200 m² Családi Ház (46 Látványterv) | Nami Home" if is_hu else "Projects — Diósd 200 m² Residence (46 Renders) | Nami Home"
    desc = "46 nagyfelbontású belsőépítészeti látványterv helyiségenként: nappalik, egyedi konyhák, lebegő lépcsőház, spa fürdőszobák és hálószobák." if is_hu else "Explore 46 curated architectural renders across living rooms, bespoke stone kitchens, cantilevered staircases, spa bathrooms, and master suites."
    return render_shell('projects', lang, title, desc, body, solid_header=False)


def page_about(lang):
    is_hu = lang == 'hu'
    body = f'''
    <section class="page-hero-dark">
      <div class="wrap">
        <p class="label-caps" style="margin-bottom:1.25rem;">{'Stúdió · Rólunk' if is_hu else 'The Studio'}</p>
        <h1 class="display-lg" style="max-width:52rem;">{'Építészek, kivitelezők és mesterasztalosok egyetlen asztalnál.' if is_hu else 'Architects, builders, and master carpenters around one table.'}</h1>
      </div>
    </section>

    <section class="band-paper reveal">
      <div class="wrap">
        <div class="grid-12" style="align-items:start;">
          <article class="col-6">
            <div style="aspect-ratio:4/5; overflow:hidden; background:var(--sand);">
              <img src="/assets/team/luca.jpg" alt="Luca Thomson — Founder & Principal Interior Architect" style="width:100%;height:100%;object-fit:cover;object-position:top center;" />
            </div>
            <h2 class="display-sm" style="margin-top:1.5rem;">Luca Thomson</h2>
            <p class="label-caps label-caps--dark" style="margin-top:0.35rem;">{'Alapító & Vezető Belsőépítész' if is_hu else 'Founder & Principal Interior Architect'}</p>
            <p style="margin-top:1rem; color:var(--ink-muted);">{'A térszervezés, a természetes kő- és faanyagok és a kompromisszummentes kivitelezés-orientált belsőépítészet felelőse.' if is_hu else 'Leads spatial architecture, natural material curation, and turnkey quality across Hungary and international residences.'}</p>
          </article>
          <article class="col-6">
            <div style="aspect-ratio:4/5; overflow:hidden; background:var(--sand);">
              <img src="/assets/team/kata.webp" alt="Kata — Interior Architect, 3D & VR" style="width:100%;height:100%;object-fit:cover;object-position:top center;" loading="lazy" />
            </div>
            <h2 class="display-sm" style="margin-top:1.5rem;">Kata</h2>
            <p class="label-caps label-caps--dark" style="margin-top:0.35rem;">{'Belsőépítész Tervező · 3D & VR' if is_hu else 'Interior Architect · 3D & VR Visualisation'}</p>
            <p style="margin-top:1rem; color:var(--ink-muted);">{'A fotorealisztikus látványtervek, 1:1 VR bejárások és milliméterpontos kiviteli dokumentációk szakértője.' if is_hu else 'Specialises in photorealistic renders, 1:1 VR walkthrough environments, and millimeter-accurate technical documentation.'}</p>
          </article>
        </div>
      </div>
    </section>
    {closing_cta_band(is_hu)}
    '''
    title = "Rólunk & Csapat — Luca Thomson | Nami Home Budapest" if is_hu else "Studio & Team — Luca Thomson | Nami Home"
    desc = "Ismerd meg Luca Thomsont és a Nami Home budapesti belsőépítész, kivitelező és asztalos csapatát." if is_hu else "Meet founder Luca Thomson and the Nami Home Budapest interior architecture, execution, and carpentry team."
    return render_shell('about', lang, title, desc, body, solid_header=True)


def page_design_build(lang):
    is_hu = lang == 'hu'
    body = f'''
    <section class="page-hero-dark">
      <div class="wrap">
        <p class="label-caps" style="margin-bottom:1.25rem;">{'Kulcsrakész kivitelezés & asztalosműhely' if is_hu else 'Turnkey Execution & Bespoke Carpentry'}</p>
        <h1 class="display-lg" style="max-width:56rem;">{'A látványtervtől a kulcsátadásig és az egyedi konyháig.' if is_hu else 'From architectural render to custom kitchen and handover.'}</h1>
      </div>
    </section>
    <section class="band-paper reveal">
      <div class="wrap">
        <div class="pillars-3">
          <div class="pillar">
            <div class="pillar__img"><img src="/assets/renders/modern-oak-kitchen-with-stone-island-22.jpg" alt="Custom kitchen" /></div>
            <p class="label-caps label-caps--dark">01 · {'Asztalosműhely' if is_hu else 'Joinery Workshop'}</p>
            <h2 class="display-sm">{'Egyedi konyhák & bútorok' if is_hu else 'Bespoke Kitchens & Millwork'}</h2>
            <p style="color:var(--ink-muted);">{'Monolit kőszigetek, lamellás tölgy szekrények, rejtett gépfalak, gardróbszobák és könyvesfalak saját gyártásban.' if is_hu else 'Monolithic stone islands, fluted oak cabinetry, concealed appliance walls, wardrobes, and libraries built in-house.'}</p>
          </div>
          <div class="pillar">
            <div class="pillar__img"><img src="/assets/renders/bathroom-1.jpg" alt="Turnkey stone bathroom" /></div>
            <p class="label-caps label-caps--dark">02 · {'Kivitelezés' if is_hu else 'Renovation Team'}</p>
            <h2 class="display-sm">{'Teljes körű felújítás' if is_hu else 'Full Turnkey Construction'}</h2>
            <p style="color:var(--ink-muted);">{'Bontás, gépészet, elektromos hálózat, nagyformátumú kőburkolás, parkettázás és világítástechnika egyetlen csapat kezében.' if is_hu else 'Demolition, MEP, electrical, large-format stone cladding, parquet flooring, and architectural lighting executed by our own crew.'}</p>
          </div>
          <div class="pillar">
            <div class="pillar__img"><img src="/assets/renders/floating-staircase-with-mirror-and-glass-rail-11.jpg" alt="Architectural supervision" /></div>
            <p class="label-caps label-caps--dark">03 · {'Nemzetközi' if is_hu else 'International'}</p>
            <h2 class="display-sm">{'Európa, Dubaj & USA' if is_hu else 'Europe, Dubai & USA'}</h2>
            <p style="color:var(--ink-muted);">{'Közép-Európában teljes helyszíni megvalósítás; távolabbi projektekhez metrikus/imperiális kiviteli és gyártmányterv csomag 1:1 VR-ral.' if is_hu else 'Full on-site build across Central Europe; Metric & Imperial construction and millwork CAD packages with remote 1:1 VR worldwide.'}</p>
          </div>
        </div>
      </div>
    </section>
    {closing_cta_band(is_hu)}
    '''
    title = "Kulcsrakész Kivitelezés & Egyedi Konyhák | Nami Home" if is_hu else "Design & Build — Turnkey Renovation & Bespoke Carpentry | Nami Home"
    desc = "Saját kivitelező csapat és egyedi asztalosműhely belsőépítészeti tervek kompromisszummentes megvalósításához." if is_hu else "Dedicated renovation team and in-house bespoke carpentry workshop delivering custom kitchens and turnkey homes."
    return render_shell('design_build', lang, title, desc, body, solid_header=True)


def page_services(lang):
    is_hu = lang == 'hu'
    rows = [
        ("01", "Teljes belsőépítészet & kulcsrakész megvalósítás" if is_hu else "Full Interior Architecture & Turnkey Delivery",
         "Térszervezés, világítás, 1:1 VR séta, kiviteli tervek, saját kivitelezés és egyedi asztalos bútorok." if is_hu else "Spatial layouts, lighting, 1:1 VR, technical drawings, site execution, and bespoke furniture."),
        ("02", "Egyedi tervezésű konyhák & asztalosmunka" if is_hu else "Bespoke Kitchens & Custom Carpentry",
         "Saját műhelyünkben gyártott monolit kőszigetek, lamellás tölgy frontok, gardróbok és beépített bútorok." if is_hu else "In-house custom kitchens, stone islands, fluted oak fronts, wardrobes, and built-in millwork."),
        ("03", "Lakás- és családi ház felújítás" if is_hu else "Apartment & Residence Renovation",
         "Állapotfelmérés, költség-összehasonlítás és teljes műszaki lebonyolítás egyetlen felelős kapcsolattartóval." if is_hu else "Condition assessment, smart option engineering, and coordinated renovation delivery."),
        ("04", "Nemzetközi belsőépítészet (EU, Dubaj, USA)" if is_hu else "International Commissions (Europe, Dubai, USA)",
         "Távoli tervezés, online 1:1 VR séta, postázott anyagminta-doboz és metrikus/imperiális kiviteli rajzok." if is_hu else "Remote architecture, 1:1 VR walkthroughs, shipped sample boxes, and Metric/Imperial CAD sets.")
    ]
    body = f'''
    <section class="page-hero-dark"><div class="wrap"><p class="label-caps" style="margin-bottom:1.25rem;">{'Szolgáltatások' if is_hu else 'Services'}</p><h1 class="display-lg">{'Teljes spektrumú belsőépítészet.' if is_hu else 'Full-spectrum interior architecture.'}</h1></div></section>
    <section class="band-paper reveal"><div class="wrap"><div class="ruled-list">{"".join(f'<div class="process-row"><span class="process-row__num tabular">{n}</span><h2 class="display-sm">{t}</h2><p style="color:var(--ink-muted);">{d}</p></div>' for n, t, d in rows)}</div></div></section>
    {closing_cta_band(is_hu)}
    '''
    title = "Szolgáltatások — Belsőépítészet, Kivitelezés & Egyedi Konyha | Nami Home" if is_hu else "Services — Interior Architecture, Execution & Bespoke Kitchens | Nami Home"
    desc = "Belsőépítészeti tervezés, kulcsrakész felújítás, egyedi konyhák és nemzetközi projektek." if is_hu else "Interior architecture, bespoke kitchens, turnkey renovations, and international design services."
    return render_shell('services', lang, title, desc, body, solid_header=True)


def page_process(lang):
    is_hu = lang == 'hu'
    steps = [
        ("01", "Konzultáció & átlátható ajánlat" if is_hu else "Consultation & Transparent Scope",
         "Ingyenes 30 perces beszélgetés az igényekről, költségkeretről és ütemtervről, majd fix, rejtett költségektől mentes ajánlat." if is_hu else "Complimentary 30-minute consultation clarifying goals, investment, and timeline—followed by a fixed-scope proposal."),
        ("02", "Lézeres felmérés & térszervezés" if is_hu else "Site Survey & Spatial Architecture",
         "Pontos helyszíni felmérés (Budapesten az ár része) és korlátlan alaprajzi finomítás a tökéletes funkcionalitásig." if is_hu else "Laser survey (included in Budapest & Central Europe; CAD-based globally) and iterative layout optimization."),
        ("03", "Anyagválasztás, 3D & 1:1 VR séta" if is_hu else "Materials, 3D & 1:1 VR Walkthrough",
         "Természetes kő-, fa- és világításpárosítások fotorealisztikus nézetekkel és valós léptékű VR bejárással." if is_hu else "Natural stone, timber, and lighting curation validated through photorealistic renders and 1:1 VR."),
        ("04", "Milliméterpontos kiviteli & bútortervek" if is_hu else "Millimeter Construction & Joinery CAD",
         "Burkolatkiosztás, elektromos és világítási terv, gépészeti kiállások és egyedi asztalos gyártmánytervek." if is_hu else "Tile layouts, electrical & lighting schedules, MEP rough-ins, material schedules, and carpentry shop drawings."),
        ("05", "Kulcsrakész kivitelezés & átadás" if is_hu else "Turnkey Execution, Carpentry & Handover",
         "Saját kivitelező és asztalos csapatunk összehangolt megvalósítása a kulcsátadásig." if is_hu else "Coordinated execution by our renovation team and joinery workshop through final handover.")
    ]
    body = f'''
    <section class="page-hero-dark"><div class="wrap"><p class="label-caps" style="margin-bottom:1.25rem;">{'Folyamat' if is_hu else 'Process'}</p><h1 class="display-lg">{'5 lépés a vázlattól a kulcsátadásig.' if is_hu else '5 structured steps from sketch to keys.'}</h1></div></section>
    <section class="band-paper reveal"><div class="wrap"><div class="ruled-list">{"".join(f'<div class="process-row"><span class="process-row__num tabular">{n}</span><h2 class="display-sm">{t}</h2><p style="color:var(--ink-muted);">{d}</p></div>' for n, t, d in steps)}</div></div></section>
    {closing_cta_band(is_hu)}
    '''
    title = "Folyamat — Tervezés, 1:1 VR & Kivitelezés | Nami Home" if is_hu else "Process — Design, 1:1 VR & Turnkey Build | Nami Home"
    desc = "Ötlépéses belsőépítészeti és kulcsrakész kivitelezési folyamatunk." if is_hu else "Our 5-step interior architecture, VR walkthrough, carpentry, and turnkey execution process."
    return render_shell('process', lang, title, desc, body, solid_header=True)


def page_faq(lang):
    is_hu = lang == 'hu'
    faqs = FAQ_HU if is_hu else FAQ_EN
    items = "".join(f'<details class="faq-item"{" open" if i == 0 else ""}><summary>{q}</summary><p class="faq-item__body">{a}</p></details>' for i, (q, a) in enumerate(faqs))
    body = f'''
    <section class="page-hero-dark"><div class="wrap"><p class="label-caps" style="margin-bottom:1.25rem;">{'GYIK' if is_hu else 'FAQ'}</p><h1 class="display-lg">{'Gyakran ismételt kérdések.' if is_hu else 'Frequently asked questions.'}</h1></div></section>
    <section class="band-paper reveal"><div class="wrap"><div class="ruled-list" style="max-width:58rem;">{items}</div></div></section>
    {closing_cta_band(is_hu)}
    '''
    fg = [{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}]
    title = "GYIK — Belsőépítészet, Kivitelezés & Egyedi Konyhák | Nami Home" if is_hu else "FAQ — Interior Architecture, Turnkey Build & Bespoke Kitchens | Nami Home"
    desc = "Gyakran ismételt kérdések a Nami Home tervezési, kivitelezési és asztalos folyamatairól." if is_hu else "Answers about Nami Home interior architecture, VR walkthroughs, turnkey renovation, bespoke kitchens, and international delivery."
    return render_shell('faq', lang, title, desc, body, extra_graph=fg, solid_header=True)


def page_contact(lang):
    is_hu = lang == 'hu'
    body = f'''
    <section class="page-hero-dark"><div class="wrap"><p class="label-caps" style="margin-bottom:1.25rem;">{'Kapcsolat' if is_hu else 'Contact'}</p><h1 class="display-lg">{'Beszéljünk az otthonodról.' if is_hu else 'Let’s talk about your home.'}</h1></div></section>
    <section class="band-paper reveal">
      <div class="wrap">
        <div class="grid-12">
          <div class="col-5">
            <p style="font-size:1.08rem; color:var(--ink-muted); line-height:1.75;">
              {'Az első 30 perces konzultáció ingyenes. Budapesten és vonzáskörzetében a lézeres helyszíni felmérés a teljes megbízás része.' if is_hu else 'Initial 30-minute consultations are complimentary. On-site laser measurement in Budapest is included with full commissions.'}
            </p>
            <div style="margin-top:2.5rem; padding-top:2rem; border-top:1px solid var(--rule-light); display:grid; gap:1.25rem;">
              <div><p class="label-caps label-caps--dark">{'Stúdió' if is_hu else 'Studio'}</p><p style="margin-top:0.35rem;">Budapest, {'Magyarország · Európa · Dubaj · USA' if is_hu else 'Hungary · Europe · Dubai · USA'}</p></div>
              <div><p class="label-caps label-caps--dark">E-mail</p><p style="margin-top:0.35rem;"><a href="mailto:info@namihome.design" style="text-decoration:underline;">info@namihome.design</a> · <a href="mailto:info@namihome.hu" style="text-decoration:underline;">info@namihome.hu</a></p></div>
              <div><button type="button" class="btn btn--dark" data-open-booking>{'30 perces Calendly hívás' if is_hu else 'Schedule Calendly Call'}</button></div>
            </div>
          </div>
          <div class="col-7">
            <form id="briefForm" style="border:1px solid var(--rule-light); background:var(--paper-pure); padding:2.5rem;" novalidate>
              <p class="label-caps label-caps--dark" style="margin-bottom:1.5rem;">{'Projekt megkeresés' if is_hu else 'Project Inquiry'}</p>
              <div class="form-grid">
                <div class="field"><label for="fName">{'Teljes név' if is_hu else 'Full Name'}</label><input id="fName" type="text" required placeholder="Anna Kovács" /></div>
                <div class="field"><label for="fEmail">E-mail</label><input id="fEmail" type="email" required placeholder="anna@example.com" /></div>
                <div class="field"><label for="fLoc">{'Város / Ország' if is_hu else 'City / Country'}</label><input id="fLoc" type="text" required placeholder="Budapest / Vienna / Dubai / USA" /></div>
                <div class="field"><label for="fArea">{'Alapterület' if is_hu else 'Approx. Area'}</label><input id="fArea" type="text" placeholder="200 m² / 2,200 sq ft" /></div>
                <div class="field form-full"><label for="fScope">{'Szolgáltatás' if is_hu else 'Scope'}</label><select id="fScope">
                  <option>{'Teljes körű: Tervezés + Kivitelezés + Egyedi Asztalosmunka' if is_hu else 'Full Turnkey: Architecture + Execution + Bespoke Carpentry'}</option>
                  <option>{'Nemzetközi belsőépítészet & 1:1 VR (EU / Dubaj / USA)' if is_hu else 'International Architecture & 1:1 VR (Europe / Dubai / USA)'}</option>
                  <option>{'Többmárkás forgalmazói kalkulátor partnerség' if is_hu else 'Multi-Brand Distributor Calculator Partnership'}</option>
                </select></div>
                <div class="field form-full"><label for="fNotes">{'Részletek' if is_hu else 'Project Notes'}</label><textarea id="fNotes"></textarea></div>
              </div>
              <div style="margin-top:1.75rem;"><button type="submit" class="btn btn--dark-solid">{'Küldés' if is_hu else 'Send Brief'}</button></div>
              <div id="briefFeedback" style="display:none; margin-top:1.25rem; padding:1rem; border:1px solid var(--clay); background:var(--sand); font-size:0.9rem;"></div>
            </form>
          </div>
        </div>
      </div>
    </section>
    '''
    title = "Kapcsolat & Ingyenes Konzultáció | Nami Home Budapest" if is_hu else "Contact & Free Consultation | Nami Home"
    desc = "Foglalj ingyenes 30 perces belsőépítészeti konzultációt vagy küldd el projekted részleteit." if is_hu else "Book a complimentary 30-minute consultation or send your residential project brief."
    return render_shell('contact', lang, title, desc, body, solid_header=True)


def page_calculator(lang):
    is_hu = lang == 'hu'
    body = f'''
    <div id="partnerBanner" style="display:none; margin-top:74px; background:#161411; color:#e7e0d4; border-bottom:1px solid rgba(181,152,122,0.35); padding:0.7rem 0;">
      <div class="wrap" style="display:flex; flex-wrap:wrap; justify-content:space-between; gap:0.75rem; font-size:0.68rem; letter-spacing:0.22em; text-transform:uppercase;">
        <span>{'Forgalmazói Bemutatóterem Kiadás —' if is_hu else 'Showroom Partner Edition —'} <strong id="partnerBannerName" style="color:var(--clay);"></strong></span>
        <span style="color:var(--light-55);">Engineered by Nami Home Studio</span>
      </div>
    </div>

    <section class="atelier-band" id="calculator-app">
      <div class="wrap">
        <!-- Unified Single-Row Command Bar (Zero Dead Space) -->
        <div class="atelier-head">
          <div style="display:flex; align-items:baseline; gap:1rem; flex-wrap:wrap;">
            <h1 style="font-size:clamp(1.45rem, 2.2vw, 1.95rem); font-weight:200; letter-spacing:-0.025em; line-height:1.1; color:#e7e0d4;">
              {'<strong style="font-weight:500;">Anyag</strong>kalkulátor.' if is_hu else '<strong style="font-weight:500;">Material</strong> Estimator.'}
            </h1>
            <span style="font-size:0.62rem; letter-spacing:0.24em; text-transform:uppercase; color:var(--clay);">Nami Studio Spec</span>
          </div>

          <div class="atelier-toolbar no-print">
            <div class="disc-tabs" role="tablist">
              <button type="button" class="disc-tab is-active" data-calc-tab="tile" role="tab" aria-selected="true"><span class="disc-tab__num">01</span><span class="disc-tab__lbl">{'Burkolat & Kő' if is_hu else 'Tile & Stone'}</span></button>
              <button type="button" class="disc-tab" data-calc-tab="floor" role="tab" aria-selected="false"><span class="disc-tab__num">02</span><span class="disc-tab__lbl">{'Padló' if is_hu else 'Floors'}</span></button>
              <button type="button" class="disc-tab" data-calc-tab="wp" role="tab" aria-selected="false"><span class="disc-tab__num">03</span><span class="disc-tab__lbl">{'Tapéta' if is_hu else 'Wallpaper'}</span></button>
            </div>
            <div style="display:inline-flex; border:1px solid var(--rule-dark);">
              <button type="button" id="unitMetricBtn" style="padding:0.55rem 0.85rem; font-size:0.66rem; letter-spacing:0.18em; background:rgba(181,152,122,0.2); color:#e7e0d4; border:none; font-weight:500; cursor:pointer;">m²</button>
              <button type="button" id="unitImperialBtn" style="padding:0.55rem 0.85rem; font-size:0.66rem; letter-spacing:0.18em; background:transparent; color:var(--light-75); border:none; cursor:pointer;">ft²</button>
            </div>
            <button type="button" class="btn btn--outline-white btn--sm" id="loadSampleProjectBtn" style="padding:0.55rem 1rem; font-size:0.66rem;">{'200 m² Minta' if is_hu else '200 m² Sample'}</button>
          </div>
        </div>

        <!-- Compact 100% Above-the-Fold Cockpit Grid -->
        <div class="atelier-grid">
          <!-- LEFT: 3 HAIRLINE-STRUCTURED INSTRUMENT BANDS -->
          <div class="atelier-left">
            <!-- Band 1: Dimensions + Metadata (Left) & Live Schematic (Right) Side-by-Side -->
            <div class="atelier-panel atelier-split">
              <div class="atelier-split__inputs">
                <div>
                  <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:0.65rem;">
                    <span style="font-size:0.62rem; letter-spacing:0.24em; text-transform:uppercase; color:var(--clay);">{'01 · Méretek' if is_hu else '01 · Dimensions'}</span>
                    <span style="font-size:0.6rem; letter-spacing:0.18em; text-transform:uppercase; color:rgba(231,224,212,0.38);">{'Valós idejű számítás' if is_hu else 'Live calculation'}</span>
                  </div>
                  <div class="arch-row-3">
                    <div class="arch-field"><label for="dimA"><span id="lblDimA">{'Hosszúság' if is_hu else 'Length'}</span><span class="u-len" style="color:var(--clay);">m</span></label><input id="dimA" class="arch-input arch-input--num tabular" type="number" step="0.1" min="0.5" value="5.2" /></div>
                    <div class="arch-field"><label for="dimB"><span id="lblDimB">{'Szélesség' if is_hu else 'Width'}</span><span class="u-len" style="color:var(--clay);">m</span></label><input id="dimB" class="arch-input arch-input--num tabular" type="number" step="0.1" min="0.5" value="4.0" /></div>
                    <div class="arch-field"><label for="dimC"><span id="lblDimC">{'Levonás' if is_hu else 'Deductions'}</span><span id="unitDimC" class="u-area" style="color:var(--clay);">m²</span></label><input id="dimC" class="arch-input arch-input--num tabular" type="number" step="0.1" min="0" value="1.8" /></div>
                  </div>
                </div>

                <div class="arch-row-3" style="padding-top:0.7rem; border-top:1px solid rgba(231,224,212,0.08);">
                  <div class="arch-field"><label for="roomLabel">{'Helyiség' if is_hu else 'Space / Zone'}</label><input id="roomLabel" class="arch-input" value="{'Szülői fürdőszoba' if is_hu else 'Master Bathroom'}" /></div>
                  <div class="arch-field"><label for="brandLabel">{'Márka' if is_hu else 'Brand'}</label><input id="brandLabel" class="arch-input" placeholder="Marazzi / Haro" /></div>
                  <div class="arch-field"><label for="skuLabel">{'Felület / SKU' if is_hu else 'Finish / SKU'}</label><input id="skuLabel" class="arch-input" value="Honed Roman Travertine" /></div>
                </div>
              </div>

              <div class="blueprint-card">
                <div class="blueprint-card__top">
                  <span style="color:var(--light-55);">{'Élő tervrajz' if is_hu else 'Live Schematic'}</span>
                  <span id="bpMeta" class="tabular" style="color:var(--clay);"></span>
                </div>
                <div style="flex:1; display:flex; align-items:center; justify-content:center;">
                  <svg id="blueprintSvg" viewBox="0 0 360 156" style="width:100%; max-height:152px; height:auto;" aria-label="Architectural laying schematic"></svg>
                </div>
              </div>
            </div>

            <!-- Band 2: Laying Geometry + Inline Waste Fine-Tune Slider -->
            <div class="atelier-panel atelier-panel--pad">
              <div class="pat-header">
                <div style="display:flex; align-items:baseline; gap:0.85rem; flex-wrap:wrap;">
                  <span style="font-size:0.62rem; letter-spacing:0.24em; text-transform:uppercase; color:var(--clay);">{'02 · Fektetési geometria' if is_hu else '02 · Laying Geometry'}</span>
                  <span id="wasteReadout" class="tabular" style="font-size:0.72rem; color:rgba(231,224,212,0.55);"></span>
                </div>
                <div style="display:flex; align-items:center; gap:0.65rem; min-width:190px; flex:0 1 220px;">
                  <span style="font-size:0.58rem; letter-spacing:0.18em; text-transform:uppercase; color:rgba(231,224,212,0.4); white-space:nowrap;">{'Ráhagyás' if is_hu else 'Waste'}</span>
                  <input id="wasteRange" class="arch-range" type="range" min="5" max="25" value="15" />
                  <span id="wastePctTag" class="tabular" style="font-size:0.72rem; color:#e7e0d4; width:2.2rem; text-align:right;">15%</span>
                </div>
              </div>
              <div id="patternGrid" class="pat-grid"></div>
            </div>

            <!-- Band 3: Format Presets + Inline Technical Parameters -->
            <div class="atelier-panel atelier-panel--pad" style="flex:1; display:flex; flex-direction:column; justify-content:space-between; gap:0.95rem;">
              <div>
                <span style="display:block; font-size:0.62rem; letter-spacing:0.24em; text-transform:uppercase; color:var(--clay); margin-bottom:0.65rem;">{'03 · Formátum & csomag paraméterek' if is_hu else '03 · Format & Pack Parameters'}</span>
                <div id="formatChips" class="chip-row"></div>
              </div>
              <div class="arch-row-3" style="padding-top:0.75rem; border-top:1px solid rgba(231,224,212,0.08);">
                <div class="arch-field"><label for="packYield">{'Doboz / Csomag' if is_hu else 'Box / Pack'} (<span class="u-area">m²</span>)</label><input id="packYield" class="arch-input tabular" type="number" step="0.01" value="1.44" /></div>
                <div class="arch-field"><label for="extraParam" id="lblExtraParam">{'Fuga (mm)' if is_hu else 'Grout Joint (mm)'}</label><input id="extraParam" class="arch-input tabular" type="number" step="0.5" value="2.0" /></div>
                <div class="arch-field"><label for="unitPrice">{'Egységár' if is_hu else 'Unit Price'} (€/$)</label><input id="unitPrice" class="arch-input tabular" type="number" step="1" value="95" /></div>
              </div>
            </div>
          </div>

          <!-- RIGHT: FLUSH TOP-ALIGNED SMOKED ESPRESSO SPECIFICATION DOSSIER -->
          <aside class="spec-dossier" aria-live="polite">
            <div>
              <div class="dossier-head">
                <div style="display:flex; align-items:center; gap:0.7rem;">
                  <img src="/assets/brand/logo-mark-light.png" alt="Nami Home" style="height:26px; width:auto;" />
                  <div style="line-height:1.1;">
                    <span style="display:block; font-size:0.58rem; letter-spacing:0.24em; text-transform:uppercase; color:#b5987a; font-weight:500;">Specification Dossier</span>
                    <span id="dosDiscipline" style="display:block; font-size:0.68rem; letter-spacing:0.16em; text-transform:uppercase; color:rgba(231,224,212,0.55); margin-top:0.2rem;"></span>
                  </div>
                </div>
                <span class="tabular" style="font-size:0.58rem; letter-spacing:0.22em; text-transform:uppercase; color:rgba(231,224,212,0.4);">REF · 2026</span>
              </div>

              <div style="padding:0.9rem 0 0.85rem;">
                <h2 id="dosRoom" style="font-size:1.3rem; font-weight:300; letter-spacing:-0.015em; color:#e7e0d4;"></h2>
                <p id="dosSku" style="font-size:0.74rem; color:rgba(231,224,212,0.5); margin-top:0.2rem;"></p>
              </div>

              <div class="dossier-kpi">
                <div>
                  <p style="font-size:0.58rem; letter-spacing:0.22em; text-transform:uppercase; color:#b5987a; font-weight:500;">{'Pontos rendelési mennyiség' if is_hu else 'Exact Order Quantity'}</p>
                  <p style="margin-top:0.35rem; display:flex; align-items:baseline; gap:0.45rem;">
                    <span id="dosPrimaryVal" class="dossier-kpi__big tabular"></span>
                    <span id="dosPrimaryUnit" style="font-size:0.95rem; font-weight:300; color:rgba(231,224,212,0.58);"></span>
                  </p>
                </div>
                <div style="text-align:right;">
                  <p style="font-size:0.58rem; letter-spacing:0.2em; text-transform:uppercase; color:rgba(231,224,212,0.45);">{'Teljes mennyiség' if is_hu else 'Total Supply'}</p>
                  <p id="dosExactArea" class="tabular" style="font-size:1rem; font-weight:300; margin-top:0.3rem; color:#e7e0d4;"></p>
                </div>
              </div>

              <div style="padding-block:0.35rem;">
                <div class="dossier-row"><span id="row1L"></span><strong id="row1V" class="tabular"></strong></div>
                <div class="dossier-row"><span id="row2L"></span><strong id="row2V" class="tabular"></strong></div>
                <div class="dossier-row"><span id="row3L"></span><strong id="row3V" class="tabular"></strong></div>
                <div class="dossier-row"><span id="row4L"></span><strong id="row4V" class="tabular"></strong></div>
                <div class="dossier-row"><span id="row5L"></span><strong id="row5V" class="tabular"></strong></div>
              </div>
            </div>

            <div style="padding-top:0.85rem; border-top:1px solid rgba(231,224,212,0.1);">
              <div style="display:flex; justify-content:space-between; align-items:baseline;">
                <span style="font-size:0.64rem; letter-spacing:0.22em; text-transform:uppercase; color:rgba(231,224,212,0.5);">{'Becsült anyagkeret' if is_hu else 'Est. Material Budget'}</span>
                <strong id="dosBudget" class="tabular" style="font-size:1.45rem; font-weight:200; color:#d6cab9;"></strong>
              </div>

              <div style="margin-top:0.9rem; display:grid; gap:0.5rem;" class="no-print">
                <button type="button" class="btn btn--sand btn--sm" id="addToScheduleBtn" style="width:100%; padding-block:0.85rem;">{'+ Hozzáadás a projekthez' if is_hu else '+ Add to Project Schedule'}</button>
                <div style="display:grid; grid-template-columns:1fr 1fr; gap:0.5rem;">
                  <button type="button" class="btn btn--outline-white btn--sm" id="printSpecBtn" style="padding-block:0.6rem; font-size:0.66rem;">PDF Dossier</button>
                  <button type="button" class="btn btn--outline-white btn--sm" id="exportCsvBtn" style="padding-block:0.6rem; font-size:0.66rem;">CSV Export</button>
                </div>
              </div>

              <p style="margin-top:0.8rem; font-size:0.68rem; line-height:1.5; color:rgba(231,224,212,0.44);">
                <strong style="color:rgba(231,224,212,0.78); font-weight:500;">{'Stúdió tipp:' if is_hu else 'Studio Tip:'}</strong>
                {'Pontos vágáskiosztással átlagosan 10–15% kő- és burkolatveszteség spórolható meg.' if is_hu else 'Millimeter cut-plans & slab matching typically save 10–15% stone waste.'}
              </p>
            </div>
          </aside>
        </div>

        <!-- Consolidated Multi-Room Schedule -->
        <div id="schedule-section" style="margin-top:2.25rem; padding-top:1.75rem; border-top:1px solid var(--rule-dark);">
          <div style="display:flex; flex-wrap:wrap; justify-content:space-between; align-items:baseline; gap:1rem; margin-bottom:1rem;">
            <div style="display:flex; align-items:baseline; gap:1rem; flex-wrap:wrap;">
              <p class="label-caps" style="color:var(--clay);">{'Összesített anyaglista' if is_hu else 'Project Schedule'}</p>
              <h2 style="font-size:1.1rem; font-weight:300; color:#e7e0d4;">{'Helyiségenkénti, többmárkás megrendelés' if is_hu else 'Multi-Room, Multi-Brand Bill of Materials'}</h2>
            </div>
            <button type="button" class="btn btn--outline-white btn--sm no-print" id="clearScheduleBtn" style="padding:0.45rem 0.9rem; font-size:0.64rem;">{'Törlés' if is_hu else 'Clear'}</button>
          </div>
          <div class="bom-wrap">
            <table class="bom-table">
              <thead><tr><th>{'Helyiség' if is_hu else 'Space'}</th><th>{'Márka' if is_hu else 'Brand'}</th><th>{'Anyag / Spec' if is_hu else 'Material / Spec'}</th><th>{'Rendelendő' if is_hu else 'Order Qty'}</th><th>{'Segédanyag' if is_hu else 'Supplies'}</th><th style="text-align:right;">{'Ár' if is_hu else 'Budget'}</th></tr></thead>
              <tbody id="bomBody"></tbody>
              <tfoot id="bomFoot" hidden><tr style="background:rgba(231,224,212,0.03);"><td colspan="3" style="font-size:0.72rem;letter-spacing:0.18em;text-transform:uppercase;color:var(--light-75);">{'Összesen' if is_hu else 'Consolidated Total'}</td><td id="bomTotalItems" class="tabular"></td><td style="color:var(--light-55);">{'Rendelésre kész' if is_hu else 'Order Ready'}</td><td id="bomTotalBudget" class="tabular" style="text-align:right;font-size:1.05rem;color:#e7e0d4;"></td></tr></tfoot>
            </table>
          </div>
        </div>
      </div>
    </section>

    <!-- Multi-Brand Distributor Embed Section -->
    <section class="band-charcoal no-print" id="partner-embed" style="padding-block:4rem;">
      <div class="wrap grid-12">
        <div class="col-5">
          <p class="label-caps" style="color:var(--clay); margin-bottom:0.85rem;">{'Forgalmazóknak & Bemutatótermeknek' if is_hu else 'Multi-Brand Distributor Embed'}</p>
          <h2 class="display-md">{'Használd saját bemutatótermed nevével.' if is_hu else 'Co-brand for your showroom—free.'}</h2>
          <div class="arch-field" style="margin-top:1.75rem;">
            <label for="partnerNameInput">{'Bemutatóterem / Forgalmazó neve' if is_hu else 'Distributor / Showroom Name'}</label>
            <input id="partnerNameInput" class="arch-input" type="text" value="Atelier Surface &amp; Stone Budapest" />
          </div>
          <div style="margin-top:1.5rem; display:flex; flex-wrap:wrap; gap:0.75rem;">
            <button type="button" class="btn btn--sand btn--sm" id="previewPartnerBtn">{'Partner mód előnézet' if is_hu else 'Preview Showroom Mode'}</button>
            <button type="button" class="btn btn--outline-white btn--sm" id="copyEmbedBtn">{'Kód másolása' if is_hu else 'Copy Iframe Code'}</button>
          </div>
          <p id="copyEmbedStatus" style="margin-top:0.75rem; font-size:0.8rem; color:var(--clay);"></p>
        </div>
        <div class="col-7">
          <p class="label-caps" style="margin-bottom:0.5rem;">Iframe Embed</p>
          <pre class="code-block" id="embedCodeBox"></pre>
          <p class="label-caps" style="margin:1.25rem 0 0.5rem;">Showroom Link</p>
          <pre class="code-block" id="partnerLinkBox"></pre>
        </div>
      </div>
    </section>
    '''
    title = "Nami Studio Spec — Prémium Burkolat, Padló & Tapéta Anyagkalkulátor | Nami Home" if is_hu else "Nami Studio Spec — Tile, Stone, Floors & Wallpaper Material Estimator | Nami Home"
    desc = "Ingyenes, többmárkás belsőépítészeti burkolat-, kő-, padló- és tapétakalkulátor élő fektetési tervrajzzal és PDF specifikációval." if is_hu else "Free luxury architectural tile, stone, floors, and wallpaper estimator with live laying schematic, Metric/Imperial units, and multi-brand showroom mode."
    return render_shell('calculator', lang, title, desc, body, solid_header=True, extra_scripts='<script src="/calculator.js?v=9" defer></script>')



BUILDERS = {
    'home': page_home, 'about': page_about, 'projects': page_projects,
    'design_build': page_design_build, 'services': page_services,
    'process': page_process, 'calculator': page_calculator,
    'faq': page_faq, 'contact': page_contact,
}


def apply_base_path(html, base):
    if not base:
        return html
    import re
    b = '/' + base.strip('/')
    return re.sub(r'(\b(?:href|src|srcset|data-lightbox)=")/(?!/)', rf'\1{b}/', html)


def write_page(url_path, html, base=''):
    rel = url_path.strip('/')
    target = (ROOT / rel / 'index.html') if rel else (ROOT / 'index.html')
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(apply_base_path(html, base), encoding='utf-8')


def main():
    import sys
    base = ''
    if '--base' in sys.argv:
        i = sys.argv.index('--base')
        if i + 1 < len(sys.argv):
            base = sys.argv[i + 1]
    for key, en_p, hu_p, *_ in ROUTES:
        write_page(en_p, BUILDERS[key]('en'), base=base)
        write_page(hu_p, BUILDERS[key]('hu'), base=base)
    print(f'Rebuilt all 18 EN/HU pages (base="{base or "/"}")!')


if __name__ == '__main__':
    main()
