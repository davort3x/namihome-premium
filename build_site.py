#!/usr/bin/env python3
"""
Nami Home — Dark-Gallery Luxury Architectural Static Site Generator (EN/HU)
Combines Hungary's #1 luxury gallery choreography (gdesign.hu benchmark)
with Nami Home's unique turnkey moat (Architecture + 1:1 VR + Execution + In-House Carpentry),
Luca Thomson's new editorial portrait, all 46 Google Drive renders,
and the Multi-Brand Distributor Material Calculator.
"""
import json
import re
from pathlib import Path
from PIL import Image
import rcssmin
import rjsmin

ROOT = Path(__file__).resolve().parent
DOMAIN = 'https://namihome.design'
PHONE_DISPLAY = '+36 70 232 9444'
PHONE_HREF = 'tel:+36702329444'
WHATSAPP_HU = 'https://wa.me/36702329444?text=Szia%20Luca%2C%20bels%C5%91%C3%A9p%C3%ADt%C3%A9szeti%20projekt%20kapcs%C3%A1n%20%C3%ADrok.'
WHATSAPP_EN = 'https://wa.me/36702329444?text=Hello%20Luca%2C%20I%20would%20like%20to%20discuss%20an%20interior%20design%20project.'

ROUTES = [
    ('home',         '/',                      '/hu/',                           'Home',                 'Kezdőlap'),
    ('about',        '/about/',                '/hu/rolunk/',                    'Studio',               'Rólunk'),
    ('projects',     '/projects/',             '/hu/projektek/',                 'Projects',             'Munkáink'),
    ('services',     '/services/',             '/hu/szolgaltatasok/',            'Services',             'Szolgáltatások'),
    ('process',      '/process/',              '/hu/folyamat/',                  'Process',              'Folyamat'),
    ('calculator',   '/calculator/',           '/hu/anyagkalkulator/',           'Calculator',           'Kalkulátor'),
    ('calc_tile',    '/tile-calculator/',      '/hu/csempe-kalkulator/',         'Tile Calculator',      'Csempe kalkulátor'),
    ('calc_floor',   '/flooring-calculator/',  '/hu/parketta-kalkulator/',       'Flooring Calculator',  'Parketta kalkulátor'),
    ('calc_wp',      '/wallpaper-calculator/', '/hu/tapeta-kalkulator/',         'Wallpaper Calculator', 'Tapéta kalkulátor'),
    ('faq',          '/faq/',                  '/hu/gyik/',                      'FAQ',                  'GYIK'),
    ('contact',      '/contact/',              '/hu/kapcsolat/',                 'Contact',              'Kapcsolat'),
    ('privacy',      '/privacy/',              '/hu/adatkezeles/',               'Privacy Policy',       'Adatkezelés'),
]
ROUTE_MAP = {k: {'en': en, 'hu': hu, 'en_nav': en_n, 'hu_nav': hu_n} for k, en, hu, en_n, hu_n in ROUTES}

MANIFEST = json.loads((ROOT / 'assets/renders/manifest.json').read_text(encoding='utf-8'))
PHOTOS = {m['slug']: m for m in MANIFEST}
VILLA = 'Villa Diósd'

def photo_title(photo, lang):
    return photo['title_hu'] if lang == 'hu' else photo['title']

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

COVERAGE = {
    'en': 'Based in Budapest, we design interiors worldwide. We offer turnkey renovation and construction only in Hungary.',
    'hu': 'Budapesti stúdiónk a világ minden táján tervez otthonokat. Kivitelezést kizárólag Magyarországon vállalunk.'
}

FAQ_EN = [
    ("Does Nami Home only design interiors, or do you execute the renovation and build custom furniture too?",
     "We design interiors worldwide, from layouts and lighting plans to bespoke kitchens and cabinetry. In Hungary, we also manage the entire turnkey renovation in dedicated partnership with TMI Kft., and work with our master joiners to build and install the custom furniture."),
    ("How long does a 100–200 m² interior design and turnkey renovation project take?",
     "Interior design, a full-scale VR walkthrough and technical drawings typically take eight weeks. The renovation schedule depends on the size of the property and the scope of the work."),
    ("How do 1:1 VR walkthroughs prevent expensive construction mistakes?",
     "Renders show how a space will look; VR shows how it will feel at true human scale. Walking through your future rooms lets you verify ceiling heights, kitchen island clearances, storage ergonomics, and daylight before a single wall is moved."),
    ("Can Nami Home work on homes outside Budapest and Hungary?",
     COVERAGE['en'] + " For international projects, we review the design with you online and provide detailed drawings for your local contractors."),
    ("What makes your bespoke kitchens different from modular showroom brands?",
     "Modular brands force architecture into standard widths and filler strips. Because our interior designers produce millimeter-accurate shop drawings and oversee fabrication with our trusted master joiners, every stone island, concealed appliance wall, fluted oak door, and recessed lighting cove aligns flush to the millimeter."),
    ("How does the Material Calculator help multi-brand tile, stone, and flooring distributors?",
     "Nami Studio Spec is completely brand-agnostic and free. Multi-brand showrooms can open a co-branded link (?partner=DistributorName) or embed it on their website to calculate exact boxes, pattern waste (diagonal, herringbone, French chevron), adhesive, grout, and wallpaper repeat drops across multi-room orders."),
    ("How is Nami Home’s interior design and turnkey renovation pricing structured?",
     "Every commission is scoped transparently after our complimentary 30-minute consultation based on total floor area (m²), architectural complexity, and whether you choose Design + 1:1 VR only or full Turnkey Design & Build. Interior design is quoted as a clear fixed studio fee per project phase, and before any demolition begins you receive an itemized renovation and bespoke joinery budget—eliminating open-ended surprises during construction."),
    ("When is the best time to hire an interior designer—before buying or during shell-and-core construction?",
     "The earlier you bring us in, the more budget and rework you save. Ideally, contact us before closing on a property or before your developer locks electrical, HVAC, and plumbing points. Reviewing the floor plan early lets us optimize spatial flow, kitchen island placement, concealed curtain tracks, and lighting circuits before walls are closed—preventing costly demolition later."),
    ("Do you work on both new-build family homes and full renovations of historic Budapest apartments?",
     "Yes. We design interiors for new homes, including the 200 m² Villa Diósd. In Hungary we also renovate existing homes, from historic Budapest apartments to holiday homes by Lake Balaton."),
    ("What happens during the complimentary 30-minute consultation, and what should I prepare?",
     "It is a relaxed, zero-obligation conversation with Luca Thomson—via video call or at our Budapest studio. We review your floor plan (even a rough developer PDF or phone sketch is enough), discuss how you live, your target timeline, and desired aesthetic direction. Within 48 hours, you receive a tailored scope proposal, clear 8-week design roadmap, and next steps."),
    ("How do material procurement, bespoke joinery quality control, and renovation warranties work?",
     "We manage the entire specification and ordering schedule—coordinating natural stone slabs, Italian porcelain, European oak parquet, architectural lighting, and sanitary ware through trusted multi-brand distributors with exact cut-plans so nothing is over-ordered or delayed. Every bespoke kitchen and wardrobe is built from our millimeter shop drawings under direct design supervision, and turnkey renovation work in Hungary is executed with our dedicated partner TMI Kft. (18 years of technical and facilities management experience) with formal EU/Hungarian contractual workmanship warranties.")
]

FAQ_HU = [
    ("A Nami Home csak belsőépítészeti tervezést végez, vagy a kivitelezést és az egyedi bútorokat is vállaljátok?",
     "Világszerte vállalunk belsőépítészeti tervezést az alaprajztól és a világítástól az egyedi bútorokig. Magyarországon a teljes kulcsrakész kivitelezést stratégiai partnerünkkel, a TMI Kft.-vel közösen valósítjuk meg, az egyedi bútorokat pedig bevált mesterasztalosainkkal készítjük el és építjük be."),
    ("Mennyi ideig tart egy 100–200 m²-es belsőépítészeti tervezés és kulcsrakész felújítás?",
     "A belsőépítészeti tervezés, az 1:1 arányú VR-bejárás és a kiviteli tervek elkészítése általában nyolc hetet vesz igénybe. A kivitelezés időtartama az ingatlan méretétől és a tervezett munkák összetettségétől függ."),
    ("Hogyan előzi meg az 1:1 VR bejárás a költséges helyszíni hibákat?",
     "A látványterv megmutatja, hogyan fog kinézni a tér; a VR megmutatja, milyen benne élni. Valódi léptékben ellenőrizheted a belmagasságot, a konyhasziget arányait és a fényeket még a bontás előtt."),
    ("Vállaltok projekteket Budapesten és Magyarországon kívül is?",
     COVERAGE['hu'] + " Külföldi projektek esetén online egyeztetünk, és részletes terveket készítünk a helyi szakembereknek."),
    ("Miben más egy egyedi Nami Home konyha a moduláris konyhákhoz képest?",
     "A moduláris konyhák kötött elemekhez és takarólécekhez kényszerítik a teret. Mi milliméterpontos gyártmánytervek alapján, bevált mesterasztalos partnereinkkel készíttetjük és felügyeljük a kivitelezést, így minden kősziget, rejtett gépfal és lamellás front tökéletesen illeszkedik."),
    ("Hogyan segíti a Nami Studio Spec Anyagkalkulátor a több márkát forgalmazó bemutatótermeket?",
     "A kalkulátor teljesen márka-független és ingyenes. A több burkolat-, kő-, parketta- vagy tapétamárkát forgalmazó bemutatótermek saját nevükkel (?partner=Bemutatóterem) vagy weboldalukba ágyazva számolhatják ki a pontos dobozszámot, fektetési ráhagyást, ragasztót és fugát."),
    ("Mennyibe kerül a belsőépítészeti tervezés és a kulcsrakész kivitelezés — hogyan épül fel a díjazás?",
     "Minden projektet az ingyenes 30 perces konzultáció után, az alapterület (m²), a műszaki komplexitás és a választott csomag (csak tervezés + 1:1 VR vagy teljes kulcsrakész megvalósítás) alapján árazunk be. A belsőépítészeti tervezés fix, előre rögzített díjjal, mérföldkövekre bontva zajlik; a bontás megkezdése előtt pedig tételes kivitelezési és egyedi asztalos költségvetést kapsz — rejtett tételek és kellemetlen meglepetések nélkül."),
    ("Mikor érdemes bevonni a lakberendezőt — már lakásvásárlás előtt vagy szerkezetkész állapotban?",
     "Minél korábban, annál több felesleges bontást és költséget spórolsz meg. Ideális esetben már ingatlanvásárlás előtt, vagy még azelőtt keress minket, hogy a kivitelező rögzítené a válaszfalakat, a víz-, gépészeti és elektromos kiállásokat. Így a konyhasziget, a rejtett karnisok és a világítási körök pontosan a végleges bútorozáshoz igazodnak."),
    ("Új építésű családi házakkal és régebbi budapesti polgári lakások teljes felújításával is foglalkoztok?",
     "Igen. Új építésű családi házak belső tereit is megtervezzük, ahogy a 200 m²-es diósdi villánál tettük. Magyarországon meglévő otthonok teljes felújítását is vállaljuk, a budapesti polgári lakásoktól a balatoni nyaralókig."),
    ("Mi történik az első, ingyenes 30 perces konzultáción, és mivel érdemes készülnöm?",
     "Ez egy kötetlen, kötelezettségmentes beszélgetés Luca Thomsonnal videóhívásban vagy budapesti találkozón. Elég, ha elhozod a meglévő alaprajzot (akár kivitelezői PDF-et vagy telefonos fotót), néhány inspirációt és a tervezett időkeretet. Átbeszéljük az életviteledet és a lehetőségeket, majd 48 órán belül személyre szabott javaslatot és ütemtervet küldünk."),
    ("Hogyan működik az anyagbeszerzés, az egyedi asztalosmunka ellenőrzése és a garancia?",
     "Teljes körűen koordináljuk a burkolatok, természetes kőlapok, parketták, lámpák és szaniterek mennyiségi kiírását és ütemezett rendelését megbízható többmárkás forgalmazókon keresztül — pontos vágáskiosztással, hogy ne legyen felesleges ráfizetés vagy csúszás. Az egyedi konyhák és bútorok milliméterpontos gyártmányterveink alapján, folyamatos műszaki felügyeletünkkel készülnek, a magyarországi kulcsrakész kivitelezést pedig stratégiai partnerünkkel, a 18 éves műszaki tapasztalattal rendelkező TMI Kft.-vel valósítjuk meg, szerződéses garanciával.")
]


GOOGLE_REVIEWS_URL = "https://share.google/bmUVHpj2d66oqykCl"

CLIENT_REVIEWS = [
    {
        "author": "Dorka Fügedi",
        "hu": "Nagyon elégedett vagyok a Nami Home munkájával! Már az első egyeztetéstől kezdve segítőkészek, figyelmesek és profik voltak. Minden részletre odafigyeltek, az elképzeléseimet maximálisan figyelembe vették, és rengeteg hasznos ötletet is kaptam tőlük. A végeredmény gyönyörű, igényes és praktikus lett. Jó szívvel ajánlom mindenkinek, aki megbízható belsőépítészt keres!",
        "en": "I am thrilled with Nami Home’s work. From the very first consultation they were helpful, attentive, and professional. They paid attention to every detail, fully respected my vision, and brought so many useful ideas. The final result is beautiful, refined, and practical. I wholeheartedly recommend them to anyone looking for a reliable interior designer."
    },
    {
        "author": "Zsófia Nyitrai",
        "hu": "Nagyon örülök, hogy őt választottam. Végig kedves, türelmes és figyelmes volt, mindig meghallgatta az elképzeléseimet, és rengeteg remek ötlettel segített. Fantasztikus ízlése van, olyan otthont tervezett, ami nemcsak gyönyörű, hanem igazán tükrözi a személyiségünket is. Jó szívvel ajánlom mindenkinek!",
        "en": "I am so glad I chose her. Throughout the entire process she was kind, patient, and attentive, always listening to my ideas and offering wonderful suggestions. She has fantastic taste and designed a home that is not only beautiful, but truly reflects our personality. I warmly recommend her to everyone."
    },
    {
        "author": "Szonja Sziklási",
        "hu": "Nagyon jó volt együtt dolgozni, együtt megálmodni a terveimet. Tele van új ötlettel, amik nekem eszembe se jutottak. Szívből ajánlom mindenkinek, aki egy klassz, stílusos és nem tucat házat szeretne. Nem mellesleg nagyon hamar elkészültek a tervek, mert ahogy ő is mondta, ilyenkor csak „rám” koncentrál.",
        "en": "It was a joy working together and shaping my plans side by side. She is full of fresh ideas that would never have occurred to me. I wholeheartedly recommend her to anyone who wants a stylish, one-of-a-kind home rather than something cookie-cutter. The plans were also delivered remarkably quickly, because—just as she promised—she focused solely on my project."
    },
    {
        "author": "Zsófi Bíró",
        "hu": "Csak ajánlani tudom! Nagyon kreatív, igényes és figyelmes belsőépítész, aki valóban odafigyel az ügyfelei elképzeléseire. Gyönyörű, harmonikus tereket alkot, a közös munka pedig végig gördülékeny és kellemes. Szívből ajánlom mindenkinek!",
        "en": "I cannot recommend her enough! A deeply creative, meticulous, and attentive interior designer who truly listens to her clients’ vision. She creates beautiful, harmonious spaces, and working together was seamless and pleasant from start to finish."
    },
]


def base_graph(lang):
    is_hu = lang == 'hu'
    return [
        {
            "@type": "WebSite",
            "@id": f"{DOMAIN}/#website",
            "url": f"{DOMAIN}/hu/" if is_hu else f"{DOMAIN}/",
            "name": "Nami Home",
            "inLanguage": "hu" if is_hu else "en",
            "publisher": {"@id": f"{DOMAIN}/#organization"}
        },
        {
            "@type": "Organization",
            "@id": f"{DOMAIN}/#organization",
            "name": "Nami Home",
            "url": f"{DOMAIN}/",
            "email": "info@namihome.hu" if is_hu else "info@namihome.design",
            "telephone": "+36-70-232-9444",
            "logo": f"{DOMAIN}/assets/brand/logo-full-light.png",
            "founder": {
                "@type": "Person",
                "name": "Luca Thomson",
                "jobTitle": "Alapító & Vezető Tervező" if is_hu else "Founder & Lead Interior Designer",
                "image": f"{DOMAIN}/assets/team/luca.jpg"
            },
            "sameAs": [
                "https://www.instagram.com/namihome_design",
                "https://www.facebook.com/p/NAMI-Home-Design-61589428475579/",
                "https://www.linkedin.com/in/namihome",
                "https://www.pinterest.com/namihomedesign",
                "https://namihome.hu/",
                GOOGLE_REVIEWS_URL
            ]
        },
        {
            "@type": "HomeAndConstructionBusiness",
            "@id": f"{DOMAIN}/#studio",
            "name": "Nami Home — Lakberendezés, Kulcsrakész Kivitelezés & Egyedi Konyhák" if is_hu else "Nami Home — Interior Design, Turnkey Execution & Bespoke Joinery",
            "url": f"{DOMAIN}/hu/" if is_hu else f"{DOMAIN}/",
            "image": f"{DOMAIN}/assets/renders/open-plan-living-with-primavera-oak-5.jpg",
            "email": "info@namihome.hu" if is_hu else "info@namihome.design",
            "telephone": "+36-70-232-9444",
            "priceRange": "$$$",
            "address": {"@type": "PostalAddress", "addressLocality": "Budapest", "addressCountry": "HU"},
            "areaServed": {"@type": "Country", "name": "Hungary"},
            "aggregateRating": {
                "@type": "AggregateRating",
                "ratingValue": "5.0",
                "reviewCount": str(len(CLIENT_REVIEWS)),
                "bestRating": "5",
                "worstRating": "1"
            },
            "review": [
                {
                    "@type": "Review",
                    "author": {"@type": "Person", "name": r["author"]},
                    "reviewRating": {"@type": "Rating", "ratingValue": "5", "bestRating": "5", "worstRating": "1"},
                    "reviewBody": r["hu"] if is_hu else r["en"]
                }
                for r in CLIENT_REVIEWS
            ]
        },
        {
            "@type": "Service",
            "name": "Belsőépítészeti tervezés" if is_hu else "Interior Design",
            "provider": {"@id": f"{DOMAIN}/#organization"},
            "areaServed": "Worldwide"
        }
    ]


def render_shell(route_key, lang, title, description, body_html, extra_graph=None, solid_header=False, preload_hero=False, extra_scripts='', hu_only_path=None, og_image=None):
    is_hu = lang == 'hu'
    if hu_only_path:
        canonical = DOMAIN + hu_only_path
        en_switch = '/'
        hu_switch = hu_only_path
        crumb_name = 'SketchUp + VR Kurzus'
        hreflang_tags = f'  <link rel="alternate" hreflang="hu" href="{canonical}" />'
    else:
        r = ROUTE_MAP[route_key]
        canonical = DOMAIN + r[lang]
        en_url = DOMAIN + r['en']
        hu_url = DOMAIN + r['hu']
        en_switch = r['en']
        hu_switch = r['hu']
        crumb_name = r['hu_nav'] if is_hu else r['en_nav']
        hreflang_tags = f'''  <link rel="alternate" hreflang="en" href="{en_url}" />
  <link rel="alternate" hreflang="hu" href="{hu_url}" />
  <link rel="alternate" hreflang="x-default" href="{en_url}" />'''

    graph = base_graph(lang)
    if route_key != 'home':
        home_url = f"{DOMAIN}/hu/" if is_hu else f"{DOMAIN}/"
        graph.append({
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Kezdőlap" if is_hu else "Home", "item": home_url},
                {"@type": "ListItem", "position": 2, "name": crumb_name, "item": canonical}
            ]
        })
    if extra_graph:
        graph.extend(extra_graph)
    json_ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2)

    # Top nav keeps a clean 5-link luxury exhibition hierarchy (NO course or privacy in top header)
    top_keys = ['home', 'about', 'projects', 'services', 'calculator']
    calc_keys = {'calculator', 'calc_tile', 'calc_floor', 'calc_wp'}
    nav_html = "".join(
        f'<a href="{ROUTE_MAP[k]["hu" if is_hu else "en"]}"{" class=\"is-active\"" if (k == route_key or (k == "calculator" and route_key in calc_keys)) else ""}>{ROUTE_MAP[k]["hu_nav" if is_hu else "en_nav"]}</a>'
        for k in top_keys
    )
    mob_keys = ['home', 'about', 'projects', 'services', 'process', 'calculator', 'faq', 'contact']
    mob_html = "".join(
        f'<a href="{ROUTE_MAP[k]["hu" if is_hu else "en"]}">{ROUTE_MAP[k]["hu_nav" if is_hu else "en_nav"]}</a>'
        for k in mob_keys
    )
    footer_keys = [k for k, *_ in ROUTES if k != 'privacy']

    preload_tag = (
        '<link rel="preload" as="image" href="/assets/renders/open-plan-living-with-primavera-oak-5.webp" type="image/webp" fetchpriority="high" />\n  '
        if preload_hero else ''
    )

    hu_footer_course = (
        '<li><a href="/hu/kurzus/" data-track="course_cta_click" data-track-label="footer_hu">SketchUp + VR Kurzus (Tervezőknek)</a></li>'
        if is_hu else ''
    )

    og_img_url = DOMAIN + (og_image or '/assets/renders/open-plan-living-with-primavera-oak-5.jpg')
    wa_href = WHATSAPP_HU if is_hu else WHATSAPP_EN

    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <meta name="description" content="{description}" />
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1" />
  <meta name="theme-color" content="#11100e" />
  <meta name="apple-mobile-web-app-capable" content="yes" />
  <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent" />
  <meta name="apple-mobile-web-app-title" content="Nami Spec" />
  <link rel="icon" type="image/png" href="/assets/brand/favicon.png" />
  <link rel="apple-touch-icon" href="/assets/brand/favicon.png" />
  <link rel="manifest" href="/manifest.webmanifest" />

  <link rel="canonical" href="{canonical}" />
{hreflang_tags}
  <link rel="alternate" type="text/markdown" title="Nami Home AI Index" href="{DOMAIN}/llms.txt" />

  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="Nami Home" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{description}" />
  <meta property="og:url" content="{canonical}" />
  <meta property="og:image" content="{og_img_url}" />
  <meta property="og:locale" content="{'hu_HU' if is_hu else 'en_US'}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:image" content="{og_img_url}" />

  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@200;300;400;500;600&display=swap" rel="stylesheet" />
  {preload_tag}<link rel="stylesheet" href="/styles.min.css?v=32" />
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag('consent', 'default', {{
      ad_storage: 'denied',
      ad_user_data: 'denied',
      ad_personalization: 'denied',
      analytics_storage: 'denied',
      wait_for_update: 500
    }});
    gtag('js', new Date());
    gtag('config', 'G-CKWW4WPLB7', {{ anonymize_ip: true }});
  </script>
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-CKWW4WPLB7"></script>
  <script type="application/ld+json">
{json_ld}
  </script>
