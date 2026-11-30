"""Town pages, Nov 29, 2026. Safe to rerun.

Builds /junk-removal-<town>-va/ pages from the live furniture-removal page
(same header, footer, styles). Each page carries real local info taken ONLY
from the fact-checked guides (guides_data.py, checked Nov 18, 2026): how bulk
pickup works there, the nearest drop-off and donation spots. That local
section is what keeps these from being copy-paste doorway pages.

Also links the towns from every footer, from /service-areas/, and adds them
to sitemap.xml. Then run seo_patch.py (FAQ schema + llms.txt).
Do NOT rerun build_pages.py (it is older than the live pages).
"""
import html
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "furniture-removal" / "index.html"
OLD_NAME = "Furniture, Mattress &amp; Appliance Removal"
OLD_NAME_RAW = "Furniture, Mattress & Appliance Removal"
CHECK = '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path fill="currentColor" d="M9.5 17.5 4 12l1.5-1.5 4 4 9-9L20 6z"/></svg>'
SMS = "sms:+12029997885?&body=Hi%20H%26M%2C%20I%27d%20like%20a%20free%20quote.%20I%27ll%20send%20photos."
CHECKED = "November 18, 2026"

FX = "https://www.fairfaxcounty.gov/publicworks/recycling-trash"
SRC_FX_PICKUP = ("Fairfax County: Special Pickup", FX + "/county-collection-customers/special-pick-up")
SRC_FX_SITES = ("Fairfax County: Locations and Hours", FX + "/locations-hours")
SRC_HABITAT = ("Habitat for Humanity DC-NOVA ReStore: Donation Information", "https://www.habitatdcnova.org/restore/donation-information/")
SRC_GOODWILL = ("Goodwill of Greater Washington: Donation Center Locations", "https://dcgoodwill.org/donation-center-locations/")
SRC_HERNDON = ("Town of Herndon: Trash and Recycling", "https://www.herndon-va.gov/residents/town-services/trash-and-recycling")
SRC_HERNDON_FALL = ("Town of Herndon: Fall Collections", "https://www.herndon-va.gov/departments/public-works/fall-collections")
SRC_LOUDOUN = ("Loudoun County: Landfill", "https://www.loudoun.gov/landfill")
SRC_LOUDOUN_DROP = ("Loudoun County: Recycling Dropoff Centers", "https://www.loudoun.gov/Facilities/Facility/Details/Loudoun-County-Recycling-Dropoff-Centers-146")
SRC_SAVERS = ("Savers Fair Lakes Community Donation Center", "https://stores.savers.com/va/fairfax/community-donation-center-cdc1247.html")

FAIRFAX_PICKUP = [
    "Fairfax County only does special pickups for its own trash customers, which the county says is about 10% of residents.",
    "Most HOAs and neighborhoods have a private hauler. The county says to ask that hauler or use a junk removal service.",
    "County customers schedule pickups ahead of time. A pile can be up to 2 cubic yards, single items under 6 feet long.",
    "Use the county's \"Does Fairfax County Pick Up My Trash?\" lookup, or call 703-802-3322, to see which one you are.",
]
I66 = "I-66 Transfer Station, 4618 West Ox Road, Fairfax. Fairfax County residents only, bring ID or a utility bill. Furniture, mattresses and appliances are charged per item. Electronics and household hazardous waste are free during their posted hours."
HABITAT = "Habitat for Humanity ReStore, 4311 Walney Road, Chantilly. Takes clean, working furniture and appliances, and offers free pickup for large items in Fairfax County. No mattresses."
LOUDOUN_PICKUP = [
    "Loudoun County does not run a bulk pickup program. Curbside service comes from your town, HOA or private hauler.",
    "The county landfill, 21101 Evergreen Mills Road in Leesburg, takes furniture, mattresses, appliances and electronics for a fee. Open Monday to Saturday, 8 a.m. to 4 p.m., Loudoun material only.",
    "The county recycling drop-off centers are for recycling only. Leaving furniture or electronics there counts as illegal dumping.",
    "Electronics and household hazardous waste are collected at scheduled county events. The county has said 2027 electronics events are planned for May, June, September and October.",
]

TOWNS = [
    {
        "slug": "junk-removal-herndon-va", "town": "Herndon", "county": "Fairfax County", "zip": "20170",
        "minutes": "Home base", "near": ["Reston", "Sterling", "Chantilly", "Oak Hill"],
        "lede": "Herndon is home base. Couches, garage piles, leaf cleanup and power washing, usually the same week. Text a photo and get one flat price back.",
        "local_h2": "How junk and leaf pickup works in Herndon",
        "quick": "Inside town limits, the Town of Herndon runs its own trash service, separate from Fairfax County. Bulk items are only picked up as a paid Special Collection you apply for ahead of time, and leaves are vacuumed from the curb on set weeks each fall.",
        "pickup": [
            "Special Collections are optional and paid, priced per 3 cubic yards, up to 9 cubic yards. Furniture is allowed up to 100 pounds per item.",
            "They are not offered on Mondays, Tuesdays or weekends, or during the weeks of Memorial Day, Thanksgiving, Christmas and New Year.",
            "Extra bags or cans next to your Town cart are not collected.",
            "The 2026 vacuum leaf season runs October 12 to December 11, alternating north and south of the W&amp;OD Trail.",
            "The Town does not collect electronics or hazardous waste. It sends residents to the county's I-66 Transfer Station.",
        ],
        "dropoff": [
            "Goodwill Herndon Donation Express, 2525 Centreville Road, Suite 61. Smaller furniture under 50 pounds, no mattresses.",
            "The Closet of the Greater Herndon Area, 845 Station Street. Clothing, housewares and small appliances. No furniture.",
            HABITAT,
        ],
        "guides": [("herndon-bulk-trash-and-leaf-collection", "Herndon bulk trash and leaf collection"), ("where-to-donate-furniture-herndon-reston", "Where to donate furniture near Herndon")],
        "sources": [SRC_HERNDON, SRC_HERNDON_FALL, SRC_GOODWILL],
        "faq": [
            ("Does the Town of Herndon pick up couches and mattresses?", "Only as a paid Special Collection that you apply and pay for ahead of time, and not on Mondays, Tuesdays or weekends. If you want it gone sooner, or it is still inside the house, text us a photo."),
            ("I missed my leaf vacuum week. Can you help?", "Yes. We rake, blow and haul leaves away in one visit, so you do not have to wait for the next round. Send a photo of the yard."),
            ("How fast can you come in Herndon?", "Herndon is home base, so it is usually the fastest place for us to get to. Text a photo and say when you need it done."),
            ("How much does junk removal cost in Herndon?", "It is priced by the job, from your photos: how much there is and how hard it is to get out. You get one clear number back by text."),
        ],
    },
    {
        "slug": "junk-removal-reston-va", "town": "Reston", "county": "Fairfax County", "zip": "20190",
        "minutes": "About 10 minutes", "near": ["Herndon", "Oak Hill", "Vienna", "Great Falls"],
        "lede": "Junk removal, cleanouts and yard work in Reston, about 10 minutes from our Herndon base. Text a photo and get one flat price back.",
        "local_h2": "How bulk pickup works in Reston",
        "quick": "Reston is in Fairfax County, and most Reston homes and clusters have a private trash hauler. Fairfax County only does bulk pickups for its own trash customers, so for most people the answer is your hauler, the county drop-off site, or a junk removal crew.",
        "pickup": FAIRFAX_PICKUP,
        "dropoff": [I66, HABITAT, "Goodwill Herndon Donation Express, 2525 Centreville Road, Suite 61, Herndon. Smaller furniture under 50 pounds, no mattresses."],
        "guides": [("fairfax-county-bulk-pickup", "Fairfax County bulk pickup"), ("where-to-donate-furniture-herndon-reston", "Where to donate furniture near Reston")],
        "sources": [SRC_FX_PICKUP, SRC_FX_SITES, SRC_HABITAT],
        "faq": [
            ("Will Fairfax County pick up my couch in Reston?", "Only if the county is your trash company, which it says is about 10% of residents. Most Reston clusters use a private hauler, so ask them or text us a photo."),
            ("Can you carry things down from a condo or townhouse?", "Yes. Stairs are normal for us. Mention the floor and the path out in your text so the quote covers it."),
            ("Do you do yard cleanup in Reston too?", "Yes. Leaf cleanup, brush, mulch and power washing, all from the same crew."),
            ("How much does junk removal cost in Reston?", "It is priced by the job, from your photos. You get one clear number back by text before we lift anything."),
        ],
    },
    {
        "slug": "junk-removal-fairfax-va", "town": "Fairfax", "county": "Fairfax County", "zip": "22030",
        "minutes": "About 20 minutes", "near": ["Oakton", "Chantilly", "Centreville", "Burke"],
        "lede": "Junk removal, cleanouts and yard work around Fairfax, about 20 minutes from our Herndon base. Text a photo and get one flat price back.",
        "local_h2": "How bulk pickup works around Fairfax",
        "quick": "In Fairfax County, bulk pickup is only for the county's own trash customers, about 10% of residents. Most homes have a private hauler. Inside the City of Fairfax, the City runs its own trash service, so check with the City first.",
        "pickup": FAIRFAX_PICKUP,
        "dropoff": [I66, "Savers, 13067 Fair Lakes Shopping Center. Clothing, housewares, electronics and small furniture. Call ahead for anything big.", HABITAT],
        "guides": [("fairfax-county-bulk-pickup", "Fairfax County bulk pickup"), ("i-66-transfer-station-and-i-95-landfill", "I-66 Transfer Station and I-95 Landfill"), ("mattress-tv-paint-disposal-fairfax-county", "Mattress, TV and paint disposal")],
        "sources": [SRC_FX_PICKUP, SRC_FX_SITES, SRC_SAVERS],
        "faq": [
            ("Will Fairfax County pick up my junk at the curb?", "Only if the county is your trash company, about 10% of residents. Everyone else has a private hauler. Text us a photo if you just want it gone."),
            ("Can I take it to the I-66 Transfer Station myself?", "Yes, if you live in Fairfax County and have a way to haul it. Furniture, mattresses and appliances are charged per item. If you do not have a truck, that is what we are for."),
            ("Do you take mattresses?", "Yes. Donation centers will not take them, and we haul them with the rest of the pile."),
            ("How much does junk removal cost in Fairfax?", "It is priced by the job, from your photos. You get one clear number back by text."),
        ],
    },
    {
        "slug": "junk-removal-chantilly-va", "town": "Chantilly", "county": "Fairfax County", "zip": "20151",
        "minutes": "About 15 minutes", "near": ["Centreville", "Herndon", "Fairfax", "Oak Hill"],
        "lede": "Junk removal, cleanouts and yard work in Chantilly, about 15 minutes from our Herndon base. Text a photo and get one flat price back.",
        "local_h2": "How bulk pickup works in Chantilly",
        "quick": "Chantilly is in Fairfax County. The county only does bulk pickups for its own trash customers, so most Chantilly neighborhoods rely on their private hauler. The good news: the Habitat ReStore is right in Chantilly for anything worth donating.",
        "pickup": FAIRFAX_PICKUP,
        "dropoff": [HABITAT, I66, "Goodwill Centreville, 5077 Westfields Boulevard. Smaller furniture under 50 pounds, no mattresses."],
        "guides": [("where-to-donate-furniture-herndon-reston", "Where to donate furniture near Chantilly"), ("fairfax-county-bulk-pickup", "Fairfax County bulk pickup")],
        "sources": [SRC_HABITAT, SRC_FX_PICKUP, SRC_FX_SITES],
        "faq": [
            ("Can my old furniture be donated instead of dumped?", "If it is clean and works, the Habitat ReStore on Walney Road may take it, and it offers free pickup for large items in Fairfax County. If it is stained or broken, we haul it."),
            ("Will the county pick up bulk trash in Chantilly?", "Only for county trash customers, about 10% of residents. Most neighborhoods have a private hauler."),
            ("Do you do garage and basement cleanouts?", "Yes. We pull out the good stuff for donation and haul the rest in one trip."),
            ("How much does junk removal cost in Chantilly?", "It is priced by the job, from your photos. You get one clear number back by text."),
        ],
    },
    {
        "slug": "junk-removal-centreville-va", "town": "Centreville", "county": "Fairfax County", "zip": "20120",
        "minutes": "About 20 minutes", "near": ["Chantilly", "Fairfax", "Oak Hill", "Burke"],
        "lede": "Junk removal, cleanouts and yard work in Centreville, about 20 minutes from our Herndon base. Text a photo and get one flat price back.",
        "local_h2": "How bulk pickup works in Centreville",
        "quick": "Centreville is in Fairfax County, where bulk pickup is only for the county's own trash customers. Most Centreville neighborhoods have a private hauler, so it comes down to your hauler, a drop-off site or a junk removal crew.",
        "pickup": FAIRFAX_PICKUP,
        "dropoff": ["Goodwill Centreville, 5077 Westfields Boulevard. Smaller furniture under 50 pounds, no mattresses.", HABITAT, I66],
        "guides": [("fairfax-county-bulk-pickup", "Fairfax County bulk pickup"), ("i-66-transfer-station-and-i-95-landfill", "I-66 Transfer Station and I-95 Landfill")],
        "sources": [SRC_FX_PICKUP, SRC_FX_SITES, SRC_GOODWILL],
        "faq": [
            ("Will Fairfax County pick up my couch in Centreville?", "Only if the county is your trash company. Most neighborhoods have a private hauler. Text us a photo if you just want it gone."),
            ("Do you clean out townhouses before a move?", "Yes. Move-out cleanouts are a big part of what we do. Send photos of each room."),
            ("Do you do leaf cleanup in Centreville?", "Yes. Leaves, brush and debris raked, blown and hauled away in one visit."),
            ("How much does junk removal cost in Centreville?", "It is priced by the job, from your photos. You get one clear number back by text."),
        ],
    },
    {
        "slug": "junk-removal-sterling-va", "town": "Sterling", "county": "Loudoun County", "zip": "20164",
        "minutes": "About 15 minutes", "near": ["Herndon", "Ashburn", "Reston", "Chantilly"],
        "lede": "Junk removal, cleanouts and yard work in Sterling, about 15 minutes from our Herndon base. Text a photo and get one flat price back.",
        "local_h2": "How junk disposal works in Sterling",
        "quick": "Sterling is in Loudoun County, and Loudoun has no county bulk pickup at all. It comes down to your HOA, your hauler, the county landfill in Leesburg, or a junk removal crew.",
        "pickup": LOUDOUN_PICKUP,
        "dropoff": [
            "Goodwill Sterling, 22405 Enterprise Street. Smaller furniture under 50 pounds, no mattresses.",
            "Sterling Recycling Center, 46279 West Juniper Avenue. Bottles, cans, paper and cardboard only.",
            "Loudoun County landfill, 21101 Evergreen Mills Road, Leesburg. Furniture, mattresses and appliances for a fee.",
        ],
        "guides": [("loudoun-county-junk-disposal-sterling-ashburn", "Junk and bulk trash in Sterling and Ashburn")],
        "sources": [SRC_LOUDOUN, SRC_LOUDOUN_DROP, SRC_GOODWILL],
        "faq": [
            ("Does Loudoun County pick up bulk trash in Sterling?", "No. Loudoun does not run a bulk pickup program. Ask your HOA or hauler, take it to the Leesburg landfill, or text us a photo."),
            ("Can I leave furniture at the Sterling Recycling Center?", "No. The drop-off centers are for recycling only, and the county treats leaving furniture there as illegal dumping."),
            ("Do you come to Sterling often?", "Yes. It is a short drive from our Herndon base."),
            ("How much does junk removal cost in Sterling?", "It is priced by the job, from your photos. You get one clear number back by text."),
        ],
    },
    {
        "slug": "junk-removal-ashburn-va", "town": "Ashburn", "county": "Loudoun County", "zip": "20147",
        "minutes": "About 20 minutes", "near": ["Sterling", "Herndon", "Reston", "Chantilly"],
        "lede": "Junk removal, cleanouts and yard work in Ashburn, about 20 minutes from our Herndon base. Text a photo and get one flat price back.",
        "local_h2": "How junk disposal works in Ashburn",
        "quick": "Ashburn is in Loudoun County, which has no county bulk pickup. Most Ashburn HOAs have their own hauler, and anything bigger goes to the county landfill in Leesburg or out with a junk removal crew.",
        "pickup": LOUDOUN_PICKUP,
        "dropoff": [
            "Goodwill Dulles, 45380 Manifest Boulevard, Sterling. Smaller furniture under 50 pounds, no mattresses.",
            "Loudoun County landfill, 21101 Evergreen Mills Road, Leesburg. Furniture, mattresses and appliances for a fee.",
            "Habitat for Humanity ReStore, 4311 Walney Road, Chantilly. Offers pickup in limited parts of Loudoun.",
        ],
        "guides": [("loudoun-county-junk-disposal-sterling-ashburn", "Junk and bulk trash in Sterling and Ashburn")],
        "sources": [SRC_LOUDOUN, SRC_GOODWILL, SRC_HABITAT],
        "faq": [
            ("Does my Ashburn HOA trash company take furniture?", "It depends on the hauler and your HOA. Loudoun County itself does not do bulk pickup. Check with your HOA, or text us a photo for one flat price."),
            ("What about old TVs and electronics in Ashburn?", "Loudoun takes electronics at scheduled events or at the landfill for a fee. We can haul TVs with the rest of the pile."),
            ("Do you do yard cleanup in Ashburn?", "Yes. Leaf cleanup, brush, mulch and power washing, from the same crew."),
            ("How much does junk removal cost in Ashburn?", "It is priced by the job, from your photos. You get one clear number back by text."),
        ],
    },
]