</head>
<body>
  <a class="skip-link" href="#main">{'Ugrás a tartalomhoz' if is_hu else 'Skip to main content'}</a>

  <header class="site-header{' is-solid' if solid_header else ''}" id="siteHeader">
    <div class="header-inner">
      <a href="{'/hu/' if is_hu else '/'}" class="brand-logo" aria-label="Nami Home Design">
        <svg class="brand-lockup" viewBox="0 0 510.24 128" width="175.395" height="44" aria-hidden="true" focusable="false">
          <svg width="72" height="128" viewBox="0 0 72 128" overflow="hidden">
            <image href="/assets/brand/logo-horizontal-light.png" width="424" height="128" />
          </svg>
          <svg x="116" width="394.24" height="128" viewBox="116 22 308 100" overflow="hidden">
            <image href="/assets/brand/logo-horizontal-light.png" width="424" height="128" />
          </svg>
        </svg>
      </a>

      <nav class="header-nav" aria-label="{'Fő navigáció' if is_hu else 'Primary navigation'}">
        {nav_html}
      </nav>

      <div class="header-right">
        <button type="button" class="header-cta-btn" data-open-booking>{'Kapcsolat' if is_hu else 'Consultation'}</button>
        <div class="lang-switch" aria-label="Language">
          <a href="{hu_switch}" class="{'is-active' if is_hu else ''}" hreflang="hu">HU</a>
          <span class="lang-switch__sep">|</span>
          <a href="{en_switch}" class="{'is-active' if not is_hu else ''}" hreflang="en">EN</a>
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
        <img src="/assets/brand/logo-full-light.png" alt="Nami Home" class="footer-logo" width="60" height="54" loading="lazy" />
        <p style="margin-top:1.15rem; max-width:22rem; font-size:0.9rem; color:var(--light-55); line-height:1.7;">
          {COVERAGE[lang]}
        </p>
      </div>
      <div>
        <p class="label-caps">{'Navigáció' if is_hu else 'Navigation'}</p>
        <ul class="footer-list">
          {"".join(f'<li><a href="{ROUTE_MAP[k]["hu" if is_hu else "en"]}">{ROUTE_MAP[k]["hu_nav" if is_hu else "en_nav"]}</a></li>' for k in footer_keys)}
          {hu_footer_course}
        </ul>
      </div>
      <div>
        <p class="label-caps">{'Kapcsolat' if is_hu else 'Connect'}</p>
        <ul class="footer-list">
          <li>Budapest, {'Magyarország' if is_hu else 'Hungary'}</li>
          <li><a href="{PHONE_HREF}">{PHONE_DISPLAY}</a></li>
          <li><a href="{wa_href}" target="_blank" rel="noopener noreferrer">WhatsApp (Luca Thomson)</a></li>
          <li><a href="mailto:{'info@namihome.hu' if is_hu else 'info@namihome.design'}">{'info@namihome.hu' if is_hu else 'info@namihome.design'}</a></li>
          <li><a href="https://www.instagram.com/namihome_design" target="_blank" rel="noopener noreferrer">Instagram</a></li>
          <li><a href="https://www.facebook.com/p/NAMI-Home-Design-61589428475579/" target="_blank" rel="noopener noreferrer">Facebook</a></li>
          <li><a href="https://www.pinterest.com/namihomedesign" target="_blank" rel="noopener noreferrer">Pinterest</a></li>
          <li><a href="https://www.linkedin.com/in/namihome" target="_blank" rel="noopener noreferrer">LinkedIn</a></li>
          <li><a href="/llms.txt">AI Index (llms.txt)</a></li>
        </ul>
      </div>
    </div>
    <div class="wrap footer-bar">
      <p>© 2026 Nami Home. {'Minden jog fenntartva.' if is_hu else 'All rights reserved.'} · <a href="{'/hu/adatkezeles/' if is_hu else '/privacy/'}" style="text-decoration:underline; text-underline-offset:3px;">{'Adatkezelési tájékoztató (GDPR)' if is_hu else 'Privacy & Cookie Policy (GDPR)'}</a></p>
      <p>{'Belsőépítészet · Kulcsrakész kivitelezés · Egyedi konyhák & asztalosmunka' if is_hu else 'Interior Design · Turnkey Execution · Bespoke Kitchens & Joinery'}</p>
    </div>
  </footer>

  <!-- Consultation Modal -->
  <div class="modal" id="bookingModal" role="dialog" aria-modal="true" aria-labelledby="bkTitle">
    <div class="modal__box">
      <button type="button" class="modal__close" data-close-modal aria-label="Close">×</button>
      <p class="label-caps label-caps--dark" style="margin-bottom:1rem;">{'Ingyenes · 30 perc · Tervezés 8 hét alatt' if is_hu else 'Complimentary · 30 Minutes · 8-Week Design'}</p>
      <h2 id="bkTitle" class="display-md" style="color:var(--ink);">{'Kezdjük el a projekted.' if is_hu else 'Let’s discuss your residence.'}</h2>
      <p style="margin-top:1rem; color:var(--ink-muted); font-size:0.95rem;">
        {'Foglalj online videóhívást vagy budapesti stúdió-találkozót, vagy írj közvetlenül Lucának WhatsApp-on a ' + PHONE_DISPLAY + ' számon.' if is_hu else 'Schedule a video call or Budapest studio meeting, or message Luca directly on WhatsApp at ' + PHONE_DISPLAY + '.'}
      </p>
      <div class="modal-actions">
        <a href="https://calendly.com/namihome-info/30min" target="_blank" rel="noopener noreferrer" class="btn btn--dark-solid">{'Időpont foglalása (Calendly)' if is_hu else 'Book a Call (Calendly)'}</a>
        <a href="{wa_href}" target="_blank" rel="noopener noreferrer" class="btn btn--dark">WhatsApp · {PHONE_DISPLAY}</a>
        <a href="{'/hu/kapcsolat/' if is_hu else '/contact/'}" class="btn btn--dark">{'Üzenet küldése' if is_hu else 'Send us a message'}</a>
      </div>
    </div>
  </div>

  <!-- Fullscreen Museum Lightbox -->
  <div class="modal" id="lightboxModal" role="dialog" aria-modal="true" aria-label="Gallery preview">
    <button type="button" class="modal__close" data-close-modal aria-label="{'Bezárás' if is_hu else 'Close'}" style="color:var(--paper-pure); border-color:rgba(246,242,234,0.35);">×</button>
    <button type="button" class="lb-nav lb-nav--prev" id="lbPrev" aria-label="{'Előző kép' if is_hu else 'Previous'}">‹</button>
    <div class="modal__lightbox">
      <img id="lightboxImg" src="data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7" alt="{VILLA}" width="1588" height="991" style="max-height:80vh; width:auto; margin-inline:auto; object-fit:contain;" />
      <div style="margin-top:1rem; display:flex; justify-content:space-between; align-items:center; gap:1rem; font-size:0.78rem; letter-spacing:0.18em; text-transform:uppercase; color:var(--light-75);">
        <span id="lightboxCap"></span>
        <span id="lightboxCounter" class="tabular"></span>
      </div>
    </div>
    <button type="button" class="lb-nav lb-nav--next" id="lbNext" aria-label="{'Következő kép' if is_hu else 'Next'}">›</button>
  </div>

  <script src="/app.min.js?v=28" defer></script>
  {extra_scripts}