SERVICE_CARDS = [
    ("Junk removal &amp; hauling", "Furniture, appliances, garage piles and full loads.", "/junk-removal/"),
    ("Furniture &amp; mattresses", "One couch or a whole room, carried out and hauled off.", "/furniture-removal/"),
    ("Garage, basement &amp; attic cleanouts", "We sort out what can be donated and haul the rest.", "/cleanouts/"),
    ("Yard &amp; leaf cleanup", "Leaves, brush and overgrowth, cleaned up and hauled away.", "/yard-cleanup/"),
    ("Mulching &amp; beds", "Bed cleanup, edging and fresh mulch.", "/mulching/"),
    ("Power washing", "Driveways, patios, decks, fences and siding.", "/power-washing/"),
]


def raw(s: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", s))


def local_section(t: dict) -> str:
    li = lambda items: "\n".join(f"          <li>{x}</li>" for x in items)
    guides = " · ".join(f'<a href="/guides/{g}/">{n}</a>' for g, n in t["guides"])
    srcs = "\n".join(f'          <li><a href="{u}" rel="noopener" target="_blank">{n}</a></li>' for n, u in t["sources"])
    return f"""  <section class="section">
    <div class="container pg-guide" data-reveal>
      <p class="pg-quick"><strong>The short answer</strong>{t['quick']}</p>
        <h2>{t['local_h2']}</h2>
        <ul>
{li(t['pickup'])}
        </ul>
        <h2>Drop-off and donation spots near {t['town']}</h2>
        <ul>
{li(t['dropoff'])}
        </ul>
        <p>More detail in our local guides: {guides}.</p>
      <div class="pg-sources">
        <p>Checked against these official pages on {CHECKED}. Rules, hours and fees change, so confirm with the source before you load the car.</p>
        <ol>
{srcs}
        </ol>
      </div>
    </div>
  </section>

"""


def build(t: dict, tpl: str) -> str:
    s = tpl
    town, county = t["town"], t["county"]
    name = f"Junk Removal &amp; Yard Cleanup in {town}, VA"
    name_raw = raw(name)
    url = f"https://hmjunkland.org/{t['slug']}/"
    title = f"Junk Removal in {town}, VA | H&amp;M Junk Removal &amp; Landscaping"
    desc = f"Junk removal, cleanouts, leaf cleanup and power washing in {town}, VA ({county}). Local student-run crew based in Herndon. Text a photo for a free quote."
    old_title = re.search(r"<title>(.*?)</title>", s).group(1)
    old_desc = re.search(r'<meta name="description" content="([^"]*)"', s).group(1)
    s = s.replace(old_title, title).replace(old_desc, desc)
    s = s.replace("https://hmjunkland.org/furniture-removal/", url)
    s = s.replace('"description": "' + raw(old_desc) + '"', '"description": "' + raw(desc) + '"')
    s = s.replace('"serviceType": "Furniture removal"', '"serviceType": "Junk removal"')
    s = s.replace(f'"name": "{OLD_NAME_RAW}"', f'"name": "{name_raw}"')
    s = re.sub(r'"areaServed": \[.*?\n  \]', '"areaServed": {\n    "@type": "City",\n    "name": "' + town + ', VA"\n  }', s, count=1, flags=re.S)
    # breadcrumb schema: Home > Service Areas > Town
    s = re.sub(r'("@type": "BreadcrumbList",\s*"itemListElement": \[).*?(\n  \])',
               lambda m: m.group(1) + f"""
    {{
      "@type": "ListItem",
      "position": 1,
      "name": "Home",
      "item": "https://hmjunkland.org/"
    }},
    {{
      "@type": "ListItem",
      "position": 2,
      "name": "Service Areas",
      "item": "https://hmjunkland.org/service-areas/"
    }},
    {{
      "@type": "ListItem",
      "position": 3,
      "name": "{town}, VA",
      "item": "{url}"
    }}""" + m.group(2), s, count=1, flags=re.S)
    s = re.sub(r"  <!-- faq-schema -->.*?<!-- /faq-schema -->\n", "", s, flags=re.S)
    s = re.sub(r'<nav class="pg-crumbs" aria-label="Breadcrumb"><ol>.*?</ol></nav>',
               f'<nav class="pg-crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/service-areas/">Service Areas</a></li><li aria-current="page">{town}, VA</li></ol></nav>', s, count=1)
    s = re.sub(r'(<div class="hero-eyebrow"><span class="pulse-dot"></span>).*?(</div>)',
               rf'\g<1>{county} · {t["minutes"] if t["minutes"] == "Home base" else t["minutes"] + " from Herndon"}\2', s, count=1)
    s = re.sub(r'(<p class="pg-lede">).*?(</p>)', lambda m: m.group(1) + t["lede"] + m.group(2), s, count=1)
    s = s.replace("<h1>" + OLD_NAME + "</h1>", "<h1>" + name.replace(" in ", " in <em>").replace(", VA", ", VA</em>") + "</h1>")
    # includes: services with links
    s = s.replace('<span class="kicker-label">What we pick up</span>', f'<span class="kicker-label">What we do in {town}</span>')
    s = s.replace(f"<h2>{OLD_NAME}, <em>done right.</em></h2>", f"<h2>One crew for the whole job <em>in {town}.</em></h2>")
    s = s.replace("Not sure if it is on the list? Text a photo and ask. We will tell you straight.",
                  "Not sure if we do it? Text a photo and ask. We will tell you straight.")
    cards = "\n".join(
        f'        <div class="pg-check-card" data-reveal>\n          <span class="pg-check-ico">{CHECK}</span>\n'
        f'          <h3><a href="{h}">{n}</a></h3>\n          <p>{d}</p>\n        </div>' for n, d, h in SERVICE_CARDS)
    s = re.sub(r'(<div class="pg-check-grid">\n).*?(\n      </div>\n    </div>\n  </section>)',
               lambda m: m.group(1) + cards + m.group(2), s, count=1, flags=re.S)
    # local section right after includes
    marker = '  <section class="section pg-pricing">'
    assert s.count(marker) == 1
    s = s.replace(marker, local_section(t) + marker)
    # pricing wording
    s = s.replace(f"We quote {OLD_NAME.lower()} by the job", "We quote every job by the job")
    # faq
    faq = "\n".join(f'        <details class="pg-faq-item">\n          <summary>{q}</summary>\n          <p>{a}</p>\n        </details>'
                    for q, a in t["faq"])
    s = re.sub(r'(<div class="pg-faq" data-reveal>\n).*?(\n      </div>)', lambda m: m.group(1) + faq + m.group(2), s, count=1, flags=re.S)
    s = s.replace(f"<h2>{OLD_NAME} questions</h2>", f"<h2>{town} junk removal questions</h2>")
    s = s.replace(f"get a price on {OLD_NAME.lower()}", f"get a price in {town}")
    # areas section
    s = s.replace(f"<h2>{OLD_NAME} across <em>Northern Virginia.</em></h2>", f"<h2>{town} and <em>nearby towns.</em></h2>")
    near = " · ".join(t["near"])
    s = re.sub(r'<p class="areas-line">.*?</p>', f'<p class="areas-line">We also work in {near} and across Fairfax and Loudoun counties.</p>', s, count=1)
    main_part, foot = s.split('<footer class="site-footer">', 1)
    main_part = main_part.replace(OLD_NAME, name)
    s = main_part + '<footer class="site-footer">' + foot
    body = s.split("<main", 1)[1].split('pg-related-section')[0]
    body = re.sub(r'<div class="rv-grid">.*?<div class="rv-actions"', "", body, flags=re.S)
    head = s.split("</head>", 1)[0]
    assert "urniture removal" not in head.lower() or "furniture" in desc.lower(), t["slug"]
    assert "Furniture, Mattress" not in body, t["slug"]
    if re.search(r"[–—]", s):
        raise SystemExit("dash in " + t["slug"])
    return s


# footer: link the town names that now have pages
FOOT_OLD = ["          <li>Herndon · Reston · Vienna · Oakton</li>\n",
            "          <li>Oak Hill · Fairfax · Chantilly</li>\n",
            "          <li>Great Falls · McLean · Sterling</li>\n",
            "          <li>Centreville · Ashburn · Burke</li>\n"]


def link(town: str) -> str:
    t = next((x for x in TOWNS if x["town"] == town), None)
    return f'<a href="/{t["slug"]}/">{town}</a>' if t else town


def footer_new(line: str) -> str:
    inner = line.strip()[4:-5]
    return "          <li>" + " · ".join(link(x) for x in inner.split(" · ")) + "</li>\n"


SKIP = {"_deploy", "_preview", "_backups", "preview-redesign", "chats", "public", "_source_assets", "tools"}


def patch_site() -> None:
    n = 0
    for path in sorted(ROOT.rglob("*.html")):
        if SKIP & set(path.relative_to(ROOT).parts):
            continue
        doc = path.read_text(encoding="utf-8")
        new = doc
        for old in FOOT_OLD:
            new = new.replace(old, footer_new(old))
        if path.relative_to(ROOT).as_posix() == "service-areas/index.html":
            for t in TOWNS:
                new = new.replace(f"<strong>{t['town']}</strong>", f'<strong><a href="/{t["slug"]}/">{t["town"]}</a></strong>', 1)
        if new != doc:
            path.write_text(new, encoding="utf-8", newline="\n")
            n += 1
    print("linked towns on", n, "pages")
    sm = ROOT / "sitemap.xml"
    x = sm.read_text(encoding="utf-8")
    add = "".join(f"  <url><loc>https://hmjunkland.org/{t['slug']}/</loc><lastmod>2026-11-29</lastmod></url>\n"
                  for t in TOWNS if t["slug"] not in x)
    if add:
        sm.write_text(x.replace("</urlset>", add + "</urlset>"), encoding="utf-8", newline="\n")
        print("sitemap +", add.count("<url>"))


def main() -> None:
    tpl = TEMPLATE.read_text(encoding="utf-8")
    for t in TOWNS:
        out = ROOT / t["slug"] / "index.html"
        out.parent.mkdir(exist_ok=True)
        doc = build(t, tpl)
        for old in FOOT_OLD:
            doc = doc.replace(old, footer_new(old))
        out.write_text(doc, encoding="utf-8", newline="\n")
        print("wrote", out.relative_to(ROOT))
    patch_site()


if __name__ == "__main__":
    main()