</body>
</html>'''


def reviews_band(is_hu):
    stars_label = '5 csillag az 5-ből' if is_hu else '5 out of 5 stars'
    source_label = 'Google · 5.0' if is_hu else 'Google · Translated'
    cards = []
    for r in CLIENT_REVIEWS:
        quote = r['hu'] if is_hu else r['en']
        cards.append(f'''
          <article class="review-card">
            <div>
              <p class="review-card__stars" aria-label="{stars_label}">★★★★★</p>
              <blockquote class="review-card__quote">“{quote}”</blockquote>
            </div>
            <div class="review-card__meta">
              <p class="review-card__author">{r['author']}</p>
              <span class="review-card__source">{source_label}</span>
            </div>
          </article>''')
    cards_html = "".join(cards)
    return f'''
    <!-- 6. Quiet-Luxury Verified Google Client Reviews -->
    <section class="band-dark reveal" aria-label="{'Ügyfeleink értékelései' if is_hu else 'Client Reviews'}" style="border-bottom:1px solid var(--rule-dark);">
      <div class="wrap">
        <div class="reviews-head">
          <div>
            <p class="label-caps" style="margin-bottom:0.85rem;">{'Google Értékelések · 5.0 ★' if is_hu else 'Google Reviews · 5.0 ★'}</p>
            <h2 class="display-md">{'Ügyfeleink mondták.' if is_hu else 'Client words.'}</h2>
          </div>
          <a href="{GOOGLE_REVIEWS_URL}" target="_blank" rel="noopener noreferrer" class="btn btn--outline-white">{'Google profil megtekintése' if is_hu else 'Read on Google'}</a>
        </div>
        <div class="reviews-grid">
          {cards_html}
        </div>
      </div>
    </section>'''


def tmi_partner_band(is_hu):
    metrics = [
        ("18", "év épületüzemeltetési és műszaki tapasztalat" if is_hu else "years in facilities & technical management"),
        ("212 000 m²" if is_hu else "212,000 m²", "kezelt és felügyelt ingatlanterület" if is_hu else "square metres under active management"),
        ("5 000" if is_hu else "5,000", "egyedi munkamegbízás évente" if is_hu else "individual work orders a year"),
        ("3 000+" if is_hu else "3,000+", "műszaki javítás és karbantartás évente" if is_hu else "repairs & technical interventions a year"),
    ]
    cells = "".join(
        f'''<div class="partner-metric">
              <p class="partner-metric__num tabular">{num}</p>
              <p class="partner-metric__lbl">{lbl}</p>
            </div>'''
        for num, lbl in metrics
    )
    return f'''
    <section class="band-dark reveal" aria-label="{'Kivitelező partnerünk: TMI Kft.' if is_hu else 'Dedicated Execution Partner: TMI Kft.'}" style="border-bottom:1px solid var(--rule-dark);">
      <div class="wrap grid-12" style="align-items:center;">
        <div class="col-5">
          <p class="label-caps" style="color:#b5987a; margin-bottom:1rem;">{'Stratégiai Kivitelező Partner · Magyarország' if is_hu else 'Dedicated Execution Partner · Hungary'}</p>
          <h2 class="display-md">TMI Kft.</h2>
          <p style="margin-top:1.35rem; color:var(--light-75); font-size:0.98rem; line-height:1.78; max-width:44ch;">
            {'Magyarországi kulcsrakész kivitelezéseinket stratégiai partnerünkkel, a TMI Kft.-vel közösen valósítjuk meg. A Nami Home vezeti a tervezést, az 1:1 VR-bejárást és a művészeti felügyeletet — a TMI Kft. pedig közel két évtizedes műszaki, épületüzemeltetési és kivitelezési hátterével garantálja az iparági szintű precizitást, az átlátható ütemezést és a hosszú távú megbízhatóságot.' if is_hu else 'In Hungary, our turnkey renovations and site execution are delivered in dedicated partnership with TMI Kft. Nami Home leads the interior design, 1:1 VR walkthroughs, and creative direction—while TMI Kft. brings nearly two decades of institutional technical and facilities management discipline, rigorous scheduling, and long-term accountability.'}
          </p>
        </div>
        <div class="col-7">
          <div class="partner-metrics">
            {cells}
          </div>
        </div>
      </div>
    </section>'''


def closing_cta_band(is_hu):
    wa_href = WHATSAPP_HU if is_hu else WHATSAPP_EN
    return f'''
    <section class="band-charcoal cta-particles-band" style="text-align:center;">
      <canvas class="cta-particles-canvas" data-nami-particles="portal" aria-hidden="true"></canvas>
      <div class="wrap">
        <p class="label-caps" style="justify-content:center; margin-bottom:1.5rem;">{'Kapcsolat' if is_hu else 'Commission'}</p>
        <h2 class="display-lg">{'Van egy ötleted?' if is_hu else 'Have a residence in mind?'}</h2>
        <p style="margin:1.75rem auto 0; max-width:36rem; color:var(--light-75); font-size:1.05rem;">
          {'Egy ingyenes, 30 perces konzultáción átbeszéljük az alaprajzot, az elképzeléseidet és a tervezés következő lépéseit.' if is_hu else 'In a complimentary 30-minute consultation, we’ll review your floor plan, discuss your ideas and outline the next steps.'}
        </p>
        <div class="btn-pair btn-pair--center" style="margin-top:2.75rem;">
          <button type="button" class="btn btn--white" data-open-booking>{'Kapcsolatfelvétel' if is_hu else 'Book Consultation'}</button>
          <a href="{wa_href}" target="_blank" rel="noopener noreferrer" class="btn btn--outline-white">WhatsApp · {PHONE_DISPLAY}</a>
        </div>
      </div>
    </section>'''


def page_home(lang):
    is_hu = lang == 'hu'
    lookbook = [
        ('open-plan-living-with-primavera-oak-5', 'Nappali és étkező' if is_hu else 'Open-plan living'),
        ('modern-oak-kitchen-with-stone-island-22', 'Egyedi konyha' if is_hu else 'Bespoke kitchen'),
        ('floating-staircase-with-mirror-and-glass-rail-11', 'Lépcsőház' if is_hu else 'Stairwell'),
        ('bathroom-1', 'Fürdőszoba' if is_hu else 'Bathroom'),
        ('oval-dining-room-with-ring-chandelier-11', 'Étkező' if is_hu else 'Dining room'),
        ('halo3', 'Hálószoba' if is_hu else 'Bedroom'),
    ]
    lookbook = [(slug, cat, photo_title(PHOTOS[slug], lang), VILLA) for slug, cat in lookbook]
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
    <!-- Ceremonial Architectural Preloader (50vh Single-Line Hairline Emblem + Frosted Blur Dissolve) -->
    <div class="preloader" id="preloader" aria-hidden="true">
      <div class="preloader__stage">
        <svg class="preloader__svg" viewBox="-36 -28 216 316" fill="none" aria-hidden="true">
          <!-- Architectural drafting datum lines & compass arcs -->
          <g class="pre-guides">
            <line pathLength="1" x1="71.5" y1="-22" x2="71.5" y2="282" />
            <line pathLength="1" x1="-30" y1="157.5" x2="174" y2="157.5" />
            <line pathLength="1" x1="3" y1="-10" x2="3" y2="270" class="is-faint" />
            <line pathLength="1" x1="140" y1="-10" x2="140" y2="270" class="is-faint" />
            <line pathLength="1" x1="-18" y1="3" x2="162" y2="3" class="is-faint" />
            <line pathLength="1" x1="-18" y1="256" x2="162" y2="256" class="is-faint" />
            <circle pathLength="1" cx="67" cy="67" r="64" class="is-arc" />
            <circle pathLength="1" cx="76" cy="89" r="64" class="is-arc" />
            <circle pathLength="1" cx="3" cy="226" r="64" class="is-arc" />
            <circle pathLength="1" cx="140" cy="226" r="64" class="is-arc" />
          </g>
          <!-- Secondary 3D offset architectural depth lines -->
          <g class="pre-depth pre-depth--far" transform="translate(8 6)">
            <path pathLength="1" class="s1" d="M 3 153 L 3 67 A 64 64 0 0 1 67 3 L 67 89 A 64 64 0 0 1 3 153 Z" />
            <path pathLength="1" class="s2" d="M 76 25 A 64 64 0 0 1 140 89 L 140 153 A 64 64 0 0 1 76 89 Z" />
            <path pathLength="1" class="s3" d="M 76 226 A 64 64 0 0 1 140 162 L 140 256 L 76 256 Z" />
            <path pathLength="1" class="s4" d="M 67 256 L 3 256 L 3 162 A 64 64 0 0 1 67 226 Z" />
          </g>
          <g class="pre-depth pre-depth--mid" transform="translate(4 3)">
            <path pathLength="1" class="s1" d="M 3 153 L 3 67 A 64 64 0 0 1 67 3 L 67 89 A 64 64 0 0 1 3 153 Z" />
            <path pathLength="1" class="s2" d="M 76 25 A 64 64 0 0 1 140 89 L 140 153 A 64 64 0 0 1 76 89 Z" />
            <path pathLength="1" class="s3" d="M 76 226 A 64 64 0 0 1 140 162 L 140 256 L 76 256 Z" />
            <path pathLength="1" class="s4" d="M 67 256 L 3 256 L 3 162 A 64 64 0 0 1 67 226 Z" />
          </g>
          <!-- Primary continuous single-line architectural stroke -->
          <g class="pre-single">
            <path pathLength="1" class="s1" d="M 3 153 L 3 67 A 64 64 0 0 1 67 3 L 67 89 A 64 64 0 0 1 3 153 Z" />
            <path pathLength="1" class="s2" d="M 76 25 A 64 64 0 0 1 140 89 L 140 153 A 64 64 0 0 1 76 89 Z" />
            <path pathLength="1" class="s3" d="M 76 226 A 64 64 0 0 1 140 162 L 140 256 L 76 256 Z" />
            <path pathLength="1" class="s4" d="M 67 256 L 3 256 L 3 162 A 64 64 0 0 1 67 226 Z" />
          </g>
        </svg>
        <div class="preloader__lockup">
          <svg class="preloader__wordmark" viewBox="-4 -4 282 76" fill="none" aria-hidden="true">
            <g class="pre-wm-depth" transform="translate(3 2.5)">
              <path pathLength="1" class="w1" d="M 0 64.5 L 0 1.5 A 26 26 0 0 1 26 27.5 L 26 64.5 Z" />
              <path pathLength="1" class="w2" d="M 29 1.5 L 54 1.5 L 54 64.5 A 25 25 0 0 1 29 39.5 Z" />
              <path pathLength="1" class="w3" d="M 68 64.5 L 68 27.5 A 26 26 0 0 1 94 1.5 L 94 38.5 A 26 26 0 0 1 68 64.5 Z" />
              <path pathLength="1" class="w4" d="M 96 1.5 A 26 26 0 0 1 122 27.5 L 122 64.5 A 26 26 0 0 1 96 38.5 Z" />
              <path pathLength="1" class="w5" d="M 133 64.5 L 133 27.5 A 26 26 0 0 1 159 1.5 L 159 38.5 A 26 26 0 0 1 133 64.5 Z" />
              <path pathLength="1" class="w6" d="M 161 1.5 A 21.5 21.5 0 0 1 182.5 23 A 21.5 21.5 0 0 1 204 1.5 L 204 43 A 21.5 21.5 0 0 1 161 43 Z" />
              <path pathLength="1" class="w7" d="M 206 1.5 A 26 26 0 0 1 232 27.5 L 232 64.5 A 26 26 0 0 1 206 38.5 Z" />
              <path pathLength="1" class="w8" d="M 245 64.5 L 245 1.5 A 25 25 0 0 1 270 26.5 L 270 64.5 Z" />
            </g>
            <g class="pre-wm-front">
              <path pathLength="1" class="w1" d="M 0 64.5 L 0 1.5 A 26 26 0 0 1 26 27.5 L 26 64.5 Z" />
              <path pathLength="1" class="w2" d="M 29 1.5 L 54 1.5 L 54 64.5 A 25 25 0 0 1 29 39.5 Z" />
              <path pathLength="1" class="w3" d="M 68 64.5 L 68 27.5 A 26 26 0 0 1 94 1.5 L 94 38.5 A 26 26 0 0 1 68 64.5 Z" />
              <path pathLength="1" class="w4" d="M 96 1.5 A 26 26 0 0 1 122 27.5 L 122 64.5 A 26 26 0 0 1 96 38.5 Z" />
              <path pathLength="1" class="w5" d="M 133 64.5 L 133 27.5 A 26 26 0 0 1 159 1.5 L 159 38.5 A 26 26 0 0 1 133 64.5 Z" />
              <path pathLength="1" class="w6" d="M 161 1.5 A 21.5 21.5 0 0 1 182.5 23 A 21.5 21.5 0 0 1 204 1.5 L 204 43 A 21.5 21.5 0 0 1 161 43 Z" />
              <path pathLength="1" class="w7" d="M 206 1.5 A 26 26 0 0 1 232 27.5 L 232 64.5 A 26 26 0 0 1 206 38.5 Z" />
              <path pathLength="1" class="w8" d="M 245 64.5 L 245 1.5 A 25 25 0 0 1 270 26.5 L 270 64.5 Z" />
            </g>
          </svg>
          <span class="preloader__word">HOME DESIGN</span>
        </div>
      </div>
    </div>

    <!-- 1. 100vh Full-Bleed SketchUp Lines -> Clay -> Render 3D Orbit Hero -->
    <section class="hero-cinema hero-cinema--drafting" aria-label="Hero showcase">
      <div class="hero-slides">
        <div class="hero-slide is-active" data-slide-title="{VILLA} · {lookbook[0][1]}" data-cam="a">
          <div class="hero-slide__stage">
            <img class="hero-layer hero-layer--clay" src="/assets/renders/open-plan-living-with-primavera-oak-5.jpg" alt="" aria-hidden="true" decoding="async" />
            <img class="hero-layer hero-layer--final" src="/assets/renders/open-plan-living-with-primavera-oak-5.jpg" alt="{lookbook[0][2]} — {VILLA}" fetchpriority="high" decoding="sync" />
            <svg class="hero-layer hero-layer--sketch" viewBox="0 0 1280 800" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
              <g class="g-shell">
                <path pathLength="1" d="M 60 0 L 60 800 M 438 0 L 438 560 M 892 0 L 892 800" />
                <path pathLength="1" d="M 0 192 L 1060 192 M 0 510 L 580 510 M 520 462 L 1280 462" />
                <path pathLength="1" d="M 60 192 L 438 242 L 438 492 L 60 510 Z" />
                <path pathLength="1" d="M 0 92 L 60 192 L 60 510 L 0 516" />
                <path pathLength="1" d="M 432 0 L 348 118 L 356 122 L 444 0" />
                <path pathLength="1" d="M 526 280 L 576 266 L 892 224 L 892 480 L 576 472 L 526 462 Z" />
                <path pathLength="1" d="M 0 715 L 102 510 M 0 765 L 102 548 L 102 510" />
              </g>
              <g class="g-arch">
                <path pathLength="1" d="M 178 240 L 352 262 L 352 435 L 178 442 Z" />
                <path pathLength="1" d="M 127 308 L 127 375 M 395 322 L 395 376" />
                <path pathLength="1" d="M 438 352 L 492 284 L 512 286 L 456 368" />
                <path pathLength="1" d="M 442 290 L 516 296 M 440 306 L 508 310 M 440 322 L 496 325 M 440 338 L 484 340 M 440 354 L 474 355" />
                <path pathLength="1" d="M 738 286 L 892 272 L 892 352 L 738 358 Z" />
                <path pathLength="1" d="M 594 404 L 844 406 L 844 500 L 748 504 L 748 418 L 594 414 Z" />
                <path pathLength="1" d="M 694 342 L 722 342 L 722 404 L 694 404 Z" />
                <path pathLength="1" d="M 0 112 L 58 205 M 0 218 L 58 268 M 0 320 L 58 340 M 0 412 L 58 414" />
                <path pathLength="1" d="M 966 178 L 966 446 M 996 170 L 994 448 M 1026 164 L 1024 452 M 1064 152 L 1062 452 M 1106 144 L 1106 456" />
              </g>
              <g class="g-detail">
                <ellipse pathLength="1" cx="294" cy="434" rx="118" ry="16" />
                <path pathLength="1" d="M 272 448 L 252 534 Q 294 544 338 534 L 316 448" />
                <path pathLength="1" d="M 122 436 Q 150 426 176 438 L 174 476 L 130 482 Z M 134 482 L 126 556 M 170 480 L 178 548" />
                <path pathLength="1" d="M 206 444 Q 258 438 308 444 L 304 494 L 210 494 Z M 214 494 L 208 566 M 288 494 L 292 566" />
                <path pathLength="1" d="M 358 438 Q 396 432 432 440 L 428 486 L 364 488 Z M 370 488 L 366 550 M 418 486 L 424 548" />
                <ellipse pathLength="1" cx="792" cy="72" rx="118" ry="56" />
                <ellipse pathLength="1" cx="792" cy="96" rx="112" ry="48" />
                <ellipse pathLength="1" cx="308" cy="284" rx="68" ry="18" />
                <path pathLength="1" d="M 244 166 L 244 276 M 372 184 L 372 278" />
                <path pathLength="1" d="M 650 306 L 768 292 L 768 308 L 650 320 Z" />
                <path pathLength="1" d="M 442 800 C 402 680 510 568 725 562 C 895 558 1035 612 1105 680" />
                <ellipse pathLength="1" cx="812" cy="618" rx="132" ry="52" />
                <path pathLength="1" d="M 680 618 C 680 688 738 712 812 712 C 886 712 944 686 944 618" />
                <path pathLength="1" d="M 672 560 C 674 468 712 452 740 452 C 768 452 802 468 806 560" />
                <path pathLength="1" d="M 854 552 C 852 496 878 468 916 468 L 1280 482 M 880 554 L 1110 614 L 1280 564" />
                <path pathLength="1" d="M 884 800 C 878 688 906 634 956 638 C 1020 644 1148 694 1280 742" />
              </g>
              <g class="g-dims">
                <path pathLength="1" d="M 60 156 L 438 156 M 54 162 L 66 150 M 432 162 L 444 150" />
                <path pathLength="1" d="M 926 192 L 926 480 M 920 198 L 932 186 M 920 486 L 932 474" />
                <path pathLength="1" d="M 594 532 L 844 532 M 588 538 L 600 526 M 838 538 L 850 526" />
              </g>
              <g class="cad-labels">
                <text x="172" y="145">4 800 MM · LIVING SALON</text>
                <text x="940" y="340" transform="rotate(90 940 340)">H = 2 850 MM</text>
                <text x="632" y="549">STONE ISLAND · 3 200</text>
              </g>
            </svg>
          </div>
        </div>
        <div class="hero-slide" data-slide-title="{VILLA} · {lookbook[1][1]}" data-cam="b">
          <div class="hero-slide__stage">
            <img class="hero-layer hero-layer--clay" src="/assets/renders/modern-oak-kitchen-with-stone-island-22.jpg" alt="" aria-hidden="true" fetchpriority="low" decoding="async" />
            <img class="hero-layer hero-layer--final" src="/assets/renders/modern-oak-kitchen-with-stone-island-22.jpg" alt="{lookbook[1][2]} — {VILLA}" fetchpriority="low" decoding="async" />
            <svg class="hero-layer hero-layer--sketch" viewBox="0 0 1280 800" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
              <g class="g-shell">
                <path pathLength="1" d="M 55 150 L 55 660 L 0 676 M 400 0 L 400 600 M 1178 0 L 1178 720" />
                <path pathLength="1" d="M 400 220 L 600 265 L 1178 122 L 1178 656 L 920 595" />
                <path pathLength="1" d="M 342 252 L 400 220 L 400 568 L 342 548 Z" />
                <path pathLength="1" d="M 596 244 L 1006 122 L 1008 134 L 598 250 Z" />
                <path pathLength="1" d="M 55 230 L 332 274 M 55 516 C 185 502 285 496 310 518 C 312 536 220 554 55 572" />
              </g>
              <g class="g-arch">
                <path pathLength="1" d="M 662 286 L 1028 224 L 1028 376 L 662 384 Z" />
                <path pathLength="1" d="M 735 274 L 735 382 M 812 262 L 812 380 M 892 248 L 892 378 M 964 236 L 964 377" />
                <path pathLength="1" d="M 1028 160 L 1028 622 M 1102 142 L 1102 640 M 600 356 L 642 356 L 642 464 L 600 464 Z" />
                <path pathLength="1" d="M 642 452 L 1028 474 M 920 512 L 1028 526 M 920 558 L 1028 574" />
                <path pathLength="1" d="M 424 476 L 592 462 L 920 492 L 792 542 Z" />
                <path pathLength="1" d="M 792 542 L 920 492 L 920 692 L 792 800 Z" />
                <path pathLength="1" d="M 424 476 L 792 542 L 792 800 L 424 622 Z" />
                <path pathLength="1" d="M 284 268 L 236 402 M 212 284 L 318 296 M 202 310 L 302 320 M 192 338 L 288 346 M 184 366 L 274 372 M 58 430 L 182 430 M 58 456 L 184 456 M 58 482 L 188 482" />
              </g>
              <g class="g-detail">
                <ellipse pathLength="1" cx="628" cy="124" rx="26" ry="12" />
                <path pathLength="1" d="M 520 282 L 758 224 L 778 236 L 778 268 L 540 314 L 520 304 Z" />
                <path pathLength="1" d="M 556 142 L 556 276 M 586 154 L 586 268 M 712 96 L 712 234" />
                <path pathLength="1" d="M 588 518 Q 666 534 726 536 L 724 584 Q 658 588 594 568 Z" />
                <ellipse pathLength="1" cx="678" cy="614" rx="68" ry="26" />
                <path pathLength="1" d="M 596 576 L 568 800 M 664 636 L 664 800 M 740 626 L 756 786 M 582 720 L 748 726" />
                <path pathLength="1" d="M 476 496 Q 536 508 584 510 L 582 548 Q 532 552 482 536 Z" />
                <ellipse pathLength="1" cx="550" cy="574" rx="54" ry="22" />
                <path pathLength="1" d="M 484 544 L 460 726 M 522 592 L 518 764 M 586 588 L 600 718" />
                <path pathLength="1" d="M 392 482 Q 442 490 478 494 L 474 524 L 398 514 Z M 398 516 L 380 668 M 426 548 L 418 696" />
                <path pathLength="1" d="M 776 446 L 776 406 Q 786 394 794 408 L 794 432" />
                <path pathLength="1" d="M 556 472 L 622 466 L 696 474 L 632 482 Z" />
              </g>
              <g class="g-dims">
                <path pathLength="1" d="M 424 446 L 920 462 M 418 452 L 430 440 M 914 468 L 926 456" />
                <path pathLength="1" d="M 662 200 L 1028 142 M 656 206 L 668 194 M 1022 148 L 1034 136" />
              </g>
              <g class="cad-labels">
                <text x="580" y="446">MONOLITHIC STONE ISLAND</text>
                <text x="774" y="158">FLUTED OAK · HIDDEN PANTRY</text>
              </g>
            </svg>
          </div>
        </div>
        <div class="hero-slide" data-slide-title="{VILLA} · {lookbook[2][1]}" data-cam="a">
          <div class="hero-slide__stage">
            <img class="hero-layer hero-layer--clay" src="/assets/renders/floating-staircase-with-mirror-and-glass-rail-11.jpg" alt="" aria-hidden="true" fetchpriority="low" decoding="async" />
            <img class="hero-layer hero-layer--final" src="/assets/renders/floating-staircase-with-mirror-and-glass-rail-11.jpg" alt="{lookbook[2][2]} — {VILLA}" fetchpriority="low" decoding="async" />
            <svg class="hero-layer hero-layer--sketch" viewBox="0 0 1280 800" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
              <g class="g-shell">
                <path pathLength="1" d="M 262 110 L 262 586 L 0 660" />
                <path pathLength="1" d="M 374 234 L 470 222 L 548 250 L 548 504 L 470 516 L 374 508 Z" />
                <path pathLength="1" d="M 1068 0 L 1068 576 L 1280 744" />
                <path pathLength="1" d="M 1160 0 L 1160 800 M 1200 0 L 1200 800" />
                <path pathLength="1" d="M 604 0 L 604 500 M 730 0 L 730 500 M 898 0 L 898 540" />
              </g>
              <g class="g-arch">
                <path pathLength="1" d="M 0 58 L 200 138 L 200 540 L 0 578" />
                <path pathLength="1" d="M 390 278 L 452 268 L 452 472 L 390 468 Z" />
                <path pathLength="1" d="M 358 34 L 842 326 L 1046 314" />
                <path pathLength="1" d="M 596 516 L 854 352 L 960 352 L 1046 314" />
                <path pathLength="1" d="M 818 282 L 1252 246 L 1252 288 L 842 326 Z" />
                <path pathLength="1" d="M 358 34 L 454 4 L 484 36 L 404 68 Z" />
                <path pathLength="1" d="M 412 68 L 512 46 L 540 76 L 462 104 Z" />
                <path pathLength="1" d="M 468 104 L 584 88 L 610 120 L 522 142 Z" />
                <path pathLength="1" d="M 526 142 L 664 132 L 686 168 L 594 186 Z" />
                <path pathLength="1" d="M 624 196 L 758 176 L 774 212 L 686 230 Z" />
                <path pathLength="1" d="M 730 226 L 842 214 L 850 250 L 760 264 Z" />
                <path pathLength="1" d="M 562 496 L 630 496 L 630 482 L 562 482 Z M 602 468 L 672 468 L 672 454 L 602 454 Z M 644 440 L 716 440 L 716 426 L 644 426 Z M 686 410 L 762 410 L 762 396 L 686 396 Z M 730 378 L 808 378 L 808 364 L 730 364 Z" />
              </g>
              <g class="g-detail">
                <path pathLength="1" d="M 560 500 C 460 520 472 572 608 594 C 742 616 864 610 898 580 C 920 560 912 532 894 508" />
                <path pathLength="1" d="M 498 552 L 498 578 C 510 612 648 634 786 626 C 858 622 908 604 912 576 L 912 554" />
                <path pathLength="1" d="M 496 544 C 396 570 398 648 564 684 C 742 722 944 714 1018 656 C 1054 628 1018 576 962 544" />
                <path pathLength="1" d="M 420 606 L 420 652 C 446 704 640 742 848 738 C 962 736 1034 706 1034 656 L 1034 622" />
                <path pathLength="1" d="M 566 516 L 566 334 L 680 248 M 626 112 L 896 20" />
              </g>
              <g class="g-dims">
                <path pathLength="1" d="M 1010 246 L 1010 544 M 1004 252 L 1016 240 M 1004 550 L 1016 538" />
                <path pathLength="1" d="M 420 762 L 1034 762 M 414 768 L 426 756 M 1028 768 L 1040 756" />
              </g>
              <g class="cad-labels">
                <text x="1024" y="405" transform="rotate(90 1024 405)">RISE · 3 050 MM</text>
                <text x="615" y="782">ILLUMINATED PLINTH · GLASS RAIL</text>
              </g>
            </svg>
          </div>
        </div>
        <div class="hero-slide" data-slide-title="{VILLA} · {lookbook[3][1]}" data-cam="b">
          <div class="hero-slide__stage">
            <img class="hero-layer hero-layer--clay" src="/assets/renders/bathroom-1.jpg" alt="" aria-hidden="true" fetchpriority="low" decoding="async" />
            <img class="hero-layer hero-layer--final" src="/assets/renders/bathroom-1.jpg" alt="{lookbook[3][2]} — {VILLA}" fetchpriority="low" decoding="async" />
            <svg class="hero-layer hero-layer--sketch" viewBox="0 0 1280 800" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
              <g class="g-shell">
                <path pathLength="1" d="M 210 0 L 210 800 M 744 114 L 744 652 M 784 134 L 784 624" />
                <path pathLength="1" d="M 744 114 L 892 0 M 442 146 L 744 206 M 442 544 L 744 514" />
                <path pathLength="1" d="M 784 134 L 876 78 L 876 520 L 784 560 Z" />
                <path pathLength="1" d="M 876 0 L 876 516 L 1280 546" />
              </g>
              <g class="g-arch">
                <path pathLength="1" d="M 104 0 Q 176 42 210 86 M 0 220 Q 124 240 210 274 M 0 476 Q 112 478 210 462 M 96 800 Q 168 764 210 714" />
                <path pathLength="1" d="M 268 0 L 442 16 L 442 724 L 268 768 Z" />
                <path pathLength="1" d="M 612 72 L 744 114 L 744 646 L 612 674 Z" />
                <path pathLength="1" d="M 442 356 L 612 366 M 442 406 L 612 406" />
                <path pathLength="1" d="M 442 544 L 612 522 L 612 598 L 442 624 Z" />
                <path pathLength="1" d="M 794 522 L 892 504 L 1280 578 L 1280 622 L 794 548 Z" />
                <path pathLength="1" d="M 794 548 L 1280 622 L 1280 800 L 794 726 Z" />
                <path pathLength="1" d="M 794 640 L 1280 732" />
                <path pathLength="1" d="M 1042 0 L 1042 430 M 1148 0 L 1148 432 M 1042 224 L 1148 214 M 1042 326 L 1148 318" />
              </g>
              <g class="g-detail">
                <path pathLength="1" d="M 304 4 L 304 758 M 342 8 L 342 748 M 380 12 L 380 738 M 414 14 L 414 730" />
                <path pathLength="1" d="M 644 82 L 644 666 M 678 92 L 678 658 M 712 104 L 712 652" />
                <ellipse pathLength="1" cx="942" cy="536" rx="86" ry="18" />
                <ellipse pathLength="1" cx="1186" cy="588" rx="92" ry="22" />
                <path pathLength="1" d="M 928 492 L 928 476 Q 944 468 978 468" />
                <ellipse pathLength="1" cx="744" cy="576" rx="52" ry="16" />
                <path pathLength="1" d="M 692 576 L 692 678 Q 744 706 796 678 L 796 576" />
                <path pathLength="1" d="M 402 800 C 470 726 574 706 664 714 C 760 722 838 756 888 800" />
              </g>
              <g class="g-dims">
                <path pathLength="1" d="M 268 48 L 744 48 M 262 54 L 274 42 M 738 54 L 750 42" />
                <path pathLength="1" d="M 762 114 L 762 646 M 756 120 L 768 108 M 756 652 L 768 640" />
              </g>
              <g class="cad-labels">
                <text x="415" y="38">WALK-IN DOUBLE SHOWER · FLUTED GLASS</text>
                <text x="774" y="385" transform="rotate(90 774 385)">H = 2 600 MM</text>
              </g>
            </svg>
          </div>
        </div>
      </div>
      <div class="hero-draft-grid" aria-hidden="true"></div>
      <div class="hero-vignette" aria-hidden="true"></div>

      <div class="hero-center">
        <p class="label-caps hero-specialties"><span>{'Belsőépítészet · Kivitelezés' if is_hu else 'Interior Design · Turnkey Execution'}</span><span>{'Egyedi asztalosmunkák' if is_hu else 'Bespoke Joinery'}</span></p>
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
        <span>Budapest · {'Magyarország' if is_hu else 'Hungary'}</span>
        <span>{'info@namihome.hu' if is_hu else 'info@namihome.design'}</span>
      </div>
      <div class="hero-scroll-cue" aria-hidden="true">
        <span>{'Görgess' if is_hu else 'Scroll'}</span>
        <div class="hero-scroll-cue__line"></div>
      </div>
      <a href="{'/hu/projektek/' if is_hu else '/projects/'}" class="hero-corner-right" id="heroSlideLabel">{VILLA} · {lookbook[0][1]}</a>
    </section>

    <!-- 2. Stark 50/50 Warm Alabaster Split — Studio & Founder Luca Thomson -->
    <section class="split-50 reveal">
      <div class="split-50__text">
        <p class="label-caps label-caps--dark">{'Rólunk · Stúdió' if is_hu else 'About · The Studio'}</p>
        <h2 class="display-md">{'Minden tér egy' if is_hu else 'Every space built'} <strong style="font-weight:500;">{'teljes megvalósítás.' if is_hu else 'without compromise.'}</strong></h2>
        <p class="split-50__copy">
          {'A világ bármely pontján legyen is az otthonod, budapesti stúdiónkban megtervezzük, és VR-ban már a kivitelezés előtt bejárhatod. Magyarországon a teljes felújítást és az egyedi bútorok elkészítését is vállaljuk.' if is_hu else 'From our Budapest studio, we design homes worldwide. Explore each room at full scale in VR before work begins. In Hungary, we also manage the renovation and make bespoke furniture with our joinery partners.'}
        </p>
        <blockquote class="split-50__quote">
          {'„Amikor a tervezés, a kivitelezés és az egyedi bútorgyártás egyetlen kézben marad, a kész otthon pontosan olyan időtálló és nyugodt lesz, mint a terv.”' if is_hu else '“When design, site execution, and bespoke joinery are held under one studio standard, nothing is ever lost between the vision and the finished home.”'}
        </blockquote>
        <div class="btn-pair" style="max-width:30rem; margin-top:0.5rem;">
          <a href="{'/hu/rolunk/' if is_hu else '/about/'}" class="btn btn--dark">{'Ismerj meg minket' if is_hu else 'Meet the Studio'}</a>
          <a href="{'/hu/szolgaltatasok/' if is_hu else '/services/'}" class="btn btn--dark-solid">{'Szolgáltatásaink' if is_hu else 'Explore Services'}</a>
        </div>
      </div>
      <div class="split-50__media">
        <img src="/assets/team/luca.jpg" alt="Luca Thomson — {'Alapító és vezető tervező' if is_hu else 'Founder & Lead Interior Designer'}, Nami Home" width="750" height="937" loading="lazy" />
        <div class="split-50__caption">
          <span>Luca Thomson</span>
          <span>{'Alapító & Vezető Tervező' if is_hu else 'Founder & Lead Interior Designer'}</span>
        </div>
      </div>
    </section>

    <!-- 3. Obsidian Seamless Lookbook Showcase (gap: 0, Hover-Only Metadata) -->
    <section class="band-dark" style="padding-bottom:0;">
      <div class="wrap lookbook-head">
        <div>
          <p class="label-caps" style="margin-bottom:0.85rem;">{'Portfólió · 46 Látványterv' if is_hu else 'Portfolio · 46 Curated Renders'}</p>
          <h2 class="display-md">{'Kiemelt tereink.' if is_hu else 'Featured spaces.'}</h2>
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
          <p class="stat-cell__num tabular">8 {'hét' if is_hu else 'wk'}</p>
          <p class="stat-cell__lbl">{'Teljes Tervezés & VR' if is_hu else 'Full Design & 1:1 VR'}</p>
        </div>
        <div class="stat-cell">
          <p class="stat-cell__num tabular">{len(MANIFEST)}</p>
          <p class="stat-cell__lbl">{'Látványterv · Villa Diósd' if is_hu else 'Villa Diósd renders'}</p>
        </div>
        <div class="stat-cell">
          <p class="stat-cell__num tabular">100%</p>
          <p class="stat-cell__lbl">{'Egyedi Bútor & Konyha' if is_hu else 'Bespoke Kitchens & Joinery'}</p>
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
            {'Mielőtt egyetlen fal megmozdulna vagy kőlapot vágnánk, járd körbe otthonod valódi 1:1 méretarányban. Ellenőrizd a konyhasziget közlekedőit, a belmagasságot és a természetes fényeket — budapesti stúdiónkban vagy távolról, a világ bármely pontjáról.' if is_hu else 'Before a single wall moves or a slab of stone is cut, step inside your future residence at true 1:1 human scale. Test kitchen clearances, ceiling heights, and natural light—in our Budapest studio or online from anywhere in the world.'}
          </p>
          <div style="margin-top:2.25rem;">
            <button type="button" class="btn btn--outline-white" data-open-booking>{'VR bemutató kérése' if is_hu else 'Book a VR Preview'}</button>
          </div>
        </div>
        <div class="vr-frame">
          <img src="/assets/renders/halo3.jpg" alt="{photo_title(PHOTOS['halo3'], lang)} — {VILLA}" loading="lazy" />
        </div>
      </div>
    </section>

    <!-- 5. Warm Alabaster 3-Pillar Moat + Quiet Bridge to Distributor Calculator -->
    <section class="band-paper reveal">
      <div class="wrap">
        <div class="grid-12" style="align-items:end; margin-bottom:4.5rem;">
          <div class="col-7">
            <p class="label-caps label-caps--dark" style="margin-bottom:1rem;">{'Egyetlen felelős stúdió' if is_hu else 'One Studio · Total Accountability'}</p>
            <h2 class="display-md">{'Tervezés, kivitelezés és egyedi konyhák egy kézben.' if is_hu else 'Interior design, site execution, and bespoke kitchens under one roof.'}</h2>
          </div>
          <p class="col-5" style="color:var(--ink-muted); font-size:1.05rem;">
            {COVERAGE[lang]}
          </p>
        </div>

        <div class="pillars-3">
          <article class="pillar">
            <div class="pillar__img"><img src="/assets/renders/oak-and-stone-modern-living-room-17.jpg" alt="{photo_title(PHOTOS['oak-and-stone-modern-living-room-17'], lang)} — {VILLA}" loading="lazy" /></div>
            <p class="label-caps label-caps--dark">01 · {'Tervezés & VR · 8 hét' if is_hu else 'Interior Design & VR · 8 Weeks'}</p>
            <h3 class="display-sm">{'Térszervezés & 1:1 VR séta' if is_hu else 'Spatial Design & 1:1 VR'}</h3>
          </article>
          <article class="pillar">
            <div class="pillar__img"><img src="/assets/renders/stone-island-kitchen-with-lounge-beyond-8.jpg" alt="{photo_title(PHOTOS['stone-island-kitchen-with-lounge-beyond-8'], lang)} — {VILLA}" loading="lazy" /></div>
            <p class="label-caps label-caps--dark">02 · {'Egyedi bútorok' if is_hu else 'Bespoke Joinery'}</p>
            <h3 class="display-sm">{'Egyedi konyhák & asztalosmunka' if is_hu else 'Custom Kitchens & Millwork'}</h3>
          </article>
          <article class="pillar">
            <div class="pillar__img"><img src="/assets/renders/smoky-glass-stair-in-modern-foyer-4.jpg" alt="{photo_title(PHOTOS['smoky-glass-stair-in-modern-foyer-4'], lang)} — {VILLA}" loading="lazy" /></div>
            <p class="label-caps label-caps--dark">03 · {'Kivitelezés' if is_hu else 'Turnkey Build'}</p>
            <h3 class="display-sm">{'Kulcsrakész megvalósítás' if is_hu else 'Full Site Execution'}</h3>
            <p class="pillar__partner">{'Kivitelező partner: TMI Kft. · 18 év szakmai háttér' if is_hu else 'Execution partner: TMI Kft. · 18 years of technical expertise'}</p>
          </article>
        </div>

        <!-- Subtle Editorial Bridge to Multi-Brand Distributor Calculator -->
        <div style="margin-top:5.5rem; padding-top:3.5rem; border-top:1px solid var(--rule-light);" class="grid-12">
          <div class="col-7">
            <p class="label-caps label-caps--dark" style="margin-bottom:0.85rem;">{'Nami Studio Spec · Többmárkás Anyagkalkulátor' if is_hu else 'Nami Studio Spec · Trade & Showroom Tool'}</p>
            <h2 class="display-sm">{'Burkolat-, kő-, parketta- és tapétakalkulátor forgalmazóknak és építkezőknek.' if is_hu else 'Precision Tile, Stone, Flooring & Wallpaper Calculator for Multi-Brand Distributors.'}</h2>
          </div>
          <div class="col-5 btn-pair" style="align-self:center;">
            <a href="{'/hu/anyagkalkulator/' if is_hu else '/calculator/'}" class="btn btn--dark-solid">{'Kalkulátor megnyitása' if is_hu else 'Launch Calculator'}</a>
            <a href="{'/hu/anyagkalkulator/#partner-embed' if is_hu else '/calculator/#partner-embed'}" class="btn btn--dark">{'Bemutatótermeknek' if is_hu else 'For Showrooms'}</a>
          </div>
        </div>
      </div>
    </section>

    {reviews_band(is_hu)}

    {closing_cta_band(is_hu)}
    '''
    title = "Nami Home — Luxus Belsőépítészet & Kivitelezés | Budapest" if is_hu else "Nami Home — Luxury Interior Design & Build | Budapest"
    desc = COVERAGE[lang]
    return render_shell('home', lang, title, desc, body, solid_header=False, preload_hero=True, og_image='/assets/renders/open-plan-living-with-primavera-oak-5.jpg')


def page_projects(lang):
    is_hu = lang == 'hu'
    wa_href = WHATSAPP_HU if is_hu else WHATSAPP_EN
    all_groups = [('all', f'All spaces ({len(MANIFEST)})', f'Összes tér ({len(MANIFEST)})', MANIFEST)] + ROOM_GROUPS
    tabs = "".join(
        f'<button type="button" class="room-tab{" is-active" if i == 0 else ""}" data-room-tab="{k}" aria-pressed="{"true" if i == 0 else "false"}">{hu_l if is_hu else en_l}</button>'
        for i, (k, en_l, hu_l, _) in enumerate(all_groups)
    )
    mid_bridge_html = f'''
          <div class="gallery-cta-bridge">
            <div style="max-width:44rem;">
              <p class="label-caps" style="color:#b5987a; margin-bottom:0.45rem;">{'8 hét tervezés & 1:1 VR' if is_hu else '8-Week Design & 1:1 VR'}</p>
              <p style="font-size:1.08rem; font-weight:300; color:#e7e0d4; line-height:1.55;">
                {'Hasonló otthont tervezel? Járd be 1:1 VR-ban még a bontás előtt — foglalj egy 30 perces ingyenes konzultációt.' if is_hu else 'Planning a residence like this? Walk through it in 1:1 VR before construction begins—book a complimentary 30-minute consultation.'}
              </p>
            </div>
            <div style="display:flex; flex-wrap:wrap; gap:0.75rem;">
              <button type="button" class="btn btn--sand btn--sm" data-open-booking>{'Ingyenes 30 perces konzultáció →' if is_hu else 'Free 30-Min Consultation →'}</button>
              <a href="{wa_href}" target="_blank" rel="noopener noreferrer" class="btn btn--outline-white btn--sm">WhatsApp</a>
            </div>
          </div>'''

    def render_tiles(group_key, items):
        out = []
        for idx, m in enumerate(items, 1):
            out.append(
                f'<div class="gallery-tile" tabindex="0" data-lightbox="/assets/renders/{m["slug"]}.jpg" data-caption="{photo_title(m, lang)} — {VILLA}"><picture><source srcset="/assets/renders/{m["slug"]}.webp" type="image/webp" /><img src="/assets/renders/{m["slug"]}.jpg" alt="{photo_title(m, lang)} — {VILLA}" loading="lazy" /></picture></div>'
            )
            if group_key == 'all' and idx == 12:
                out.append(mid_bridge_html)
        return "".join(out)

    panels = "".join(
        f'''<div class="gallery-duo-wide" data-room-panel="{k}"{"" if i == 0 else " hidden"}>
          {render_tiles(k, items)}
        </div>'''
        for i, (k, _, _, items) in enumerate(all_groups)
    )
    body = f'''
    <section class="hero-cinema" style="height:82vh; min-height:560px;">
      <div class="hero-slides">
        <div class="hero-slide is-active"><img src="/assets/renders/floating-staircase-with-mirror-and-glass-rail-11.jpg" alt="{photo_title(PHOTOS['floating-staircase-with-mirror-and-glass-rail-11'], lang)} — {VILLA}" fetchpriority="high" /></div>
      </div>
      <div class="hero-vignette"></div>
      <div class="hero-center" style="text-align:left; max-width:1440px; width:100%; padding-inline:clamp(1.25rem,4vw,4rem); align-self:flex-end; padding-bottom:4rem;">
        <p class="label-caps" style="margin-bottom:1rem;">{'Családi ház · Teljes belsőépítészet & egyedi bútorok' if is_hu else 'Private Residence · Complete Interior Design & Joinery'}</p>
        <h1 class="display-lg">{VILLA}</h1>
      </div>
    </section>

    <div class="wrap project-meta-bar">
      <div class="project-meta-cell"><p class="label-caps">{'Helyszín' if is_hu else 'Location'}</p><p style="margin-top:0.5rem;">Diósd, {'Magyarország' if is_hu else 'Hungary'}</p></div>
      <div class="project-meta-cell"><p class="label-caps">{'Alapterület' if is_hu else 'Area'}</p><p style="margin-top:0.5rem;" class="tabular">200 m² / 2,150 sq ft</p></div>
      <div class="project-meta-cell"><p class="label-caps">{'Tervezés' if is_hu else 'Design timeline'}</p><p style="margin-top:0.5rem;">{'8 hét' if is_hu else '8 weeks'}</p></div>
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
    gallery_graph = [
        {
            "@type": "ImageGallery",
            "name": "Diósd 200 m² Családi Ház — 46 Belsőépítészeti Látványterv" if is_hu else "Diósd 200 m² Residence — 46 Architectural Renders",
            "description": "Teljes belsőépítészet, 1:1 VR és egyedi konyha a Nami Home stúdiótól." if is_hu else "Complete interior design, 1:1 VR walkthrough, and bespoke kitchen joinery by Nami Home.",
            "creator": {"@id": f"{DOMAIN}/#organization"},
            "numberOfItems": len(MANIFEST)
        }
    ]
    title = "Diósd 200 m² Családi Ház (46 Látványterv) | Nami Home" if is_hu else "Diósd 200 m² Residence — 46 Renders | Nami Home"
    desc = "A Villa Diósd 46 látványterve a rejtett kamrás konyhától a beépített világítású lépcsőig." if is_hu else "Explore Villa Diósd in 46 renders, from the kitchen with a hidden pantry to the staircase with integrated lighting."
    return render_shell('projects', lang, title, desc, body, extra_graph=gallery_graph, solid_header=False, og_image='/assets/renders/floating-staircase-with-mirror-and-glass-rail-11.jpg')


def page_about(lang):
    is_hu = lang == 'hu'
    body = f'''
    <section class="page-hero-dark">
      <div class="wrap">
        <p class="label-caps" style="margin-bottom:1.25rem;">{'Stúdió · Rólunk' if is_hu else 'The Studio'}</p>
        <h1 class="display-lg" style="max-width:52rem;">{'Tervezők, kivitelezők és mesterasztalosok egyetlen asztalnál.' if is_hu else 'Interior designers, builders, and master carpenters around one table.'}</h1>
      </div>
    </section>

    <section class="band-paper reveal">
      <div class="wrap">
        <div class="grid-12" style="align-items:start;">
          <article class="col-6">
            <div style="aspect-ratio:4/5; overflow:hidden; background:var(--sand);">
              <img src="/assets/team/luca.jpg" alt="Luca Thomson — {'Alapító és vezető tervező' if is_hu else 'Founder & Lead Interior Designer'}" width="750" height="937" style="width:100%;height:100%;object-fit:cover;object-position:top center;" />
            </div>
            <h2 class="display-sm" style="margin-top:1.5rem;">Luca Thomson</h2>
            <p class="label-caps label-caps--dark" style="margin-top:0.35rem;">{'Alapító & Vezető Tervező' if is_hu else 'Founder & Lead Interior Designer'}</p>
          </article>
          <article class="col-6">
            <div style="aspect-ratio:4/5; overflow:hidden; background:var(--sand);">
              <img src="/assets/team/kata.webp" alt="Siklósi-Sziklási Kata — {'Lakberendező' if is_hu else 'Interior Designer'}" width="900" height="1350" style="width:100%;height:100%;object-fit:cover;object-position:top center;" loading="lazy" />
            </div>
            <h2 class="display-sm" style="margin-top:1.5rem;">Siklósi-Sziklási Kata</h2>
            <p class="label-caps label-caps--dark" style="margin-top:0.35rem;">{'Lakberendező' if is_hu else 'Interior Designer'}</p>
          </article>
        </div>
      </div>
    </section>
    {tmi_partner_band(is_hu)}
    {closing_cta_band(is_hu)}
    '''
    about_graph = [
        {
            "@type": "Person",
            "name": "Siklósi-Sziklási Kata",
            "jobTitle": "Lakberendező" if is_hu else "Interior Designer",
            "image": f"{DOMAIN}/assets/team/kata.webp",
            "worksFor": {"@id": f"{DOMAIN}/#organization"}
        }
    ]
    title = "Rólunk — Luca Thomson & Siklósi-Sziklási Kata | Nami Home" if is_hu else "Studio — Luca Thomson & Siklósi-Sziklási Kata | Nami Home"
    desc = "Luca Thomson és Siklósi-Sziklási Kata a Nami Home budapesti stúdiójából világszerte terveznek otthonokat." if is_hu else "Meet Luca Thomson and Siklósi-Sziklási Kata, the designers behind Nami Home, a Budapest studio working with clients worldwide."
    return render_shell('about', lang, title, desc, body, extra_graph=about_graph, solid_header=True, og_image='/assets/team/luca.jpg')


def page_services(lang):
    is_hu = lang == 'hu'
    commissions = [
        ("01",
         "Kulcsrakész rezidencia" if is_hu else "Turnkey Residence",
         "Magyarország · TMI Kft. partnerrel" if is_hu else "Hungary · With TMI Kft.",
         "/assets/renders/open-plan-living-with-primavera-oak-5.jpg",
         "Az alaprajztól a világításig minden részletet megtervezünk, majd VR-ban bejárhatod az otthonod. A magyarországi kivitelezést stratégiai partnerünkkel, a 18 éves műszaki tapasztalattal rendelkező TMI Kft.-vel valósítjuk meg." if is_hu else "We plan the layout and lighting, then walk you through your home in VR before work begins. Turnkey site execution in Hungary is delivered in dedicated partnership with TMI Kft., backed by 18 years of technical management experience."),
        ("02",
         "Egyedi bútorok" if is_hu else "Bespoke Kitchens & Joinery",
         "A konyhától a gardróbig" if is_hu else "From Kitchens to Wardrobes",
         "/assets/renders/modern-oak-kitchen-with-stone-island-22.jpg",
         "Magyarországon milliméterpontos gyártmányterveink alapján, bevált asztalos partnereinkkel valósítjuk meg az egyedi bútorokat." if is_hu else "We design each piece to fit your home. In Hungary, our joinery partners use our detailed drawings to build and install your bespoke furniture."),
        ("03",
         "Online belsőépítészeti tervezés" if is_hu else "Remote Interior Design",
         "Világszerte · 8 hét és 1:1 VR" if is_hu else "Worldwide · 8 Weeks & 1:1 VR",
         "/assets/renders/bathroom-1.jpg",
         "Online egyeztetünk, majd VR-ban közösen bejárjuk a megtervezett otthont. A részletes kiviteli és bútorterveket átadjuk a helyi szakembereknek." if is_hu else "Wherever you live, we review the design with you online, walk through your home together in VR and prepare detailed construction and furniture drawings for your local team.")
    ]
    commitments = [
        ("Ingyenes 30 perces konzultáció" if is_hu else "Complimentary 30-Minute Discovery",
         "Átlátható szakmai egyeztetés a térről, a költségkeretről és a reális ütemtervről." if is_hu else "Direct clarity on spatial potential, budget range, and realistic timeline before committing."),
        ("1:1 méretarányú VR bejárás" if is_hu else "True-Scale 1:1 VR Walkthrough",
         "Valódi arányokban járod be jövőbeli otthonodat még az első fal megmozdítása előtt." if is_hu else "Experience ceiling heights, stone textures, and daylight at human scale before demolition."),
        ("Milliméterpontos kiviteli & bútortervek" if is_hu else "Millimeter Construction & Millwork CAD",
         "Burkolatkiosztás, gépészeti és világítási tervek, valamint asztalos gyártmányrajzok." if is_hu else "Tile-cut elevations, lighting schedules, MEP rough-ins, and builder-ready joinery drawings."),
        ("Személyes vezető tervezői felügyelet" if is_hu else "Lead Designer Personal Oversight",
         "Luca Thomson és csapata végig személyesen felügyeli a minőséget az átadásig." if is_hu else "Luca Thomson leads every residence personally—no handing your home off to junior reps."),
        ("Természetes anyagbeszerzés" if is_hu else "Curated Natural Material Sourcing",
         "Kő, füstölt tölgy, parketta és egyedi felületek többmárkás bemutatótermi partneráron." if is_hu else "Travertine, European oak, parquet, and architectural surfaces sourced across top multi-brand showrooms."),
        ("Egyetlen felelős szerződés" if is_hu else "Single-Contract Accountability",
         "Egy ütemterv, egy minőségi mérce — nulla alvállalkozói egymásra mutogatás." if is_hu else "One studio, one schedule, one quality standard—eliminating friction between designer and builder.")
    ]

    comm_html = "".join(
        f'''<article class="pillar">
          <div class="pillar__img"><img src="{img}" alt="{title}" loading="lazy" /></div>
          <p class="label-caps label-caps--dark">{num} · {sub}</p>
          <h2 class="display-sm">{title}</h2>
          <p style="color:var(--ink-muted); font-size:0.95rem; line-height:1.7;">{desc}</p>
        </article>'''
        for num, title, sub, img, desc in commissions
    )
    commit_html = "".join(
        f'''<div style="padding:1.25rem 0; border-top:1px solid rgba(231,224,212,0.11); display:grid; gap:0.4rem;">
          <h3 style="font-size:1.05rem; font-weight:400; letter-spacing:-0.01em; color:#e7e0d4; display:flex; align-items:baseline; gap:0.65rem;">
            <span style="color:#b5987a; font-weight:300;">—</span><span>{t}</span>
          </h3>
          <p style="padding-left:1.55rem; font-size:0.88rem; color:rgba(231,224,212,0.56); line-height:1.65;">{d}</p>
        </div>'''
        for t, d in commitments
    )

    body = f'''
    <section class="page-hero-dark">
      <div class="wrap">
        <p class="label-caps" style="color:#b5987a; margin-bottom:1.15rem;">{'Szolgáltatások' if is_hu else 'Services'}</p>
        <h1 class="display-lg" style="max-width:54rem;">
          {'Tervezés, asztalosmunka és kivitelezés — egyetlen kézben.' if is_hu else 'Interior design, joinery, and execution — held by one hand.'}
        </h1>
        <p style="margin-top:1.35rem; max-width:42rem; font-size:1.02rem; color:rgba(231,224,212,0.62); line-height:1.7;">
          {COVERAGE[lang]}
        </p>
      </div>
    </section>

    <section class="band-paper reveal">
      <div class="wrap">
        <div class="pillars-3">{comm_html}</div>
      </div>
    </section>

    {tmi_partner_band(is_hu)}

    <section class="band-charcoal reveal" style="padding-block:5rem;">
      <div class="wrap grid-12" style="align-items:start;">
        <div class="col-4">
          <p class="label-caps" style="color:#b5987a; margin-bottom:0.85rem;">{'A Nami Home Mérce' if is_hu else 'The Nami Home Standard'}</p>
          <h2 class="display-md" style="color:#e7e0d4;">{'Minden projekt alapja.' if is_hu else 'Built into every commission.'}</h2>
          <p style="margin-top:1rem; font-size:0.92rem; color:rgba(231,224,212,0.56); line-height:1.7;">
            {'Nem extraként számlázzuk — ezek alkotják stúdiónk alapértelmezett munkamódszerét minden lakásnál és családi háznál.' if is_hu else 'Never billed as add-ons—these six disciplines define how our studio works on every residence we touch.'}
          </p>
          <a href="{ROUTE_MAP['process']['hu' if is_hu else 'en']}" class="btn btn--outline-white btn--sm" style="margin-top:1.75rem;">{'5 lépéses folyamatunk →' if is_hu else 'View Our 5-Step Process →'}</a>
        </div>
        <div class="col-8" style="display:grid; grid-template-columns:repeat(auto-fit, minmax(260px, 1fr)); gap:0 2.5rem;">
          {commit_html}
        </div>
      </div>
    </section>
    {closing_cta_band(is_hu)}
    '''
    services_graph = [
        {
            "@type": "Service",
            "serviceType": "Lakberendezés, 1:1 VR & Kulcsrakész Kivitelezés" if is_hu else "Interior Design, 1:1 VR & Turnkey Execution",
            "provider": {"@id": f"{DOMAIN}/#organization"},
            "hasOfferCatalog": {
                "@type": "OfferCatalog",
                "name": "Nami Home Szolgáltatások" if is_hu else "Nami Home Services",
                "itemListElement": [
                    {"@type": "Offer", "itemOffered": {"@type": "Service", "name": c[1], "description": c[4],
                        "areaServed": "Worldwide" if c[0] == "03" else {"@type": "Country", "name": "Hungary"}}}
                    for c in commissions
                ]
            }
        }
    ]
    title = "Szolgáltatások — Belsőépítészet & Kivitelezés | Nami Home" if is_hu else "Services — Interior Design & Turnkey Build | Nami Home"
    desc = (
        "Kulcsrakész belsőépítészet és egyedi konyhák Magyarországon, valamint távoli belsőépítészeti tervezés és 1:1 VR bejárás a világ bármely pontjára."
        if is_hu else
        "Turnkey interior design, renovations, and bespoke kitchens in Hungary, plus remote interior design and 1:1 VR walkthroughs for residences worldwide."
    )
    return render_shell('services', lang, title, desc, body, extra_graph=services_graph, solid_header=True, og_image='/assets/renders/modern-oak-kitchen-with-stone-island-22.jpg')


def page_process(lang):
    is_hu = lang == 'hu'
    steps = [
        ("01 · 1. hét" if is_hu else "01 · Wk 1", "Konzultáció & átlátható ajánlat" if is_hu else "Consultation & Transparent Scope",
         "Ingyenes 30 perces beszélgetés az igényekről, költségkeretről és ütemtervről, majd fix, rejtett költségektől mentes ajánlat." if is_hu else "Complimentary 30-minute consultation clarifying goals, investment, and timeline—followed by a fixed-scope proposal."),
        ("02 · 2–3. hét" if is_hu else "02 · Wk 2–3", "Lézeres felmérés & térszervezés" if is_hu else "Site Survey & Spatial Design",
         "Budapesten a helyszíni felmérés az ár része. Távoli tervezésnél méretezett alaprajz alapján dolgozunk, majd közösen finomítjuk az elrendezést." if is_hu else "In Budapest, the fee includes a site survey. For remote projects, we work from measured plans and refine the layout with you."),
        ("03 · 4–6. hét" if is_hu else "03 · Wk 4–6", "Anyagválasztás, 3D & 1:1 VR séta" if is_hu else "Materials, 3D & 1:1 VR Walkthrough",
         "Természetes kő-, fa- és világításpárosítások fotorealisztikus nézetekkel és valós léptékű VR bejárással még a bontás előtt." if is_hu else "Natural stone, timber, and lighting curation validated through photorealistic renders and true-scale 1:1 VR."),
        ("04 · 7–8. hét" if is_hu else "04 · Wk 7–8", "Milliméterpontos kiviteli & bútortervek" if is_hu else "Millimeter Construction & Joinery CAD",
         "Burkolatkiosztás, elektromos és világítási terv, gépészeti kiállások és egyedi asztalos gyártmánytervek (teljes tervezés: 8 hét)." if is_hu else "Tile layouts, electrical & lighting schedules, MEP rough-ins, material schedules, and carpentry shop drawings (8 weeks total)."),
        ("05 · Magyarország" if is_hu else "05 · Hungary", "Kulcsrakész kivitelezés & átadás" if is_hu else "Turnkey Execution, Carpentry & Handover",
         "Kizárólag Magyarországon vállalunk kivitelezést. Az ütemtervet az ingatlan méretéhez és a munkák összetettségéhez igazítjuk." if is_hu else "We manage construction and installation only in Hungary. We agree on a schedule with you based on the size and scope of the project.")
    ]
    body = f'''
    <section class="page-hero-dark">
      <div class="wrap">
        <p class="label-caps" style="color:#b5987a; margin-bottom:1.25rem;">{'Folyamat · 8 hét tervezés' if is_hu else 'Process · 8-Week Design'}</p>
        <h1 class="display-lg">{'5 lépés a vázlattól a kulcsátadásig.' if is_hu else '5 structured steps from sketch to keys.'}</h1>
      </div>
    </section>
    <section class="band-paper reveal"><div class="wrap"><div class="ruled-list">{"".join(f'<div class="process-row"><span class="process-row__num tabular">{n}</span><h2 class="display-sm">{t}</h2><p style="color:var(--ink-muted);">{d}</p></div>' for n, t, d in steps)}</div></div></section>
    {closing_cta_band(is_hu)}
    '''
    title = "Folyamat — Tervezés és kivitelezés | Nami Home" if is_hu else "Process — Interior Design and Renovation | Nami Home"
    desc = "A nyolchetes tervezéstől és a VR-bejárástól a magyarországi kivitelezésig. Az ütemezést a projekthez igazítjuk." if is_hu else "Explore our eight-week design process and VR walkthrough. For projects in Hungary, we also plan construction around the scope of your renovation."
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
    title = "GYIK — Belsőépítészet, Időtartam & Kivitelezés | Nami Home" if is_hu else "FAQ — Interior Design, Timelines & Build | Nami Home"
    desc = "Gyakori kérdések a tervezésről, a VR-bejárásról, az egyedi bútorokról és a magyarországi kivitelezésről." if is_hu else "Answers about remote interior design worldwide, VR walkthroughs, bespoke furniture and turnkey renovation in Hungary."
    return render_shell('faq', lang, title, desc, body, extra_graph=fg, solid_header=True)


def page_contact(lang):
    is_hu = lang == 'hu'
    wa_href = WHATSAPP_HU if is_hu else WHATSAPP_EN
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
              <div><p class="label-caps label-caps--dark">{'Stúdió & Terület' if is_hu else 'Studio & Coverage'}</p><p style="margin-top:0.35rem;">{COVERAGE[lang]}</p></div>
              <div><p class="label-caps label-caps--dark">{'Telefon & WhatsApp (Luca Thomson)' if is_hu else 'Phone & WhatsApp (Luca Thomson)'}</p><p style="margin-top:0.35rem;"><a href="{PHONE_HREF}" style="text-decoration:underline;">{PHONE_DISPLAY}</a> · <a href="{wa_href}" target="_blank" rel="noopener noreferrer" style="text-decoration:underline;">WhatsApp →</a></p></div>
              <div><p class="label-caps label-caps--dark">E-mail</p><p style="margin-top:0.35rem;"><a href="mailto:{'info@namihome.hu' if is_hu else 'info@namihome.design'}" style="text-decoration:underline;">{'info@namihome.hu' if is_hu else 'info@namihome.design'}</a></p></div>
              <div class="btn-pair">
                <button type="button" class="btn btn--dark" data-open-booking>{'30 perces Calendly hívás' if is_hu else 'Schedule Calendly Call'}</button>
                <a href="{wa_href}" target="_blank" rel="noopener noreferrer" class="btn btn--dark-solid">WhatsApp</a>
              </div>
            </div>
          </div>
          <div class="col-7">
            <form id="briefForm" action="https://formspree.io/f/xgaykzla" method="POST" data-endpoint="https://formspree.io/f/xgaykzla" style="border:1px solid var(--rule-light); background:var(--paper-pure); padding:2.5rem;" novalidate>
              <input type="text" name="_gotcha" tabindex="-1" autocomplete="off" style="display:none" aria-hidden="true" />
              <p class="label-caps label-caps--dark" style="margin-bottom:1.5rem;">{'Projekt megkeresés' if is_hu else 'Project Inquiry'}</p>
              <div class="form-grid">
                <div class="field"><label for="fName">{'Teljes név' if is_hu else 'Full Name'}</label><input id="fName" name="name" type="text" required placeholder="Anna Kovács" /></div>
                <div class="field"><label for="fEmail">E-mail</label><input id="fEmail" name="email" type="email" required placeholder="anna@example.com" /></div>
                <div class="field"><label for="fLoc">{'Város / Ország' if is_hu else 'City / Country'}</label><input id="fLoc" name="location" type="text" required placeholder="{'Budapest, Magyarország' if is_hu else 'Budapest, Hungary'}" /></div>
                <div class="field"><label for="fArea">{'Alapterület' if is_hu else 'Approx. Area'}</label><input id="fArea" name="area" type="text" placeholder="120–200 m²" /></div>
                <div class="field form-full"><label for="fScope">{'Szolgáltatás' if is_hu else 'Scope'}</label><select id="fScope" name="scope">
                  <option>{'Tervezés és kulcsrakész kivitelezés · Csak Magyarországon' if is_hu else 'Design and turnkey renovation · Hungary only'}</option>
                  <option>{'Belsőépítészeti tervezés és 1:1 VR · Világszerte' if is_hu else 'Interior design and 1:1 VR · Worldwide'}</option>
                  <option>{'Többmárkás forgalmazói kalkulátor partnerség' if is_hu else 'Multi-Brand Distributor Calculator Partnership'}</option>
                </select></div>
                <div class="field form-full"><label for="fNotes">{'Részletek' if is_hu else 'Project Notes'}</label><textarea id="fNotes" name="message"></textarea></div>
              </div>
              <p style="margin-top:1rem; font-size:0.78rem; color:var(--ink-muted);">
                {'Az űrlap elküldésével elfogadod az ' if is_hu else 'By submitting this form, you agree to our '}<a href="{'/hu/adatkezeles/' if is_hu else '/privacy/'}" style="text-decoration:underline;">{'Adatkezelési tájékoztatót (GDPR)' if is_hu else 'Privacy Policy (GDPR)'}</a>.
              </p>
              <div style="margin-top:1.35rem;"><button type="submit" class="btn btn--dark-solid">{'Küldés' if is_hu else 'Send Brief'}</button></div>
              <div id="briefFeedback" style="display:none; margin-top:1.25rem; padding:1rem; border:1px solid var(--clay); background:var(--sand); font-size:0.9rem;"></div>
            </form>
          </div>
        </div>
      </div>
    </section>
    '''
    title = "Kapcsolat & Konzultáció (+36 70 232 9444) | Nami Home" if is_hu else "Contact & Free Consultation (+36 70 232 9444) | Nami Home"
    desc = "Foglalj ingyenes 30 perces konzultációt, írj WhatsApp-on (+36 70 232 9444) vagy küldd el belsőépítészeti projekted részleteit." if is_hu else "Book a complimentary 30-minute consultation, message us on WhatsApp (+36 70 232 9444), or send your residential brief."
    return render_shell('contact', lang, title, desc, body, solid_header=True)


def page_privacy(lang):
    is_hu = lang == 'hu'
    if is_hu:
        content = f'''
        <div>
          <h2>1. Adatkezelő adatai</h2>
          <p><strong>Nami Home Design</strong> · Képviselő: Luca Thomson<br />
          Székhely / Stúdió: Budapest, Magyarország<br />
          E-mail: <a href="mailto:info@namihome.hu" style="text-decoration:underline;">info@namihome.hu</a><br />
          Telefon / WhatsApp: <a href="{PHONE_HREF}" style="text-decoration:underline;">{PHONE_DISPLAY}</a></p>
        </div>
        <div>
          <h2>2. Kezelt adatok köre, célja és jogalapja (GDPR)</h2>
          <ul>
            <li><strong>Projekt megkeresés és konzultáció (/hu/kapcsolat/):</strong> név, e-mail cím, projekt helyszíne, alapterület, üzenet. Jogalap: szerződés megkötését megelőző lépések (GDPR 6. cikk (1) b)). Megőrzés: az ajánlatadástól számított legfeljebb 12 hónap, vagy szerződés esetén a jogszabályi megőrzési idő.</li>
            <li><strong>SketchUp iPad + 1:1 VR Kurzus VIP előjegyzés &amp; ingyenes 10 oldalas PDF Gyorspuska (/hu/kurzus/):</strong> keresztnév, e-mail cím, választott érdeklődési irány (iPad / PC-Mac / Workshop), UTM forrásadatok. Jogalap: az érintett önkéntes, kifejezett hozzájárulása (GDPR 6. cikk (1) a)). Megőrzés: a hozzájárulás visszavonásáig (bármikor egy kattintással leiratkozható).</li>
            <li><strong>Analitikai és marketing sütik (Google Analytics 4, Meta Pixel):</strong> kizárólag a süti-sávon adott kifejezett hozzájárulás (<em>„Elfogadom”</em>) után töltődnek be (GDPR 6. cikk (1) a)). Ha a <em>„Csak szükségesek”</em> gombot választod, sem a GA4, sem a Meta Pixel nem fut le.</li>
          </ul>
        </div>
        <div>
          <h2>3. Adatfeldolgozók és adattovábbítás</h2>
          <p>A weboldal kiszolgálása és az űrlapok továbbítása biztonságos HTTPS csatornán történik (GitHub Pages tárhely, űrlap-továbbító / e-mail szolgáltató, valamint hozzájárulás esetén Google Ireland Ltd. és Meta Platforms Ireland Ltd.). Személyes adatokat harmadik félnek nem értékesítünk.</p>
        </div>
        <div>
          <h2>4. Az érintettek jogai és jogorvoslat</h2>
          <p>A GDPR alapján bármikor kérhetsz tájékoztatást személyes adataid kezeléséről, kérheted azok helyesbítését, törlését („elfeledtetéshez való jog”), az adatkezelés korlátozását, adathordozhatóságot, illetve bármikor visszavonhatod hozzájárulásodat az <a href="mailto:info@namihome.hu" style="text-decoration:underline;">info@namihome.hu</a> címen.</p>
          <p style="margin-top:0.75rem;">Panasz esetén a <strong>Nemzeti Adatvédelmi és Információszabadság Hatósághoz (NAIH)</strong> fordulhatsz (1055 Budapest, Falk Miksa utca 9–11., <a href="https://www.naih.hu" target="_blank" rel="noopener noreferrer" style="text-decoration:underline;">www.naih.hu</a>).</p>
        </div>
        <div>
          <h2>5. Süti (Cookie) beállítások módosítása</h2>
          <p>Az alábbi gombbal bármikor újra megnyithatod a süti-hozzájárulási sávot, és módosíthatod vagy visszavonhatod választásodat.</p>
          <button type="button" id="resetCookieConsentBtn" class="btn btn--dark btn--sm" style="margin-top:1rem;">Süti beállítások módosítása</button>
        </div>
        '''
    else:
        content = f'''
        <div>
          <h2>1. Data Controller</h2>
          <p><strong>Nami Home Design</strong> · Principal: Luca Thomson<br />
          Studio Location: Budapest, Hungary (European Union)<br />
          Email: <a href="mailto:info@namihome.design" style="text-decoration:underline;">info@namihome.design</a><br />
          Phone / WhatsApp: <a href="{PHONE_HREF}" style="text-decoration:underline;">{PHONE_DISPLAY}</a></p>
        </div>
        <div>
          <h2>2. Personal Data, Purpose &amp; Legal Basis (EU GDPR)</h2>
          <ul>
            <li><strong>Project Inquiries &amp; Consultations (/contact/):</strong> name, email, city/country, approximate area, scope, and project notes. Legal basis: pre-contractual steps at your request (GDPR Art. 6(1)(b)). Retained up to 12 months if no commission is signed.</li>
            <li><strong>Educational Waitlists &amp; Guides:</strong> first name, email, and learning preference submitted with explicit opt-in consent (GDPR Art. 6(1)(a)). You may withdraw consent and unsubscribe at any time.</li>
            <li><strong>Optional Analytics Cookies (GA4 &amp; Meta Pixel):</strong> loaded strictly after explicit consent via our cookie bar (GDPR Art. 6(1)(a)). Choosing “Essential Only” blocks all analytics and advertising scripts.</li>
          </ul>
        </div>
        <div>
          <h2>3. Data Processors &amp; Security</h2>
          <p>All pages and form transmissions are encrypted over HTTPS. We never sell or rent personal data to third parties. Data is processed solely by our hosting, form-delivery/email, and (when consented) EU-compliant analytics providers.</p>
        </div>
        <div>
          <h2>4. Your Rights under GDPR</h2>
          <p>You have the right to access, rectify, erase, restrict, or port your personal data, and to withdraw consent at any time by emailing <a href="mailto:info@namihome.design" style="text-decoration:underline;">info@namihome.design</a>. You may also lodge a complaint with the Hungarian National Authority for Data Protection and Freedom of Information (NAIH, <a href="https://www.naih.hu" target="_blank" rel="noopener noreferrer" style="text-decoration:underline;">www.naih.hu</a>) or your local EU supervisory authority.</p>
        </div>
        <div>
          <h2>5. Manage Cookie Preferences</h2>
          <p>Click below at any time to reopen the cookie consent bar and update or withdraw your preference.</p>
          <button type="button" id="resetCookieConsentBtn" class="btn btn--dark btn--sm" style="margin-top:1rem;">Update Cookie Preferences</button>
        </div>
        '''
    body = f'''
    <section class="page-hero-dark">
      <div class="wrap">
        <p class="label-caps" style="color:#b5987a; margin-bottom:1.15rem;">{'GDPR · Adatvédelem & Sütik' if is_hu else 'EU GDPR · Privacy & Cookies'}</p>
        <h1 class="display-lg">{'Adatkezelési tájékoztató.' if is_hu else 'Privacy & Cookie Policy.'}</h1>
        <p style="margin-top:1rem; font-size:0.9rem; color:var(--light-55);">{'Hatályos: 2026. december 13.' if is_hu else 'Effective: December 13, 2026'}</p>
      </div>
    </section>
    <section class="band-paper">
      <div class="wrap">
        <div class="legal-prose">{content}</div>
      </div>
    </section>
    '''
    title = "Adatkezelési tájékoztató (GDPR) | Nami Home" if is_hu else "Privacy & Cookie Policy (GDPR) | Nami Home"
    desc = "A Nami Home adatkezelési és süti tájékoztatója (GDPR): konzultációs űrlapok, kurzus előjegyzés, GA4 és Meta Pixel hozzájárulás." if is_hu else "Nami Home EU GDPR privacy and cookie policy covering project inquiries, optional GA4/Meta Pixel consent, and data rights."
    return render_shell('privacy', lang, title, desc, body, solid_header=True)


CALC_SEO_META = {
    'hub': {
        'route': 'calculator', 'tab': 'tile',
        'hu_h1': '<strong style="font-weight:500;">Anyag</strong>kalkulátor.',
        'en_h1': '<strong style="font-weight:500;">Material</strong> Estimator.',
        'hu_title': 'Anyagkalkulátor — Csempe, Parketta & Tapéta | Nami Home',
        'en_title': 'Material Estimator — Tile, Floors & Wallpaper | Nami Home',
        'hu_desc': 'Ingyenes csempe-, parketta- és tapéta kalkulátor élő fektetési tervrajzzal, vágási ráhagyással, HUF/EUR árazással és PDF exporttal.',
        'en_desc': 'Free architectural tile, flooring, and wallpaper estimator with live laying schematic, cut-loss waste rules, HUF/EUR budgets, and PDF export.',
        'hu_guide_title': 'Hogyan számolj pontos burkolat-, parketta- és tapétamennyiséget?',
        'en_guide_title': 'How Interior Designers Calculate Exact Tile, Flooring & Wallpaper Quantities',
        'hu_guide_lead': 'A legtöbb felújítási többletköltség két hibából ered: vagy túl kevés anyagot rendelnek (és az utórendelt doboz más kaliberű/árnyalatú lesz), vagy a vágási ráhagyást hasraütésre adják meg. Az alábbi táblázat a Nami Home kivitelezési szabványait foglalja össze.',
        'en_guide_lead': 'Most site delays come from under-ordering (resulting in mismatched dye lots or calibers) or guessing cut-loss percentages. Below are Nami Home’s exact architectural estimating standards for projects worldwide.',
        'hu_table': [
            ('Hálós csempe / járólap (60×60)', '+10%', '5,0 kg/m² S1 ragasztó · 1–2 mm fuga'),
            ('Nagylapos kő / gres (60×120 – 120×260)', '+15%', '6,5 kg/m² S1/S2 flex ragasztó (kétoldali kenés)'),
            ('Svédpadló / laminált / SPC padló', '+8–10%', '1,25 kg/m² MS-polimer vagy alátétfólia + 10% szegély'),
            ('Halszálka & Francia halszálka parketta', '+15–18%', 'Teljes telibe ragasztás MS-polimerrel · aljzatkiegyenlítő'),
            ('Tapéta (illesztésmentes vs. 53 cm rapport)', '+10–25%', 'Belmagasság + 10 cm ráhagyás, rapportra kerekítve')
        ],
        'en_table': [
            ('Straight Grid Ceramic / Porcelain (60×60)', '+10%', '5.0 kg/m² S1 flex adhesive · 2 mm rectified joint'),
            ('Large-Format Stone / Slab (60×120 – 120×260)', '+15%', '6.5 kg/m² S1/S2 adhesive (back-buttered)'),
            ('Wide Oak Plank / Engineered / SPC', '+8–10%', '1.25 kg/m² MS-polymer or acoustic underlay + 10% skirting'),
            ('Herringbone & 45° French Chevron Parquet', '+15–18%', 'Full-trowel MS-polymer glue-down · 3 mm leveling screed'),
            ('Wallpaper (Free Match vs. 53 cm Repeat)', '+10–25%', 'Ceiling height + 10 cm trim rounded to pattern repeat')
        ],
        'hu_faqs': [
            ('Hány százalék vágási ráhagyással érdemes csempét és parkettát rendelni?', 'Egyenes hálós burkolásnál 10%, nagyformátumú (60×120, 120×120, 120×260 cm) lapoknál 15%, halszálka vagy francia halszálka fektetésnél 15–18% vágási ráhagyás ajánlott, egész dobozra felfelé kerekítve.'),
            ('Miért fontos egész dobozra kerekíteni és egy tételben megrendelni?', 'A kerámia- és kőgyártók minden gyártási szériát külön tónus- és kaliberkóddal látnak el. Ha 2 doboz hiányzik a végén, az utórendelt lap árnyalatban vagy 1–2 mm méretben eltérhet.'),
            ('Hogyan működik a Nami Studio PRO mód?', 'A Nami Studio PRO mód Luca magyar nyelvű SketchUp belsőépítész kurzusának hallgatói számára ingyenes: feloldja a saját logós PDF specifikációt, a teljes építési kémiát (mélyalapozó, folyékony fólia, aljzatkiegyenlítő) és a többhelyiséges mentést.')
        ],
        'en_faqs': [
            ('How much cut-loss waste should I add for tiles, parquet, and wallpaper?', 'Add 10% for straight grid tiles or staggered planks, 15% for large-format slabs (60×120 to 120×260 cm) or herringbone, and 18% for 45° French Chevron. Always round up to full manufacturer boxes.'),
            ('Why does Nami Studio Spec calculate adhesive, grout, and skirting automatically?', 'Under-ordering S1 flexible adhesive or forgetting +10% mitre waste on baseboards halts installation crews. Our estimator calculates trade-accurate site consumables alongside boxes and rolls.'),
            ('Can multi-brand tile and flooring showrooms use this calculator for free?', 'Yes. Any multi-brand distributor can launch a co-branded showroom URL (?partner=ShowroomName) or paste our 1-line iframe embed directly onto their website at zero cost.')
        ]
    },
    'tile': {
        'route': 'calc_tile', 'tab': 'tile',
        'hu_h1': '<strong style="font-weight:500;">Csempe</strong> &amp; Burkolat Kalkulátor.',
        'en_h1': '<strong style="font-weight:500;">Tile &amp; Stone</strong> Calculator.',
        'hu_title': 'Csempe Kalkulátor — Doboz, Ragasztó & Fuga | Nami Home',
        'en_title': 'Tile & Stone Calculator — Boxes, Waste & Grout | Nami Home',
        'hu_desc': 'Ingyenes csempe és járólap kalkulátor: dobozszám, 60×120 és 120×260 nagylap ráhagyás, S1 csemperagasztó, fugázó és élő tervrajz.',
        'en_desc': 'Architectural tile and stone estimator with live laying blueprint: exact boxes, 60×120 & 120×260 slab waste, S1 adhesive, and grout.',
        'hu_guide_title': 'Csempe és járólap mennyiség számítás — Belsőépítész útmutató',
        'en_guide_title': 'Architectural Tile & Slab Estimating Guide',
        'hu_guide_lead': 'A pontos csempe- és kőrendelés képlete: Nettó felület (Hossz × Szélesség − Levonások) × (1 + vágási ráhagyás), majd felfelé kerekítés a gyártó dobozkihozatalára. Nagyformátumú gresnél kétoldali ragasztókenéssel (6,5 kg/m²) számolunk.',
        'en_guide_lead': 'Exact tile ordering formula: Net Area (Length × Width − Deductions) × (1 + Laying Pattern Waste), rounded up to whole manufacturer boxes. Slabs 100 cm+ require back-buttering at 6.5 kg/m² of S1/S2 adhesive.',
        'hu_table': [
            ('Hálós fektetés (60×60 cm)', '+10%', '5,0 kg/m² S1 ragasztó · 25 kg zsák = ~5 m²'),
            ('Félkötés / Running bond (30×60, 10×30)', '+12%', '5,0 kg/m² S1 ragasztó · távtartó ékrendszer'),
            ('Nagylapos gres / kő (60×120, 120×260)', '+15%', '6,5 kg/m² S1/S2 flex ragasztó (kétoldali kenés)'),
            ('Halszálka csempe / Zellige (10×30)', '+18%', '5,0 kg/m² · magasabb fugafogyás (2–3 mm)')
        ],
        'en_table': [
            ('Straight Grid (60×60 cm / 24×24")', '+10%', '5.0 kg/m² S1 adhesive · ~5 m² per 25 kg bag'),
            ('Running Bond / Offset (10×30 – 30×60)', '+12%', '5.0 kg/m² S1 adhesive · leveling clips'),
            ('Large-Format Slab (60×120 – 120×260)', '+15%', '6.5 kg/m² S1/S2 adhesive (back-buttered)'),
            ('Herringbone / Zellige (10×30 cm)', '+18%', '5.0 kg/m² adhesive · higher grout demand')
        ],
        'hu_faqs': [
            ('Hány százalék ráhagyás kell csempére és járólapra?', 'Egyenes hálós rakásnál 10%, félkötésnél 12%, 60×120 cm vagy nagyobb nagylapoknál 15%, halszálka vagy diagonál burkolásnál 18% ráhagyás a biztonságos belsőépítészeti norma.'),
            ('Mennyi csemperagasztó kell 1 m² burkolathoz?', 'Standard 30×60 vagy 60×60 cm lapokhoz átlagosan 5 kg/m² flexibilis (C2TE S1) ragasztó szükséges. 60×120 cm feletti nagylapoknál a kétoldali kenés miatt 6,5 kg/m²-rel érdemes számolni.'),
            ('Hogyan számoljuk ki a szükséges fugázó mennyiségét?', 'A fugázó igény a lapmérettől, a lapvastagságtól (ált. 9–10 mm) és a fugaszélességtől (rektifikált lapnál 1,5–2 mm) függ. Kisebb 10×30 cm csempénél akár 4–5× több fuga fogy, mint 120×120 cm lapnál.'),
            ('Szükséges-e folyékony fólia (kent vízszigetelés) a fürdőszobába?', 'Igen: zuhanyzóban a teljes falmagasságban és padlón, a fürdő többi részén padlón + 15 cm felhajtással 2 rétegben (~1,4 kg/m²) kötelező. A Nami Studio PRO mód ezt automatikusan kiszámolja.')
        ],
        'en_faqs': [
            ('What waste factor should I use for 60×120 cm or 120×260 cm porcelain slabs?', 'Always allow at least 15% cut-loss waste for large-format slabs—especially when aligning stone veining across corners, shower niches, and mitred edges.'),
            ('How many 25 kg bags of flexible tile adhesive do I need?', 'Divide total ordered m² by 5 for standard tiles (5 kg/m²) or by 3.8 for large slabs requiring back-buttering (6.5 kg/m²), then round up to full 25 kg bags.'),
            ('Does the calculator work for both metric (m²) and imperial (sq ft)?', 'Yes—toggle m² / ft² in the top command bar to convert dimensions, box yields, adhesive weights (kg/lb), and pricing (HUF/EUR/USD) instantly.')
        ]
    },
    'floor': {
        'route': 'calc_floor', 'tab': 'floor',
        'hu_h1': '<strong style="font-weight:500;">Parketta</strong> &amp; Padló Kalkulátor.',
        'en_h1': '<strong style="font-weight:500;">Flooring &amp; Parquet</strong> Calculator.',
        'hu_title': 'Parketta Kalkulátor — Halszálka & Szegélyléc | Nami Home',
        'en_title': 'Flooring & Parquet Calculator — Chevron & Packs | Nami Home',
        'hu_desc': 'Ingyenes parketta, svédpadló és SPC padló kalkulátor: csomagszám, halszálka és francia halszálka ráhagyás, szegélyléc és ragasztó.',
        'en_desc': 'Free flooring & oak parquet calculator: exact packs, Herringbone & 45° French Chevron waste, skirting meters (+10%), and MS adhesive.',
        'hu_guide_title': 'Parketta és padló mennyiség számítás — Szakmai alapelvek',
        'en_guide_title': 'Wood, Parquet & SPC Flooring Estimating Guide',
        'hu_guide_lead': 'A padlóburkolatnál nem elég a szoba alapterülete: hozzá kell adni a beugrókat és gardróbfülkéket, a fektetési irány szerinti vágási veszteséget (+8%–18%), valamint a szegélyléc folyóméterét (+10% gérvágási ráhagyással, az ajtónyílások levonásával).',
        'en_guide_lead': 'Accurate flooring schedules include alcoves and wardrobes, pattern-specific cut waste (+8% to +18%), skirting/baseboards (+10% for mitred corners minus doorway widths), and MS-polymer adhesive or acoustic underlay.',
        'hu_table': [
            ('Svédpadló / Wide Plank / SPC', '+8%', 'Úsztatva alátétfólia (15 m²/tekercs) vagy 1,25 kg/m² MS ragasztó'),
            ('Kötésben fektetett parketta / laminált', '+10%', 'Minimális vágási veszteség · tágulási hézag 8–10 mm'),
            ('Klasszikus 90° halszálka parketta', '+15%', 'Telibe ragasztás MS-polimerrel (15 kg vödör = ~12 m²)'),
            ('45° Francia halszálka (Chevron)', '+18%', 'B + J oldalas csomagok · precíz aljzatkiegyenlítés szükséges')
        ],
        'en_table': [
            ('Wide Oak Plank / SPC Click', '+8%', 'Acoustic underlay (15 m²/roll) or 1.25 kg/m² MS-polymer glue'),
            ('Staggered Engineered Wood', '+10%', 'Low cut loss · 8–10 mm perimeter expansion gap'),
            ('90° Classic Herringbone', '+15%', 'Full glue-down with MS-polymer (15 kg bucket = ~12 m²)'),
            ('45° French Chevron Parquet', '+18%', 'Balanced Left/Right packs · 3 mm leveling screed advised')
        ],
        'hu_faqs': [
            ('Mennyi ráhagyással kell számolni francia halszálka és halszálka parkettánál?', 'Klasszikus 90°-os halszálkánál 15%, 45°-os francia halszálkánál (Chevron) 18% vágási ráhagyással kell kalkulálni a fal menti ferde vágások és a balos/jobbos elemek egyensúlya miatt.'),
            ('Hogyan számoljuk ki a szegélyléc mennyiségét?', 'A szoba kerületéből (2 × (hossz + szélesség)) levonjuk az ajtónyílásokat (átlag 0,9 m/ajtó), majd +10% gérvágási és illesztési ráhagyást adunk hozzá.'),
            ('Padlófűtés esetén ragasztani vagy úsztatni érdemes a parkettát?', 'Padlófűtésnél egyértelműen a telibe ragasztás (rugalmas MS-polimer ragasztóval, ~1,25 kg/m²) ajánlott, mert így nincs légrés, jobb a hőátadás és halkabb a járáskomfort.')
        ],
        'en_faqs': [
            ('How much extra flooring do I need for French Chevron vs. Wide Plank?', 'Order +8% to +10% for straight wide planks or SPC, +15% for classic Herringbone, and +18% for 45° French Chevron due to angled perimeter cuts and left/right plank pairing.'),
            ('How is skirting / baseboard length calculated?', 'We compute room perimeter 2 × (Length + Width), subtract 0.9 m per doorway, and add +10% for 45° mitre cuts and offcuts.'),
            ('How much MS-polymer parquet adhesive is required per m²?', 'Allow ~1.25 kg/m² (one 15 kg bucket covers roughly 12 m²). Glue-down installation is strongly recommended over underfloor heating for optimal thermal transfer.')
        ]
    },
    'wp': {
        'route': 'calc_wp', 'tab': 'wp',
        'hu_h1': '<strong style="font-weight:500;">Tapéta</strong> Kalkulátor.',
        'en_h1': '<strong style="font-weight:500;">Wallpaper</strong> Calculator.',
        'hu_title': 'Tapéta Kalkulátor — Tekercsszám & Rapport | Nami Home',
        'en_title': 'Wallpaper Calculator — Rolls & Pattern Repeat | Nami Home',
        'hu_desc': 'Ingyenes tapéta kalkulátor: pontos tekercsszám, belmagasság, 53/70/106 cm tekercs, egyenes és eltolt (half-drop) mintaillesztés.',
        'en_desc': 'Free wallpaper roll calculator: exact rolls for 53, 70 & 106 cm widths with Straight Match and Half-Drop pattern repeat math.',
        'hu_guide_title': 'Hány tekercs tapéta kell? — Mintaillesztés és sávszámítás',
        'en_guide_title': 'How to Calculate Exact Wallpaper Rolls with Pattern Repeat',
        'hu_guide_lead': 'A tapétát soha nem szabad egyszerűen m²-re osztani! Sávonként kell számolni: minden sáv hossza a belmagasság + 10 cm vágási ráhagyás, amelyet egyenes vagy eltolt (half-drop) mintaillesztésnél a rapport (mintaismétlődés) többszörösére kell felkerekíteni.',
        'en_guide_lead': 'Never divide wall area by roll area—wallpaper is installed in full vertical drops. Each drop equals Ceiling Height + 10 cm trim, rounded up to the pattern repeat multiple (plus half a repeat for half-drop matches).',
        'hu_table': [
            ('Euro tekercs (53 cm × 10,05 m)', '3 sáv / tekercs', '2,80 m belmagasságnál illesztésmentes tapétánál'),
            ('Széles dizájntapéta (70 cm × 10,05 m)', '2–3 sáv / tekercs', 'Prémium olasz és belga kollekcióknál gyakori'),
            ('Textil / len falburkolat (106 cm × 10,05 m)', '3 sáv / tekercs', 'Kevesebb illesztés, nagyobb falfelület / tekercs'),
            ('Eltolt mintaillesztés (Half-drop 53–64 cm)', '2 sáv / tekercs', 'Jelentősen csökkenti a tekercsből kihozható sávokat!')
        ],
        'en_table': [
            ('Standard Euro Roll (53 cm × 10.05 m)', '3 drops / roll', 'At 2.80 m ceiling height with free match'),
            ('Wide Designer Roll (70 cm × 10.05 m)', '2–3 drops / roll', 'Common for Italian & European architectural prints'),
            ('Belgian Linen / Textile (106 cm × 10.05 m)', '3 drops / roll', 'Fewer seams, wider architectural coverage per roll'),
            ('Half-Drop Repeat (53–64 cm)', '2 drops / roll', 'Significantly increases drop length—never estimate by m²')
        ],
        'hu_faqs': [
            ('Mit jelent az „Ajtó / Ablak” mező a tapéta kalkulátorban?', 'A teljes belmagasságú ajtók és nagy üvegfelületek együttes szélességét (méterben), amit a kalkulátor levon a fal hosszából. Kisebb ablakokat nem érdemes levonni, mert felettük és alattuk is tapétázni kell.'),
            ('Miért fogy több tekercs eltolt (half-drop) mintaillesztésnél?', 'Mert a szomszédos sávot fél rapporttal eltolva kell illeszteni, így egy 10,05 m-es tekercsből 2,85 m belmagasságnál gyakran csak 2 teljes sáv jön ki 3 helyett.'),
            ('Miért kell minden tekercset egy gyártási számból (batch) rendelni?', 'A különböző festési szériák között szemmel látható tónuseltérés lehet. Mindig érdemes +1 tartalék tekercset egy tételben megrendelni.')
        ],
        'en_faqs': [
            ('What should I enter in the “Doors / Windows” field?', 'Enter the combined width of full-height doorways or floor-to-ceiling glass walls. For smaller standard windows where wallpaper runs above and below, leave it at 0.'),
            ('Why does Half-Drop pattern repeat require more rolls?', 'Every alternate strip shifts vertically by half the repeat distance, often reducing a 10.05 m roll from 3 usable drops down to 2 drops on ceilings above 2.75 m.'),
            ('How many packs of wallpaper paste do I need?', 'One standard pack of premium non-woven / heavy-duty paste covers roughly 4–5 standard rolls (around 22–25 m² of wall area).')
        ]
    }
}


def page_calculator(lang, preset='hub'):
    is_hu = lang == 'hu'
    meta = CALC_SEO_META[preset]
    route_key = meta['route']
    default_tab = meta['tab']

    # Build Architect Guide Table + FAQ HTML (below the fold — keeps cockpit 100% pure!)
    table_rows = meta['hu_table'] if is_hu else meta['en_table']
    faqs = meta['hu_faqs'] if is_hu else meta['en_faqs']
    table_html = "".join(
        f'<tr><td style="font-weight:500;">{a}</td><td class="tabular" style="color:var(--clay-deep); font-weight:500; white-space:nowrap;">{b}</td><td style="color:var(--ink-muted);">{c}</td></tr>'
        for a, b, c in table_rows
    )
    faq_html = "".join(
        f'<details class="faq-item"{" open" if i == 0 else ""}><summary>{q}</summary><p class="faq-item__body">{a}</p></details>'
        for i, (q, a) in enumerate(faqs)
    )

    # Cross-links between all 4 SEO calculator URLs
    calc_links = [
        ('calculator', 'Összesített kalkulátor' if is_hu else 'All-in-One Hub'),
        ('calc_tile',  'Csempe kalkulátor' if is_hu else 'Tile & Stone Calculator'),
        ('calc_floor', 'Parketta kalkulátor' if is_hu else 'Flooring & Parquet Calculator'),
        ('calc_wp',    'Tapéta kalkulátor' if is_hu else 'Wallpaper Calculator'),
    ]
    seo_nav_html = "".join(
        f'<a href="{ROUTE_MAP[k]["hu" if is_hu else "en"]}"{" class=\"is-current\"" if k == route_key else ""}>{lbl}</a>'
        for k, lbl in calc_links
    )

    body = f'''
    <div id="partnerBanner" style="display:none; margin-top:74px; background:#161411; color:#e7e0d4; border-bottom:1px solid rgba(181,152,122,0.35); padding:0.7rem 0;">
      <div class="wrap" style="display:flex; flex-wrap:wrap; justify-content:space-between; gap:0.75rem; font-size:0.68rem; letter-spacing:0.22em; text-transform:uppercase;">
        <span>{'Forgalmazói Bemutatóterem Kiadás —' if is_hu else 'Showroom Partner Edition —'} <strong id="partnerBannerName" style="color:var(--clay);"></strong></span>
        <span style="color:var(--light-55);">Engineered by Nami Home Studio</span>
      </div>
    </div>

    <section class="atelier-band" id="calculator-app" data-default-tab="{default_tab}">
      <div class="wrap">
        <!-- Unified Single-Row Command Bar (Zero Dead Space) -->
        <div class="atelier-head">
          <div style="display:flex; align-items:baseline; gap:0.9rem; flex-wrap:wrap;">
            <h1 style="font-size:clamp(1.38rem, 2.1vw, 1.9rem); font-weight:200; letter-spacing:-0.025em; line-height:1.1; color:#e7e0d4;">
              {meta['hu_h1'] if is_hu else meta['en_h1']}
            </h1>
            <span style="font-size:0.6rem; letter-spacing:0.24em; text-transform:uppercase; color:var(--clay);">Nami Studio Spec</span>
          </div>

          <div class="atelier-toolbar no-print">
            <div class="disc-tabs" role="tablist">
              <button type="button" class="disc-tab{' is-active' if default_tab == 'tile' else ''}" data-calc-tab="tile" role="tab" aria-selected="{'true' if default_tab == 'tile' else 'false'}"><span class="disc-tab__num">01</span><span class="disc-tab__lbl">{'Burkolat & Kő' if is_hu else 'Tile & Stone'}</span></button>
              <button type="button" class="disc-tab{' is-active' if default_tab == 'floor' else ''}" data-calc-tab="floor" role="tab" aria-selected="{'true' if default_tab == 'floor' else 'false'}"><span class="disc-tab__num">02</span><span class="disc-tab__lbl">{'Padló' if is_hu else 'Floors'}</span></button>
              <button type="button" class="disc-tab{' is-active' if default_tab == 'wp' else ''}" data-calc-tab="wp" role="tab" aria-selected="{'true' if default_tab == 'wp' else 'false'}"><span class="disc-tab__num">03</span><span class="disc-tab__lbl">{'Tapéta' if is_hu else 'Wallpaper'}</span></button>
            </div>
            <div class="cur-group" aria-label="Currency">
              <button type="button" class="cur-btn" data-cur="HUF">Ft</button>
              <button type="button" class="cur-btn" data-cur="EUR">€</button>
              <button type="button" class="cur-btn" data-cur="USD">$</button>
            </div>
            <div style="display:inline-flex; border:1px solid var(--rule-dark);">
              <button type="button" id="unitMetricBtn" style="padding:0.55rem 0.78rem; font-size:0.64rem; letter-spacing:0.18em; background:rgba(181,152,122,0.2); color:#e7e0d4; border:none; font-weight:500; cursor:pointer;">m²</button>
              <button type="button" id="unitImperialBtn" style="padding:0.55rem 0.78rem; font-size:0.64rem; letter-spacing:0.18em; background:transparent; color:var(--light-75); border:none; cursor:pointer;">ft²</button>
            </div>
            <button type="button" class="pro-pill" id="proToggleBtn">{'PRO (Kurzus)' if is_hu else 'PRO Mode'}</button>
            <button type="button" class="btn btn--outline-white btn--sm" id="loadSampleProjectBtn" style="padding:0.55rem 0.9rem; font-size:0.64rem;">{'200 m² Minta' if is_hu else '200 m² Sample'}</button>
          </div>
        </div>

        <!-- Collapsible Nami Studio PRO Student Drawer (White-Label PDF + Trade Chemistry) -->
        <div id="proDrawer" class="pro-drawer no-print" hidden>
          <div id="proLockFields">
            <div style="display:flex; flex-wrap:wrap; justify-content:space-between; align-items:end; gap:1rem;">
              <div style="max-width:34rem;">
                <p style="font-size:0.62rem; letter-spacing:0.24em; text-transform:uppercase; color:#b5987a; font-weight:500;">{'Nami Studio PRO · Hallgatói & Tervezői Kiadás' if is_hu else 'Nami Studio PRO · Designer & Student Edition'}</p>
                <p style="font-size:0.84rem; color:rgba(231,224,212,0.72); margin-top:0.35rem; line-height:1.55;">
                  {'Luca SketchUp kurzusának hallgatói számára örökre ingyenes: saját logós ügyfél PDF specifikáció + teljes építési kémia (mélyalapozó, folyékony fólia, aljzatkiegyenlítő).' if is_hu else 'Included free with Luca’s SketchUp course: white-label client PDF with your own studio logo + full site chemistry (primer, liquid waterproofing, self-leveling screed).'}
                </p>
              </div>
              <div style="display:flex; flex-wrap:wrap; align-items:end; gap:0.65rem;">
                <div class="arch-field" style="min-width:190px;">
                  <label for="proCodeInput">{'Hallgatói hozzáférési kód' if is_hu else 'Student / Pro Access Code'}</label>
                  <input id="proCodeInput" class="arch-input" placeholder="SKETCHUP-2026" />
                </div>
                <button type="button" class="btn btn--sand btn--sm" id="proUnlockBtn" style="padding:0.65rem 1.15rem;">{'PRO feloldása' if is_hu else 'Unlock PRO'}</button>
                {('<a id="proCourseLink" href="/hu/kurzus/?utm_source=calculator&amp;utm_medium=pro_drawer" data-track="course_cta_click" data-track-label="pro_drawer" class="btn btn--outline-white btn--sm" style="padding:0.65rem 1.05rem;">SketchUp + VR Kurzus →</a>') if is_hu else ''}
              </div>
            </div>
            <p id="proStatusMsg" style="margin-top:0.6rem; font-size:0.74rem; color:#b5987a;"></p>
          </div>

          <div id="proUnlockedFields" hidden>
            <div style="display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:0.75rem; margin-bottom:0.9rem;">
              <span style="font-size:0.64rem; letter-spacing:0.24em; text-transform:uppercase; color:#b5987a; font-weight:500;">✓ {'Nami Studio PRO aktív · Saját logós PDF & teljes építési kémia' if is_hu else 'Nami Studio PRO Active · White-Label Studio PDF & Site Chemistry'}</span>
              <button type="button" id="proResetBtn" style="background:none; border:none; color:rgba(231,224,212,0.5); font-size:0.66rem; letter-spacing:0.18em; text-transform:uppercase; cursor:pointer; text-decoration:underline;">{'Visszaállítás' if is_hu else 'Reset PRO'}</button>
            </div>
            <div class="arch-row-3">
              <div class="arch-field"><label for="proStudioNameInput">{'Saját stúdió / tervező neve (PDF fejléc)' if is_hu else 'Your Studio Name (PDF Header)'}</label><input id="proStudioNameInput" class="arch-input" placeholder="Pl. Kovács Anna Interior Studio" /></div>
              <div class="arch-field"><label for="proStudioContactInput">{'Elérhetőség a PDF-en' if is_hu else 'Studio Contact on PDF'}</label><input id="proStudioContactInput" class="arch-input" placeholder="hello@studio.hu · +36 30 ..." /></div>
              <div class="arch-field"><label for="proLogoUpload">{'Saját logó feltöltése (PNG/SVG/JPG)' if is_hu else 'Upload Your Studio Logo'}</label><input id="proLogoUpload" type="file" accept="image/*" class="arch-input" style="font-size:0.74rem; padding:0.25rem 0;" /></div>
            </div>
          </div>
        </div>

        <!-- Compact 100% Above-the-Fold Cockpit Grid -->
        <div class="atelier-grid">
          <!-- LEFT: 3 HAIRLINE-STRUCTURED INSTRUMENT BANDS -->
          <div class="atelier-left">
            <!-- Band 1: Compact Dimensions + Metadata (Left) & Larger Live Architectural Schematic (Right) -->
            <div class="atelier-panel atelier-split">
              <div class="atelier-split__inputs">
                <div>
                  <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:0.75rem;">
                    <span style="font-size:0.65rem; font-weight:500; letter-spacing:0.22em; text-transform:uppercase; color:#c9ab8b;">{'01 · Méretek' if is_hu else '01 · Dimensions'}</span>
                    <span style="font-size:0.62rem; letter-spacing:0.16em; text-transform:uppercase; color:rgba(242,236,226,0.58);">{'Valós idejű számítás' if is_hu else 'Live calculation'}</span>
                  </div>
                  <div class="arch-row-3">
                    <div class="arch-field"><label for="dimA"><span id="lblDimA">{'Hosszúság' if is_hu else 'Length'}</span><span class="u-len" style="color:#c9ab8b;">m</span></label><input id="dimA" class="arch-input arch-input--num tabular" type="number" step="0.1" min="0.5" value="5.2" /></div>
                    <div class="arch-field"><label for="dimB"><span id="lblDimB">{'Szélesség' if is_hu else 'Width'}</span><span class="u-len" style="color:#c9ab8b;">m</span></label><input id="dimB" class="arch-input arch-input--num tabular" type="number" step="0.1" min="0.5" value="4.0" /></div>
                    <div class="arch-field"><label for="dimC"><span class="lbl-with-tip"><span id="lblDimC">{'Levonás' if is_hu else 'Deductions'}</span><button type="button" class="info-tip" id="dimCTipBtn" aria-label="{'Magyarázat' if is_hu else 'How to calculate'}">?<span class="info-tip__pop" id="dimCTipText" role="tooltip"></span></button></span><span id="unitDimC" class="u-area" style="color:#c9ab8b;">m²</span></label><input id="dimC" class="arch-input arch-input--num tabular" type="number" step="0.1" min="0" value="1.8" /></div>
                  </div>
                </div>

                <div class="arch-row-2" style="padding-top:0.8rem; border-top:1px solid rgba(231,224,212,0.12);">
                  <div class="arch-field"><label for="roomLabel">{'Helyiség' if is_hu else 'Room / Zone'}</label><input id="roomLabel" class="arch-input" value="{'Szülői fürdőszoba' if is_hu else 'Master Bathroom'}" /></div>
                  <div class="arch-field"><label for="skuLabel">{'Felület / Anyag' if is_hu else 'Surface / Material'}</label><input id="skuLabel" class="arch-input" value="Honed Roman Travertine" /></div>
                </div>
                <div class="arch-field" style="padding-top:0.2rem;">
                  <label for="brandLabel"><span>{'Márka / Forgalmazó' if is_hu else 'Brand / Showroom'}</span><span style="color:rgba(242,236,226,0.45);">{'Opcionális' if is_hu else 'Optional'}</span></label>
                  <input id="brandLabel" class="arch-input" placeholder="{'Pl. Marazzi, Florim, Haro...' if is_hu else 'e.g. Marazzi, Florim, Haro...'}" />
                </div>
              </div>

              <div class="blueprint-card">
                <div class="blueprint-card__top">
                  <span style="color:rgba(242,236,226,0.74); font-weight:500;">{'Élő tervrajz' if is_hu else 'Live Schematic'}</span>
                  <span id="bpMeta" class="tabular" style="color:#c9ab8b;"></span>
                </div>
                <div style="flex:1; display:flex; align-items:center; justify-content:center; padding-block:0.25rem;">
                  <svg id="blueprintSvg" viewBox="0 0 400 198" style="width:100%; max-height:198px; height:auto;" aria-label="Architectural laying schematic"></svg>
                </div>
              </div>
            </div>

            <!-- Band 2: Laying Geometry + Inline Waste Fine-Tune Slider -->
            <div class="atelier-panel atelier-panel--pad">
              <div class="pat-header">
                <div style="display:flex; align-items:baseline; gap:0.85rem; flex-wrap:wrap;">
                  <span style="font-size:0.65rem; font-weight:500; letter-spacing:0.22em; text-transform:uppercase; color:#c9ab8b;">{'02 · Fektetési geometria' if is_hu else '02 · Laying Geometry'}</span>
                  <span id="wasteReadout" class="tabular" style="font-size:0.74rem; color:rgba(242,236,226,0.74);"></span>
                </div>
                <div id="wasteControl" style="display:flex; align-items:center; gap:0.65rem; min-width:190px; flex:0 1 230px;">
                  <span style="font-size:0.62rem; letter-spacing:0.18em; text-transform:uppercase; color:rgba(242,236,226,0.68); white-space:nowrap;">{'Ráhagyás' if is_hu else 'Waste'}</span>
                  <input id="wasteRange" class="arch-range" type="range" min="5" max="25" value="15" />
                  <span id="wastePctTag" class="tabular" style="font-size:0.76rem; color:#f4efe6; font-weight:500; width:2.3rem; text-align:right;">15%</span>
                </div>
              </div>
              <div id="patternGrid" class="pat-grid"></div>
            </div>

            <!-- Band 3: Format Presets + Custom Tile Size + Clean Inline Technical Parameters -->
            <div class="atelier-panel atelier-panel--pad" style="display:flex; flex-direction:column; gap:1.1rem;">
              <div>
                <div style="display:flex; justify-content:space-between; align-items:baseline; gap:0.75rem; margin-bottom:0.7rem;">
                  <span style="font-size:0.65rem; font-weight:500; letter-spacing:0.22em; text-transform:uppercase; color:#c9ab8b;">{'03 · Formátum & csomag paraméterek' if is_hu else '03 · Format & Pack Parameters'}</span>
                  <span id="customSizeHint" style="font-size:0.62rem; letter-spacing:0.14em; text-transform:uppercase; color:rgba(242,236,226,0.52);">{'Válassz vagy adj meg egyedit' if is_hu else 'Pick preset or custom cm'}</span>
                </div>
                <div id="formatChips" class="chip-row"></div>
                <div id="customTileRow" class="custom-size-bar" hidden>
                  <div class="arch-row-2">
                    <div class="arch-field">
                      <label for="customTileW"><span>{'Lap szélessége' if is_hu else 'Tile Width'}</span><span style="color:#c9ab8b;">cm</span></label>
                      <input id="customTileW" class="arch-input arch-input--num tabular" type="number" step="0.5" min="2" max="320" value="45" />
                    </div>
                    <div class="arch-field">
                      <label for="customTileL"><span>{'Lap hossza' if is_hu else 'Tile Length'}</span><span style="color:#c9ab8b;">cm</span></label>
                      <input id="customTileL" class="arch-input arch-input--num tabular" type="number" step="0.5" min="2" max="320" value="90" />
                    </div>
                  </div>
                </div>
              </div>
              <div id="band3ParamsRow" class="arch-row-3" style="padding-top:0.85rem; border-top:1px solid rgba(231,224,212,0.12);">
                <div id="packField" class="arch-field"><label for="packYield"><span>{'Doboz / Csomag' if is_hu else 'Box / Pack'}</span><span class="u-area" style="color:#c9ab8b;">m²</span></label><input id="packYield" class="arch-input tabular" type="number" step="0.01" value="1.44" /></div>
                <div class="arch-field"><label for="extraParam"><span id="lblExtraParam">{'Fugaszélesség' if is_hu else 'Grout Joint'}</span><span id="unitExtraParam" style="color:#c9ab8b;">mm</span></label><input id="extraParam" class="arch-input tabular" type="number" step="0.5" value="2.0" /></div>
                <div class="arch-field"><label for="unitPrice"><span id="lblUnitPrice">{'Egységár' if is_hu else 'Unit Price'}</span><span id="priceCurTag" style="color:#c9ab8b;">{'Ft' if is_hu else '€'}</span></label><input id="unitPrice" class="arch-input tabular" type="number" step="1" value="{'38000' if is_hu else '95'}" /></div>
              </div>
            </div>
          </div>

          <!-- RIGHT: FLUSH TOP-ALIGNED SMOKED ESPRESSO SPECIFICATION DOSSIER -->
          <aside class="spec-dossier" aria-live="polite">
            <div>
              <div class="dossier-head">
                <div style="display:flex; align-items:center; gap:0.7rem;">
                  <img id="dosBrandLogo" src="/assets/brand/logo-mark-light.png" data-default-src="/assets/brand/logo-mark-light.png" alt="Nami Home" style="height:26px; max-width:96px; width:auto; object-fit:contain;" />
                  <div style="line-height:1.15;">
                    <span id="dosBrandTitle" style="display:block; font-size:0.58rem; letter-spacing:0.24em; text-transform:uppercase; color:#b5987a; font-weight:500;">Specification Dossier</span>
                    <span id="dosDiscipline" style="display:block; font-size:0.68rem; letter-spacing:0.16em; text-transform:uppercase; color:rgba(231,224,212,0.55); margin-top:0.2rem;"></span>
                    <span id="dosBrandContact" hidden style="display:block; font-size:0.62rem; color:rgba(231,224,212,0.52); margin-top:0.15rem;"></span>
                  </div>
                </div>
                <span class="tabular" style="font-size:0.58rem; letter-spacing:0.22em; text-transform:uppercase; color:rgba(231,224,212,0.4);">REF · 2026</span>
              </div>

              <div style="padding:0.9rem 0 0.85rem;">
                <h2 id="dosRoom" style="font-size:1.3rem; font-weight:300; letter-spacing:-0.015em; color:#e7e0d4;">{'Anyagszükséglet' if is_hu else 'Material estimate'}</h2>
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
                <div id="proExtraRows" class="pro-rows" hidden>
                  <div class="dossier-row"><span id="proRow1L"></span><strong id="proRow1V" class="tabular"></strong></div>
                  <div class="dossier-row"><span id="proRow2L"></span><strong id="proRow2V" class="tabular"></strong></div>
                </div>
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

              {('''<div id="postExportTrigger" class="post-export-toast no-print" hidden>
                <button type="button" id="postExportClose" class="post-export-toast__close" aria-label="Bezárás">×</button>
                <strong style="display:block; color:#b5987a; font-size:0.62rem; letter-spacing:0.2em; text-transform:uppercase; margin-bottom:0.28rem;">Tervezőknek · Ingyenes 10 oldalas Gyorspuska</strong>
                Tervezz bárhonnan iPad-en SketchUp-pal &amp; mutasd be terveidet élő 1:1 VR-ban ingyenes Twinmotion-nel — gyorsabb ügyfél-jóváhagyásért.
                <a href="/hu/kurzus/?utm_source=calculator&amp;utm_medium=post_export" data-track="course_cta_click" data-track-label="post_export" style="display:inline-block; margin-top:0.35rem; color:#e7e0d4; text-decoration:underline; text-underline-offset:3px; font-weight:500;">Gyorspuska letöltése &amp; Luca kurzusa →</a>
              </div>''') if is_hu else ''}

              <p style="margin-top:0.8rem; font-size:0.68rem; line-height:1.5; color:rgba(242,236,226,0.58);">
                <strong style="color:#f2ece2; font-weight:500;">{'Stúdió tipp:' if is_hu else 'Studio Tip:'}</strong>
                {'Pontos vágáskiosztással átlagosan 10–15% kő- és burkolatveszteség spórolható meg.' if is_hu else 'Millimeter cut-plans & slab matching typically save 10–15% stone waste.'}
              </p>
            </div>
          </aside>
        </div>

        <!-- SEO Dedicated Calculator Switcher Strip -->
        <nav class="seo-calc-nav no-print" aria-label="{'Szakosított kalkulátorok' if is_hu else 'Dedicated Calculators'}">
          <span style="color:rgba(242,236,226,0.48);">{'Közvetlen eszközök:' if is_hu else 'Direct Tools:'}</span>
          {seo_nav_html}
        </nav>

        <!-- Consolidated Multi-Room Schedule -->
        <div id="schedule-section" style="margin-top:2rem; padding-top:1.75rem; border-top:1px solid var(--rule-dark);">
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

        {('''<!-- HU-Only Soft Editorial Course Banner (Hidden in B2B ?partner= / iframe mode) -->
        <div id="huCourseBanner" class="course-bridge no-print">
          <div style="max-width:48rem;">
            <p class="label-caps" style="color:#b5987a; margin-bottom:0.45rem;">Tervezőknek &amp; Hallgatóknak · Nami Academy</p>
            <p style="font-size:1.02rem; font-weight:300; color:#e7e0d4; line-height:1.6;">
              Lakberendező vagy, vagy most tanulod a szakmát? Tervezz bárhonnan iPad-en SketchUp-pal, és nyerd el az ügyfelek bizalmát <strong style="color:#b5987a; font-weight:500;">élő 1:1 Twinmotion VR bejárással</strong> — felesleges módosítási körök és íróasztalhoz kötöttség nélkül.
            </p>
          </div>
          <a href="/hu/kurzus/?utm_source=calculator&amp;utm_medium=editorial_banner" data-track="course_cta_click" data-track-label="editorial_banner" class="btn btn--sand btn--sm" style="white-space:normal; text-align:center;">Töltsd le az ingyenes 10 oldalas Gyorspuskát &amp; nézd meg Luca kurzusát →</a>
        </div>''') if is_hu else ''}
      </div>
    </section>

    <!-- Multi-Brand Distributor Embed Section -->
    <section class="band-charcoal no-print" id="partner-embed" style="padding-block:4rem;">
      <div class="wrap grid-12">
        <div class="col-5">
          <p class="label-caps" style="color:var(--clay); margin-bottom:0.85rem;">{'Forgalmazóknak & Bemutatótermeknek' if is_hu else 'Multi-Brand Distributor Embed'}</p>
          <h2 class="display-md">{'Használd saját bemutatótermed nevével.' if is_hu else 'Co-brand for your showroom—free.'}</h2>
          <p style="margin-top:0.85rem; font-size:0.9rem; color:var(--light-55); line-height:1.65;">
            {'Nincs szükség programozásra: használd a közvetlen bemutatótermi linket tableten/QR-kódon, vagy illeszd be az 1 soros iframe kódot a weboldaladba.' if is_hu else 'Zero development required: open the direct showroom link on tablets/QR cards or drop the 1-line iframe embed into any website.'}
          </p>
          <div class="arch-field" style="margin-top:1.5rem;">
            <label for="partnerNameInput">{'Bemutatóterem / Forgalmazó neve' if is_hu else 'Distributor / Showroom Name'}</label>
            <input id="partnerNameInput" class="arch-input" type="text" value="Atelier Surface &amp; Stone Budapest" />
          </div>
          <div class="btn-pair" style="margin-top:1.35rem;">
            <button type="button" class="btn btn--sand btn--sm" id="previewPartnerBtn">{'Partner mód előnézet' if is_hu else 'Preview Showroom Mode'}</button>
            <button type="button" class="btn btn--outline-white btn--sm" id="copyEmbedBtn">{'Kód másolása' if is_hu else 'Copy Iframe Code'}</button>
          </div>
          <p id="copyEmbedStatus" style="margin-top:0.75rem; font-size:0.8rem; color:var(--clay);"></p>
        </div>
        <div class="col-7">
          <p class="label-caps" style="margin-bottom:0.5rem;">Iframe Embed (1-Line Copy &amp; Paste)</p>
          <pre class="code-block" id="embedCodeBox"></pre>
          <p class="label-caps" style="margin:1.25rem 0 0.5rem;">{'Közvetlen Tablet / QR-kód Link (0 kódolás)' if is_hu else 'Direct Tablet / QR Showroom Link (Zero Code)'}</p>
          <pre class="code-block" id="partnerLinkBox"></pre>
        </div>
      </div>
    </section>

    <!-- Below-the-Fold SEO Architect Guide + Cut-Loss Reference Table + FAQ (Google & AI LLM Authority) -->
    <section class="guide-band">
      <div class="wrap guide-grid">
        <div>
          <p class="label-caps label-caps--dark" style="margin-bottom:0.85rem;">{'Belsőépítész Módszertan & Képletek' if is_hu else 'Architectural Estimating Standard'}</p>
          <h2 class="display-sm">{meta['hu_guide_title'] if is_hu else meta['en_guide_title']}</h2>
          <p style="margin-top:1rem; color:var(--ink-muted); font-size:0.96rem; line-height:1.75;">
            {meta['hu_guide_lead'] if is_hu else meta['en_guide_lead']}
          </p>
          <table class="guide-table">
            <thead>
              <tr>
                <th>{'Fektetési mód / Anyag' if is_hu else 'Pattern / Material'}</th>
                <th>{'Ráhagyás' if is_hu else 'Cut Loss'}</th>
                <th>{'Kivitelezési norma' if is_hu else 'Site Specification'}</th>
              </tr>
            </thead>
            <tbody>{table_html}</tbody>
          </table>
        </div>

        <div>
          <p class="label-caps label-caps--dark" style="margin-bottom:0.85rem;">{'Gyakori kérdések (GYIK)' if is_hu else 'Frequently Asked Questions'}</p>
          <div class="ruled-list">{faq_html}</div>
          <div style="margin-top:2rem; padding:1.5rem; background:var(--sand); border-left:2px solid var(--clay-deep);">
            <p style="font-size:0.86rem; color:var(--ink); line-height:1.65;">
              <strong>{'Kivitelezésre kész burkolatkiosztás kell?' if is_hu else 'Need a millimeter tile-cut & millwork plan?'}</strong>
              {COVERAGE[lang]}
            </p>
            <button type="button" class="btn btn--dark btn--sm" style="margin-top:1rem;" data-open-booking>{'Ingyenes 30 perces konzultáció' if is_hu else 'Book Free 30-Min Consultation'}</button>
          </div>
        </div>
      </div>
    </section>
    '''

    extra_graph = [
        {
            "@type": "SoftwareApplication",
            "name": meta['hu_title'].split('|')[0].strip() if is_hu else meta['en_title'].split('|')[0].strip(),
            "applicationCategory": "DesignApplication",
            "operatingSystem": "Web, iOS, Android",
            "inLanguage": "hu" if is_hu else "en",
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "HUF" if is_hu else "EUR"},
            "creator": {"@id": f"{DOMAIN}/#organization"}
        },
        {
            "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]
        }
    ]
    title = meta['hu_title'] if is_hu else meta['en_title']
    desc = meta['hu_desc'] if is_hu else meta['en_desc']
    og_map = {
        'hub': '/assets/renders/open-plan-living-with-primavera-oak-5.jpg',
        'tile': '/assets/renders/bathroom-1.jpg',
        'floor': '/assets/renders/oak-and-stone-modern-living-room-17.jpg',
        'wp': '/assets/renders/halo3.jpg',
    }
    return render_shell(route_key, lang, title, desc, body, extra_graph=extra_graph, solid_header=True, extra_scripts='<script src="/calculator.min.js?v=16" defer></script>', og_image=og_map.get(preset))


def page_kurzus_hu():
    sprint_modules = [
        ("01", "iPad SketchUp · Alaprajz & helyszíni felmérés bárhonnan",
         "10–15 perces gyakorlati leckék: tiszta falstruktúra, rétegrend és arányok felépítése iPad-en Apple Pencil-lel — akár közvetlenül az ügyfél lakásában, vagy utazás közben."),
        ("02", "iPad SketchUp · Térszervezés, gipszkarton & világítási sávok",
         "Rejtett függönykarnisok, álmennyezeti fényvályúk, falburkolati ritmusok és nyílászáró-arányok modellezése a Nami Home stúdió szabványa szerint."),
        ("03", "iPad SketchUp · Egyedi konyhák, kőszigetek & bútor-ergonómia",
         "Monolit kőszigetek, rejtett gépfalak, gardróbszobák és milliméterpontos bútortömegek, amelyek a kivitelezésnél és az asztalosműhelyben is működnek."),
        ("04", "iPad SketchUp · Anyagkiosztás, rendszerezés & tiszta VR export",
         "Hibamentes csoportosítás, textúra-igazítás és könnyű fájlstruktúra előkészítése, hogy a modell egyetlen kattintással hibátlanul megnyíljon Twinmotion-ben."),
        ("05", "PC / Mac · Ingyenes Twinmotion alapok: természetes fény & anyagok",
         "Hogyan hozz ki fotorealisztikus travertint, füstölt tölgyet, mészfestéket és rétegzett esti hangulatfényeket a teljesen ingyenes Twinmotion felületén."),
        ("06", "PC / Mac · 1:1 VR bejárás, élő ügyfél-prezentáció & látvány export",
         "Valós léptékű 1:1 VR séta beállítása, gyors kameraállások és élő anyag-/fénypróba az ügyféllel — hogy a döntések magabiztosan, felesleges módosítási körök nélkül szülessenek meg.")
    ]
    course_faqs = [
        ("Kell iPad a kurzushoz, vagy PC/Mac-en is elvégezhető?",
         "A 3 hetes sprint 1–4. modulja iPad SketchUp-ra épül, de minden modellezési logika, rétegezés és térszervezési lépés ugyanúgy követhető PC/Mac SketchUp-on is. Az 5–6. modul (ingyenes Twinmotion & 1:1 VR) eleve PC/Mac-en fut — az Élő Konyhatervező Workshop pedig iPad nélkül is teljes értékűen elvégezhető."),
        ("Valóban teljesen ingyenes a Twinmotion?",
         "Igen. Az Epic Games Twinmotion Community Edition licence 1 millió dollár alatti éves árbevételű stúdióknak és egyéni tervezőknek teljesen ingyenes (0 Ft) — beleértve a valós idejű renderelést és az 1:1 VR módot is."),
        ("Szükséges VR-szemüveg a kurzus elvégzéséhez?",
         "Nem kötelező! A Twinmotion valós idejű 3D bejárást és fotorealisztikus képeket/videókat VR-szemüveg nélkül, monitoron és interaktív felhő-linken is nyújt. Megmutatjuk azt is, hogyan csatlakoztathatsz később VR-szemüveget (pl. Meta Quest) az 1:1 méretarányú ügyfél-élményhez."),
        ("Heti hány órát vesz igénybe a 3 hetes sprint?",
         "A tananyag tudatosan rövid, 10–15 perces, fókuszált leckékre van bontva. Heti 3–4 órával (napi kb. 30–40 perc gyakorlással) kényelmesen, aktív munka vagy iskola mellett is elvégezhető 3 hét alatt.")
    ]

    mod_html = "".join(
        f'<div class="process-row"><span class="process-row__num tabular">{n}</span><h3 class="display-sm">{t}</h3><p style="color:var(--ink-muted);">{d}</p></div>'
        for n, t, d in sprint_modules
    )
    faq_html = "".join(
        f'<details class="faq-item"{" open" if i == 0 else ""}><summary>{q}</summary><p class="faq-item__body">{a}</p></details>'
        for i, (q, a) in enumerate(course_faqs)
    )

    body = f'''
    <!-- 1. HERO (Dark Gallery) -->
    <section class="course-hero">
      <div class="wrap course-hero__grid">
        <div>
          <p class="label-caps" style="color:#b5987a; margin-bottom:1.1rem;">Nami Academy · 3 hetes online sprint tervezőknek &amp; hallgatóknak</p>
          <h1 class="display-lg" style="font-size:clamp(2.25rem, 4.1vw, 3.85rem); line-height:1.08;">
            Tervezz bárhonnan <strong style="font-weight:500;">iPad-en SketchUp-pal</strong> — és keltsd életre 1:1 VR-ban az ingyenes Twinmotion-nel.
          </h1>
          <p style="margin-top:1.45rem; font-size:1.04rem; color:rgba(242,236,226,0.78); max-width:40rem; line-height:1.75;">
            Ismerős, amikor az ügyfél nem látja át a 2D alaprajzot, ezért hetekig húzódnak a módosítási körök — miközben te az íróasztalhoz vagy kötve? Tanuld meg Luca Thomson mobilis, stúdióban bevált rendszerét: <strong style="color:#f4efe6; font-weight:500;">helyszíni iPad modellezés + élő 1:1 VR bemutatás</strong>, hogy az ügyfél már az első találkozón magabiztosan mondjon igent.
          </p>
          <div class="course-hero-actions" style="margin-top:2rem; display:flex; flex-wrap:wrap; gap:0.85rem; align-items:center;">
            <a href="#vip-waitlist" class="btn btn--sand" data-track="course_cta_click" data-track-label="kurzus_hero_cta">Kérem az ingyenes 10 oldalas Gyorspuskát + próbaórát →</a>
            <a href="#ido-szimulator" class="btn btn--outline-white">Mennyi időt nyerhetsz? ↓</a>
          </div>

          <div class="course-stat-row">
            <div><span class="tabular" style="font-size:1.45rem; font-weight:200; color:#e7e0d4;">3 hét · 6 modul</span><p style="font-size:0.68rem; letter-spacing:0.18em; text-transform:uppercase; color:var(--light-55); margin-top:0.25rem;">10–15 perces leckék</p></div>
            <div><span class="tabular" style="font-size:1.45rem; font-weight:200; color:#b5987a;">0 Ft</span><p style="font-size:0.68rem; letter-spacing:0.18em; text-transform:uppercase; color:var(--light-55); margin-top:0.25rem;">Twinmotion + 1:1 VR</p></div>
            <div><span class="tabular" style="font-size:1.45rem; font-weight:200; color:#e7e0d4;">1–2 kör</span><p style="font-size:0.68rem; letter-spacing:0.18em; text-transform:uppercase; color:var(--light-55); margin-top:0.25rem;">Gyorsabb jóváhagyás</p></div>
            <div><span class="tabular" style="font-size:1.45rem; font-weight:200; color:#e7e0d4;">10 oldal</span><p style="font-size:0.68rem; letter-spacing:0.18em; text-transform:uppercase; color:var(--light-55); margin-top:0.25rem;">Ingyenes PDF Gyorspuska</p></div>
          </div>
        </div>

        <div>
          <div style="aspect-ratio:4/5; overflow:hidden; border:1px solid var(--rule-dark); max-width:450px; margin-inline:auto; position:relative;">
            <img src="/assets/renders/open-plan-living-with-primavera-oak-5.jpg" alt="SketchUp iPad és Twinmotion 1:1 VR belsőépítészeti látványterv — Nami Home Diósd" width="1588" height="991" style="width:100%; height:100%; object-fit:cover;" />
            <div style="position:absolute; inset:auto 0 0 0; padding:1.15rem 1.25rem; background:linear-gradient(180deg, transparent, rgba(17,16,14,0.88));">
              <p style="font-size:0.62rem; letter-spacing:0.22em; text-transform:uppercase; color:#b5987a;">Valós Nami Home projekt · 200 m² Diósd</p>
              <p style="font-size:0.84rem; color:#e7e0d4; margin-top:0.2rem; font-weight:300;">Teljes modell, egyedi konyha &amp; 1:1 VR bejárás</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 2. INTERAKTÍV MUNKAFOLYAMAT & IDŐNYERESÉG SZIMULÁTOR (1 slider, 2–15 projekt/év) -->
    <section class="band-charcoal" id="ido-szimulator" style="padding-block:4.5rem;">
      <div class="wrap">
        <div class="roi-panel">
          <div style="display:flex; flex-wrap:wrap; justify-content:space-between; align-items:flex-end; gap:1rem 2rem;">
            <div style="max-width:40rem;">
              <p class="label-caps" style="color:#b5987a; margin-bottom:0.55rem;">Munkafolyamat &amp; Időnyereség · 2D bizonytalanság helyett 1:1 VR tisztánlátás</p>
              <h2 class="display-sm" style="color:#e7e0d4;">Mennyi időt és felesleges módosítási kört nyersz vissza egy év alatt?</h2>
            </div>
            <div style="text-align:right;">
              <span style="display:block; font-size:0.64rem; letter-spacing:0.2em; text-transform:uppercase; color:var(--light-55);">Éves projektjeid száma</span>
              <strong id="wfProjVal" class="tabular" style="font-size:2.1rem; font-weight:200; color:#b5987a; line-height:1.1;">6 projekt</strong>
            </div>
          </div>

          <div style="margin-top:1.5rem;">
            <label for="wfProjRange" class="skip-link">Éves lakberendezési projektek száma</label>
            <input id="wfProjRange" class="arch-range" type="range" min="2" max="15" step="1" value="6" style="width:100%;" />
            <div style="display:flex; justify-content:space-between; margin-top:0.5rem; font-size:0.7rem; letter-spacing:0.14em; color:rgba(242,236,226,0.58);" class="tabular">
              <span>2 projekt (hallgató / induló)</span>
              <span>6 projekt (szabadúszó)</span>
              <span>10 projekt (aktív tervező)</span>
              <span>15 projekt (stúdió)</span>
            </div>
          </div>

          <div class="roi-metrics">
            <div class="roi-metric">
              <p style="font-size:0.64rem; letter-spacing:0.2em; text-transform:uppercase; color:var(--light-55);">Visszanyert munkaóra / év</p>
              <p id="wfHoursVal" class="roi-metric__val tabular">108 óra</p>
              <p style="font-size:0.74rem; color:rgba(242,236,226,0.58); margin-top:0.25rem;">Helyszíni iPad felmérés → dupla rajzolás nélkül</p>
            </div>
            <div class="roi-metric">
              <p style="font-size:0.64rem; letter-spacing:0.2em; text-transform:uppercase; color:var(--light-55);">Felszabaduló munkanap / év</p>
              <p id="wfDaysVal" class="roi-metric__val tabular" style="color:#b5987a;">~14 munkanap</p>
              <p style="font-size:0.74rem; color:rgba(242,236,226,0.58); margin-top:0.25rem;">Kevesebb elhúzódó módosítás, több kreatív fókusz</p>
            </div>
            <div class="roi-metric">
              <p style="font-size:0.64rem; letter-spacing:0.2em; text-transform:uppercase; color:var(--light-55);">Ügyfél-jóváhagyás 1:1 VR-ban</p>
              <p class="roi-metric__val tabular">1–2 kör</p>
              <p style="font-size:0.74rem; color:rgba(242,236,226,0.58); margin-top:0.25rem;">4–5 bizonytalan 2D kör helyett · 0 Ft Twinmotion</p>
            </div>
          </div>

          <div style="margin-top:1.65rem; display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:1rem; padding-top:1.25rem; border-top:1px solid rgba(231,224,212,0.1);">
            <p style="font-size:0.84rem; color:rgba(242,236,226,0.74);">
              Tiszta 3D alapmodell, amelyet élőben megmutathatsz az ügyfélnek — és hibátlanul átadhatsz asztalosnak, kivitelezőnek vagy külső látványtervező partnernek is. Ajándék <strong style="color:#f4efe6; font-weight:500;">Nami Studio PRO</strong> anyagkalkulátorral.
            </p>
            <a href="#vip-waitlist" class="btn btn--sand btn--sm" data-track="course_cta_click" data-track-label="workflow_cta">Kérem az ingyenes Gyorspuskát →</a>
          </div>
        </div>
      </div>
    </section>

    <!-- 3. KINEK SZÓL A KURZUS (3 kártya — Warm Alabaster) -->
    <section class="band-paper reveal" style="padding-block:5.5rem;">
      <div class="wrap">
        <div style="max-width:42rem; margin-bottom:3rem;">
          <p class="label-caps label-caps--dark" style="margin-bottom:0.85rem;">Kinek szól a 3 hetes sprint?</p>
          <h2 class="display-md">Három szint, egy közös cél: helyfüggetlen tervezés &amp; magabiztos ügyfél-igen.</h2>
        </div>
        <div class="audience-3">
          <div class="audience-card">
            <p class="label-caps label-caps--dark" style="margin-bottom:0.65rem;">01 · Hallgatók</p>
            <h3 class="display-sm">Lakberendező &amp; belsőépítész tanulók</h3>
            <p style="margin-top:0.85rem; color:var(--ink-muted); font-size:0.94rem; line-height:1.7;">
              Akik nem nehézkes, elavult szoftverekkel akarnak hónapokat tölteni, hanem már az első vizsgamunkájukat 1:1 VR sétával és tiszta portfólió-prezentációval szeretnék bemutatni.
            </p>
          </div>
          <div class="audience-card">
            <p class="label-caps label-caps--dark" style="margin-bottom:0.65rem;">02 · Kezdő szabadúszók</p>
            <h3 class="display-sm">Önállóan induló tervezők</h3>
            <p style="margin-top:0.85rem; color:var(--ink-muted); font-size:0.94rem; line-height:1.7;">
              Akik ki akarnak tűnni a lapos 2D alaprajzok és moodboardok tömegéből — hogy az ügyfelek már az első találkozón átlássák a teret, kevesebb legyen a bizonytalankodás, és gyorsabban születhessen döntés.
            </p>
          </div>
          <div class="audience-card">
            <p class="label-caps label-caps--dark" style="margin-bottom:0.65rem;">03 · Gyakorló tervezők</p>
            <h3 class="display-sm">Aktív stúdiók &amp; tervezők</h3>
            <p style="margin-top:0.85rem; color:var(--ink-muted); font-size:0.94rem; line-height:1.7;">
              Akik helyszíni felmérés közben, bemutatóteremben vagy utazás alatt iPad-en modelleznének, és élő, valós idejű fény- és anyagpróbával lépnének a prémium 1:1 VR ügyfélélményre.
            </p>
          </div>
        </div>
      </div>
    </section>

    <!-- 4. 3 HETES SPRINT TEMATIKA (6 modul, 10–15 perc + AI bónusz teaser) -->
    <section class="band-paper reveal" style="padding-top:0; padding-bottom:5.5rem;">
      <div class="wrap">
        <div style="max-width:46rem; margin-bottom:2.75rem;">
          <p class="label-caps label-caps--dark" style="margin-bottom:0.85rem;">Tematika · 3 hetes sprint · 6 modul · 10–15 perces leckék</p>
          <h2 class="display-md">iPad SketchUp-tól a fotorealisztikus, ingyenes Twinmotion 1:1 VR-ig.</h2>
        </div>
        <div class="ruled-list">{mod_html}</div>

        <!-- AI Bonus Teaser -->
        <div style="margin-top:2.25rem; padding:1.75rem 2rem; background:var(--sand); border-left:2px solid var(--clay-deep); display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:1.25rem;">
          <div style="max-width:44rem;">
            <p class="label-caps label-caps--dark" style="margin-bottom:0.4rem;">+ AI Bónusz Előzetes · Hamarosan az induló csoportnak</p>
            <p style="font-size:0.96rem; color:var(--ink); line-height:1.65;">
              <strong>AI-támogatott koncepció &amp; hangulat-variációk:</strong> hogyan generálj másodpercek alatt anyag- és fényvariációkat közvetlenül a pontos SketchUp vázad fölé — hogy az ügyfél már az első egyeztetésen beleszeressen az irányba.
            </p>
          </div>
          <span class="tabular" style="font-size:0.7rem; letter-spacing:0.2em; text-transform:uppercase; color:var(--clay-deep); font-weight:500;">VIP Listásoknak Ingyenes Bónusz</span>
        </div>
      </div>
    </section>

    <!-- 5. ÉLŐ TEMATIKUS WORKSHOP (Budapest / Online — iPad nélkül is!) -->
    <section class="band-charcoal" id="workshop" style="padding-block:5.5rem;">
      <div class="wrap grid-12" style="align-items:center;">
        <div class="col-6">
          <p class="label-caps" style="color:#b5987a; margin-bottom:0.85rem;">Élő Tematikus Workshop · Budapest / Online · 1 napos intenzív</p>
          <h2 class="display-md" style="color:#e7e0d4;">Egyedi Konyhatervezés &amp; 1:1 VR Workshop — Asztalosműhely szemmel.</h2>
          <p style="margin-top:1.15rem; font-size:0.96rem; color:rgba(231,224,212,0.74); line-height:1.75;">
            A konyha a legdrágább és legkockázatosabb helyiség minden projektben. Ezen az 1 napos, gyakorlati intenzíven mesterasztalos partnereinkkel szerzett gyártási tapasztalatainkkal mutatjuk meg, mitől lesz egy konyha nemcsak szép, hanem hibátlanul gyártható is.
          </p>
          <ul style="margin-top:1.35rem; list-style:none; display:grid; gap:0.65rem; font-size:0.9rem; color:rgba(231,224,212,0.8);">
            <li>✓ Konyhai ergonómia, munkaháromszög és közlekedési méretek a gyakorlatban</li>
            <li>✓ Monolit kősziget csomópontok, rejtett gépfalak és villany/víz kiállási csapdák</li>
            <li>✓ A leggyakoribb asztalos-gyártási hibák, amelyeket már a 3D tervben kivédesz</li>
            <li>✓ Élő 1:1 VR konyha-bejárás — <strong style="color:#b5987a; font-weight:500;">azoknak is tökéletes, akiknek nincs iPad-jük!</strong></li>
          </ul>
          <div style="margin-top:1.85rem;">
            <a href="#vip-waitlist" id="selectWorkshopBtn" class="btn btn--sand" data-track="course_cta_click" data-track-label="workshop_cta">Jelentkezem a Workshop értesítőre →</a>
          </div>
        </div>
        <div class="col-6">
          <div style="aspect-ratio:16/11; overflow:hidden; border:1px solid var(--rule-dark);">
            <img src="/assets/renders/modern-oak-kitchen-with-stone-island-22.jpg" alt="Egyedi tölgyfa konyha és monolit kősziget — Nami Home Konyhatervező Workshop" style="width:100%; height:100%; object-fit:cover;" loading="lazy" />
          </div>
          <p style="margin-top:0.85rem; font-size:0.8rem; color:var(--light-55);">
            Élő esettanulmány: egyedi füstölt tölgy konyha és monolit kősziget — a 3D modelltől az asztalos gyártmánytervig.
          </p>
        </div>
      </div>
    </section>

    <!-- 6. LUCÁRÓL & VALÓS NAMI HOME RENDEREK -->
    <section class="band-paper reveal" style="padding-block:5.5rem;">
      <div class="wrap">
        <div class="grid-12" style="align-items:center;">
          <div class="col-5">
            <div style="aspect-ratio:4/5; overflow:hidden; max-width:400px;">
              <img src="/assets/team/luca.jpg" alt="Luca Thomson — a Nami Home alapítója és a SketchUp + VR kurzus oktatója" style="width:100%; height:100%; object-fit:cover; object-position:top center;" loading="lazy" />
            </div>
          </div>
          <div class="col-7">
            <p class="label-caps label-caps--dark" style="margin-bottom:0.85rem;">Az oktató · Luca Thomson · Nami Home</p>
            <h2 class="display-md">Aktív lakberendezőtől tanulsz, aki a saját terveit le is kivitelezi.</h2>
            <p style="margin-top:1.25rem; color:var(--ink-muted); font-size:0.98rem; line-height:1.8;">
              A legtöbb szoftvertanfolyam ott ér véget, ahol a valódi projekt elkezdődik. A Nami Home-nál nemcsak megtervezzük, hanem Magyarországon partnereinkkel meg is valósítjuk a belső tereket és az egyedi konyhákat.
            </p>
            <p style="margin-top:1rem; color:var(--ink-muted); font-size:0.98rem; line-height:1.8;">
              Ezért a kurzusban pontosan azt a letisztult, mobilis iPad SketchUp + ingyenes Twinmotion 1:1 VR rendszert kapod meg, amivel mi magunk is nap mint nap dolgozunk a 200 m²-es budapesti és nemzetközi projekteken — nulla felesleges elmélettel.
            </p>
            <div style="margin-top:1.75rem; display:grid; grid-template-columns:repeat(3, minmax(0, 1fr)); gap:0.75rem;">
              <div style="aspect-ratio:4/3; overflow:hidden;"><img src="/assets/renders/open-plan-living-with-primavera-oak-5.jpg" alt="Nami Home nappali látványterv" width="1588" height="991" style="width:100%; height:100%; object-fit:cover;" loading="lazy" /></div>
              <div style="aspect-ratio:4/3; overflow:hidden;"><img src="/assets/renders/modern-oak-kitchen-with-stone-island-22.jpg" alt="Nami Home egyedi konyha látványterv" width="1590" height="989" style="width:100%; height:100%; object-fit:cover;" loading="lazy" /></div>
              <div style="aspect-ratio:4/3; overflow:hidden;"><img src="/assets/renders/bathroom-1.jpg" alt="Nami Home travertin fürdőszoba látványterv" width="1584" height="993" style="width:100%; height:100%; object-fit:cover;" loading="lazy" /></div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 7. VIP ELŐJEGYZÉS + AZONNALI 10 OLDALAS PDF GYORSPUSKA -->
    <section class="band-dark" id="vip-waitlist" style="padding-block:5.5rem;">
      <div class="wrap grid-12" style="align-items:start;">
        <div class="col-5">
          <p class="label-caps" style="color:#b5987a; margin-bottom:0.85rem;">VIP Előjegyzés + Azonnali Ajándék PDF</p>
          <h2 class="display-md" style="color:#e7e0d4;">Töltsd le most az ingyenes 10 oldalas Gyorspuskát.</h2>
          <p style="margin-top:1rem; font-size:0.95rem; color:var(--light-55); line-height:1.75;">
            A regisztráció után <strong style="color:#e7e0d4; font-weight:500;">azonnal megnyílik a letöltési gomb</strong> a 10 oldalas SketchUp iPad + Twinmotion 1:1 VR Gyorspuskához, emellett elsőként kapsz meghívót az ingyenes próbaórára és a nyitó csoport VIP árára.
          </p>
          <ul style="margin-top:1.5rem; list-style:none; display:grid; gap:0.65rem; font-size:0.86rem; color:rgba(231,224,212,0.72);">
            <li>✓ Azonnali letöltés: 10 oldalas iPad SketchUp + Twinmotion Gyorspuska (PDF)</li>
            <li>✓ Meghívó Luca ingyenes élő próbaórájára</li>
            <li>✓ VIP nyitóár + ajándék Nami Studio PRO (saját logós PDF kalkulátor)</li>
          </ul>
        </div>

        <div class="col-7">
          <form id="kurzusWaitlistForm" data-endpoint="" data-web3forms-key="e6355201-d24e-452b-b5c8-c8104d4d19c3" style="border:1px solid var(--rule-dark); border-top:2px solid #b5987a; background:#171513; padding:clamp(1.5rem, 3vw, 2.25rem);" novalidate>
            <input type="checkbox" name="botcheck" tabindex="-1" autocomplete="off" style="display:none" aria-hidden="true" />
            <div style="display:grid; gap:1.25rem;">
              <div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(210px, 1fr)); gap:1rem;">
                <div class="arch-field">
                  <label for="kwName">Keresztnév *</label>
                  <input id="kwName" class="arch-input" type="text" required placeholder="Pl. Eszter" autocomplete="given-name" />
                </div>
                <div class="arch-field">
                  <label for="kwEmail">E-mail *</label>
                  <input id="kwEmail" class="arch-input" type="email" required placeholder="nev@email.hu" autocomplete="email" />
                </div>
              </div>

              <div>
                <span style="display:block; font-size:0.64rem; letter-spacing:0.2em; text-transform:uppercase; color:rgba(231,224,212,0.58);">Mi érdekel a legjobban? (Eszköz / Irány)</span>
                <div class="interest-pills">
                  <label class="interest-pill is-selected">
                    <input type="radio" name="kwInterest" value="ipad_vr" checked />
                    <span><strong>iPad SketchUp + VR</strong> — 3 hetes teljes online sprint</span>
                  </label>
                  <label class="interest-pill">
                    <input type="radio" name="kwInterest" value="pc_twinmotion" />
                    <span><strong>PC/Mac Twinmotion 1:1 VR &amp; AI</strong> — iPad nélküli látványtervezés</span>
                  </label>
                  <label class="interest-pill">
                    <input type="radio" name="kwInterest" value="workshop" />
                    <span><strong>Élő Konyhatervező Workshop</strong> — Budapest / Online (asztalosműhely szemmel)</span>
                  </label>
                </div>
              </div>

              <label class="gdpr-check">
                <input id="kwGdpr" type="checkbox" required />
                <span>Elfogadom az <a href="/hu/adatkezeles/" target="_blank" rel="noopener noreferrer" style="color:#b5987a; text-decoration:underline; text-underline-offset:3px;">adatkezelési tájékoztatót (GDPR)</a>, és hozzájárulok, hogy a Nami Home elküldje az ingyenes 10 oldalas Gyorspuskát, a próbaóra linkjét és a kurzus indulási információit. Bármikor egy kattintással leiratkozhatok.</span>
              </label>

              <p id="kwError" hidden style="padding:0.75rem 0.9rem; border:1px solid rgba(181,152,122,0.6); background:rgba(181,152,122,0.12); font-size:0.82rem; color:#f0eae0;"></p>

              <button type="submit" class="btn btn--sand" style="width:100%; justify-content:center;">Kérem az ingyenes 10 oldalas Gyorspuskát + próbaórát →</button>
            </div>
          </form>

          <!-- Instant Thank You + Direct PDF Download Card -->
          <div id="kwSuccessCard" class="pdf-unlock-card" hidden>
            <p class="label-caps" style="color:#b5987a; margin-bottom:0.55rem;">✓ Sikeres VIP jelentkezés · PDF feloldva</p>
            <h3 class="display-sm" style="color:#e7e0d4;">Köszönjük, <span id="kwSuccessName"></span>! A Gyorspuska készen áll.</h3>
            <p style="margin-top:0.85rem; font-size:0.92rem; color:rgba(231,224,212,0.75); line-height:1.7;">
              Az alábbi gombbal azonnal letöltheted a 10 oldalas <strong>SketchUp iPad + Twinmotion 1:1 VR Gyorspuskát</strong>. A próbaóra időpontjáról és a VIP nyitó kedvezményről e-mailben értesítünk.
            </p>
            <div style="margin-top:1.5rem; display:grid; gap:0.75rem;">
              <a href="/assets/downloads/nami-home-sketchup-ipad-twinmotion-gyorspuska.pdf" download="Nami_Home_SketchUp_iPad_Twinmotion_Gyorspuska_HU.pdf" class="btn btn--sand" data-track="pdf_download" data-track-label="gyorspuska_hu" style="width:100%; justify-content:center;">10 oldalas Gyorspuska letöltése (PDF) ↓</a>
              <a href="/hu/anyagkalkulator/" class="btn btn--outline-white btn--sm" style="width:100%; justify-content:center;">Vissza az Anyagkalkulátorhoz</a>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 8. MINI-FAQ (4 kérdés) -->
    <section class="band-paper reveal" style="padding-block:5.5rem;">
      <div class="wrap" style="max-width:56rem;">
        <p class="label-caps label-caps--dark" style="margin-bottom:0.85rem;">Gyakori kérdések a kurzusról</p>
        <h2 class="display-md" style="margin-bottom:2.25rem;">Minden fontos tudnivaló röviden.</h2>
        <div class="ruled-list">{faq_html}</div>
      </div>
    </section>
    '''

    extra_graph = [
        {
            "@type": "Course",
            "name": "iPad SketchUp + Ingyenes Twinmotion 1:1 VR Kurzus — Luca Thomson | Nami Home",
            "description": "3 hetes gyakorlati magyar nyelvű online sprint belsőépítészeknek és lakberendezőknek: helyfüggetlen iPad SketchUp modellezés + ingyenes Twinmotion élő 1:1 VR bejárás a gyorsabb ügyfél-jóváhagyásért. Élő Egyedi Konyhatervezés Workshoppal és ingyenes 10 oldalas Gyorspuskával.",
            "inLanguage": "hu",
            "timeRequired": "P3W",
            "provider": {"@id": f"{DOMAIN}/#organization"},
            "instructor": {"@type": "Person", "name": "Luca Thomson", "jobTitle": "Alapító & Vezető Tervező"},
            "hasCourseInstance": {
                "@type": "CourseInstance",
                "courseMode": "online",
                "courseWorkload": "PT4H"
            }
        },
        {
            "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in course_faqs]
        }
    ]
    title = "iPad SketchUp + Twinmotion 1:1 VR Kurzus | Nami Home"
    desc = "Tervezz bárhonnan iPad-en SketchUp-pal és prezentálj élő 1:1 VR-ban ingyenes Twinmotion-nel. 3 hetes sprint + ingyenes 10 oldalas PDF Gyorspuska!"
    return render_shell('kurzus', 'hu', title, desc, body, extra_graph=extra_graph, solid_header=True, hu_only_path='/hu/kurzus/', og_image='/assets/renders/modern-oak-kitchen-with-stone-island-22.jpg')


BUILDERS = {
    'home':         page_home,
    'about':        page_about,
    'projects':     page_projects,
    'services':     page_services,
    'process':      page_process,
    'calculator':   lambda l: page_calculator(l, 'hub'),
    'calc_tile':    lambda l: page_calculator(l, 'tile'),
    'calc_floor':   lambda l: page_calculator(l, 'floor'),
    'calc_wp':      lambda l: page_calculator(l, 'wp'),
    'faq':          page_faq,
    'contact':      page_contact,
    'privacy':      page_privacy,
}

_IMG_DIM_CACHE = {}


def _get_img_dims(rel_path):
    if rel_path in _IMG_DIM_CACHE:
        return _IMG_DIM_CACHE[rel_path]
    p = ROOT / rel_path.lstrip('/')
    dims = None
    if p.exists():
        try:
            with Image.open(p) as im:
                dims = im.size
        except Exception:
            dims = None
    _IMG_DIM_CACHE[rel_path] = dims
    return dims


def optimize_images_in_html(html):
    # 1. Serve WebP in fullscreen lightbox attributes too
    def _lb_webp(m):
        src = m.group(1)
        if src.endswith(('.jpg', '.jpeg', '.png')):
            wp = Path(src).with_suffix('.webp').as_posix()
            if (ROOT / wp.lstrip('/')).exists():
                return f'data-lightbox="{wp}"'
        return m.group(0)

    html = re.sub(r'data-lightbox="(/assets/[^"]+)"', _lb_webp, html)

    # 2. Ensure every <img src="/assets/..."> has exact width/height, decoding="async", and <picture> WebP source
    def _enhance_img(tag, already_in_picture):
        src_m = re.search(r'\bsrc="(/assets/[^"]+)"', tag)
        if not src_m:
            return tag
        src = src_m.group(1)
        dims = _get_img_dims(src)
        if dims and 'width=' not in tag and 'height=' not in tag:
            tag = tag[:-2] + f' width="{dims[0]}" height="{dims[1]}" />' if tag.endswith('/>') else tag[:-1] + f' width="{dims[0]}" height="{dims[1]}">'
        if 'decoding=' not in tag:
            tag = tag[:-2] + ' decoding="async" />' if tag.endswith('/>') else tag[:-1] + ' decoding="async">'
        if not already_in_picture and src.endswith(('.jpg', '.jpeg', '.png')) and 'id="dosBrandLogo"' not in tag:
            wp = Path(src).with_suffix('.webp').as_posix()
            if (ROOT / wp.lstrip('/')).exists():
                return f'<picture><source srcset="{wp}" type="image/webp" />{tag}</picture>'
        return tag

    # Handle existing <picture> blocks vs standalone <img> tags without double-wrapping
    parts = re.split(r'(<picture>.*?</picture>)', html, flags=re.S)
    for i, part in enumerate(parts):
        if part.startswith('<picture>'):
            parts[i] = re.sub(r'<img\b[^>]*>', lambda m: _enhance_img(m.group(0), True), part)
        else:
            parts[i] = re.sub(r'<img\b[^>]*>', lambda m: _enhance_img(m.group(0), False), part)
    return "".join(parts)


def minify_assets():
    css_src = (ROOT / 'styles.css').read_text(encoding='utf-8')
    (ROOT / 'styles.min.css').write_text(rcssmin.cssmin(css_src), encoding='utf-8')
    for js_name in ('app.js', 'calculator.js', 'nami-particles.js'):
        src = (ROOT / js_name).read_text(encoding='utf-8')
        out = ROOT / js_name.replace('.js', '.min.js')
        out.write_text(rjsmin.jsmin(src), encoding='utf-8')


def apply_base_path(html, base):
    if not base:
        return html
    b = '/' + base.strip('/')
    return re.sub(r'(\b(?:href|src|srcset|data-lightbox|data-default-src)=")/(?!/)', rf'\1{b}/', html)


def write_page(url_path, html, base=''):
    rel = url_path.strip('/')
    target = (ROOT / rel / 'index.html') if rel else (ROOT / 'index.html')
    target.parent.mkdir(parents=True, exist_ok=True)
    html = optimize_images_in_html(html)
    target.write_text(apply_base_path(html, base), encoding='utf-8')


def page_404():
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>404 — Page Not Found | Nami Home</title>
  <meta name="robots" content="noindex, follow" />
  <meta name="theme-color" content="#11100e" />
  <link rel="icon" type="image/png" href="/assets/brand/favicon.png" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@200;300;400;500;600&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="/styles.min.css?v=32" />
</head>
<body style="background:var(--dark); color:var(--paper-pure); min-height:100vh; display:flex; flex-direction:column;">
  <header class="site-header is-solid">
    <div class="header-inner">
      <a href="/" class="brand-logo" id="nfBrand" aria-label="Nami Home">
        <img src="/assets/brand/logo-horizontal-light.png" alt="Nami Home Design" width="175" height="44" />
      </a>
      <div class="header-right">
        <div class="lang-switch" aria-label="Language">
          <a href="/hu/" id="nfHu">HU</a>
          <span class="lang-switch__sep">|</span>
          <a href="/" id="nfEn">EN</a>
        </div>
      </div>
    </div>
  </header>

  <main style="flex:1; display:flex; align-items:center; justify-content:center; padding:8rem 1.5rem 5rem; text-align:center;">
    <div style="max-width:38rem; width:100%;">
      <img src="/assets/brand/logo-mark-light.png" alt="Nami Home" width="42" height="76" style="margin:0 auto 2rem; height:58px; width:auto; opacity:0.88;" />
      <p class="label-caps" style="justify-content:center; color:#b5987a; margin-bottom:1.1rem;" id="nfKicker">404 · Page Not Found</p>
      <h1 class="display-md" style="color:var(--paper-pure);" id="nfTitle">This space hasn’t been built yet.</h1>
      <p style="margin-top:1.15rem; color:var(--light-75); font-size:0.98rem; line-height:1.75;" id="nfCopy">
        The address you followed may have moved or no longer exists. Explore our projects, services, or return to the homepage.
      </p>
      <div class="btn-pair btn-pair--center" style="margin-top:2.4rem;">
        <a href="/" class="btn btn--white" id="nfHome">Back to Home</a>
        <a href="/projects/" class="btn btn--outline-white" id="nfProj">View Projects</a>
      </div>
      <p style="margin-top:1.75rem; font-size:0.78rem; letter-spacing:0.18em; text-transform:uppercase; color:var(--light-55);">
        <a href="/calculator/" id="nfCalc" style="text-decoration:underline; text-underline-offset:4px;">Material Calculator</a>
        &nbsp;·&nbsp;
        <a href="/contact/" id="nfContact" style="text-decoration:underline; text-underline-offset:4px;">Contact Studio</a>
      </p>
    </div>
  </main>

  <script>
    (function () {{
      var p = window.location.pathname || '';
      var hu = p.indexOf('/hu') === 0 || (navigator.language || '').toLowerCase().indexOf('hu') === 0;
      if (hu) {{
        document.documentElement.lang = 'hu';
        document.title = '404 — Az oldal nem található | Nami Home';
        document.getElementById('nfBrand').href = '/hu/';
        document.getElementById('nfHu').className = 'is-active';
        document.getElementById('nfKicker').textContent = '404 · Az oldal nem található';
        document.getElementById('nfTitle').textContent = 'Ez a tér még nem épült meg.';
        document.getElementById('nfCopy').textContent = 'A keresett oldal áthelyezésre került vagy már nem létezik. Nézd meg referenciáinkat, vagy térj vissza a kezdőlapra.';
        var h = document.getElementById('nfHome'); h.href = '/hu/'; h.textContent = 'Vissza a kezdőlapra';
        var pr = document.getElementById('nfProj'); pr.href = '/hu/projektek/'; pr.textContent = 'Munkáink';
        var c = document.getElementById('nfCalc'); c.href = '/hu/anyagkalkulator/'; c.textContent = 'Anyagkalkulátor';
        var ct = document.getElementById('nfContact'); ct.href = '/hu/kapcsolat/'; ct.textContent = 'Kapcsolat';
      }} else {{
        document.getElementById('nfEn').className = 'is-active';
      }}
    }})();
  </script>
</body>
</html>'''


def write_redirect(src_path, target_path, base=''):
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>Redirecting — Nami Home</title>
  <meta name="robots" content="noindex, follow" />
  <link rel="canonical" href="{DOMAIN}{target_path}" />
  <meta http-equiv="refresh" content="0; url={target_path}" />
  <script>window.location.replace("{target_path}" + window.location.search + window.location.hash);</script>
</head>
<body>
  <p>Redirecting to <a href="{target_path}">{target_path}</a>…</p>
</body>
</html>'''
    write_page(src_path, html, base=base)


def main():
    import sys
    base = ''
    if '--base' in sys.argv:
        i = sys.argv.index('--base')
        if i + 1 < len(sys.argv):
            base = sys.argv[i + 1]
    minify_assets()
    for key, en_p, hu_p, *_ in ROUTES:
        write_page(en_p, BUILDERS[key]('en'), base=base)
        write_page(hu_p, BUILDERS[key]('hu'), base=base)
    write_page('/hu/kurzus/', page_kurzus_hu(), base=base)
    write_redirect('/en/', '/', base=base)
    write_redirect('/llms/', '/llms.txt', base=base)
    write_redirect('/llms-full/', '/llms-full.txt', base=base)
    (ROOT / '404.html').write_text(apply_base_path(optimize_images_in_html(page_404()), base), encoding='utf-8')
    print(f'Rebuilt & minified all {len(ROUTES) * 2 + 1} pages + 404.html + llms redirects ({len(ROUTES)} EN + {len(ROUTES) + 1} HU, base="{base or "/"}")!')


if __name__ == '__main__':
    main()
