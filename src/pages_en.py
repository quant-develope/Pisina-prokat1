"""English pages, part 1: navigation, form, home, projects, FAQ, contact, privacy, 404.
Part 2 (pool types) in pages_en2.py, part 3 (build, planning, care) in pages_en3.py. Same keys as the Greek pages."""

AREA = "Attica, the islands, all of Greece"

NAV = [("villa", "Villas & Airbnb"), ("hotel", "Hotels"), ("skimmer", "Pools"), ("liner", "Liner"), ("projects", "Projects"),
       ("faq", "FAQ"), ("contact", "Contact")]

MENU = [
    ("For holiday lets", [("villa", "Pool for villas & Airbnb"), ("hotel", "Hotel pool"),
                          ("rentready", "Ready before the season"), ("rentcare", "Care during the season")]),
    ("Prefab pools", [("skimmer", "Skimmer pool"), ("overflow", "Overflow pool"),
                      ("raised", "Raised pool"), ("lap", "Lap pool"), ("family", "Family pool")]),
    ("Materials & equipment", [("frame", "Steel frame"), ("liner", "Haogenplast liner"), ("colours", "Water colour"),
                               ("steps", "Steps & benches"), ("coping", "Coping & surround"), ("equipment", "Plant room"),
                               ("salt", "Salt water pool"), ("heat", "Warm water"), ("lights", "LED lighting")]),
    ("Before you start", [("visit", "Site visit"), ("permit", "Pool permit"), ("timeline", "Timeline"),
                          ("price", "What sets the price"), ("offer", "What the quote includes"), ("vs", "Prefab or concrete"),
                          ("warranty", "Warranty")]),
    ("Care", [("weekly", "Weekly care"), ("cloudy", "Cloudy or green water"), ("winter", "Winter closing"),
              ("cover", "Cover & safety")]),
    ("Pisina Prokat - Spartakos", [("projects", "Projects"), ("faq", "FAQ"), ("contact", "Contact")]),
]

FORM = dict(eb="Free quote", h="Tell us about your space. The quote is free and commits you to nothing.",
            p="Fill in the basics. Our technician calls you, we book a site visit and you get a written, itemised quote for your own pool.",
            perks=["We usually answer the same day", "Written quote per item, no small print", "One crew from the dig to the first swim"],
            name="Name", phone="Phone", area="Area or island of the property", type="What are you interested in",
            opts=["Pool for a villa / Airbnb", "Hotel pool", "Overflow", "Pool for my home", "Not sure yet"],
            dims="Rough size of the space", msg="Anything else?", send="Get my quote", alt="or send the same via",
            note="Your details go only to our technician.", privt="Privacy")


def _home(p, B):
    L = lambda k: B.path_of("en", k)  # noqa: E731
    pc = lambda n, s="(min-width: 1000px) 30vw, 100vw": B.pic(n, "en", s, zoom=False)  # noqa: E731
    svc = [("villa", "pisina-psifida-deck-vradini", "Pool for villas & Airbnb", "Built in winter, photos that bring bookings in summer."),
           ("hotel", "pisina-me-xaplostres-kai-deck", "Hotel pool", "For studios, apartments and small hotels with many bathers."),
           ("overflow", "pisina-yperxeilisis-skouro-liner", "Overflow pool", "The mirror surface that stands out on booking platforms."),
           ("rentready", "pisina-prokat-thea-thalassa", "Ready before the season", "The calendar counted back from the first booking."),
           ("rentcare", "tirkouaz-nero-pisinas-leuko-liner", "Care during the season", "Automation and a routine for every changeover."),
           ("family", "skalia-se-olo-to-platos-pisinas", "Shallow zone for children", "For properties that host families.")]
    cards = "".join('<a href="%s">%s<span><b>%s</b><small>%s</small><i>Find out more →</i></span></a>' % (L(k), pc(n), t, s) for k, n, t, s in svc)
    places = "".join("<span>%s</span>" % x for x in ["Limnos", "Mykonos", "Rhodes", "Corfu", "Salamina", "Oropos", "Trikala", "Kallithea", "Attica"] * 2)
    return """<section class="hero"><div class="w hero-g">
 <div>
  <p class="eyebrow">Pools for villas, Airbnb and hotels · Greece</p>
  <h1>A pool for your villa or holiday let, <em>built in winter</em>, ready for the first booking</h1>
  <p class="lead">Prefab pools for rental villas, Airbnb, studios and small hotels in Greece. Galvanised steel frame, Haogenplast liner with a 10-year written warranty, equipment for many bathers and one crew from the site visit to the first fill.</p>
  <ul class="ticks"><li>Built out of season, no lost bookings</li><li>Automatic disinfection for houses with changing guests</li><li>Pool and hot tub for a guesthouse on Limnos</li></ul>
  <div class="cta"><a class="btn btn-l" href="#forma">Get a free quote</a><a class="btn btn-wa btn-l" href="https://wa.me/{wa}">{wai}Send a photo on WhatsApp</a></div>
  <p class="hero-note">Or call: <a href="tel:+302121048320">+30 212 104 8320</a> · Monday–Saturday</p>
 </div>
 <figure class="arch">{hero}<figcaption>{hero_cap}</figcaption></figure>
</div></section>
{form1}
{trust}
<div class="places" aria-label="Where we have built pools"><div class="places-t">{places}</div></div>
<section class="band"><div class="w"><div class="bh"><div><p class="eyebrow">What we build</p><h2>Choose your pool. We take care of the rest.</h2></div><a href="{lap}">Lap pools too →</a></div>
<div class="svc">{cards}</div></div></section>
<section class="band band-sand"><div class="w">
 <div class="bh"><div><p class="eyebrow">Why prefab</p><h2>The same pool, without months of building work</h2></div><a href="{vs}">Prefab or concrete? The comparison →</a></div>
 <div class="pgain">
  <div><h3>Without a factory-made frame</h3><ul><li>Formwork, rebar, concrete and waiting for it to cure.</li><li>Different trades for every stage.</li><li>A schedule that slips with every rainy day.</li><li>A crack in the concrete means breaking it open.</li></ul></div>
  <div><h3>With a Pisina Prokat - Spartakos frame</h3><ul><li>Steel panels made to the millimetre in the factory.</li><li>One crew from the first measurement to the first swim.</li><li>You know from day one when you will be swimming.</li><li>In 15 or 20 years only the liner changes, not the pool.</li></ul></div>
 </div>
</div></section>
<section class="band"><div class="w">
 <div class="bh"><div><p class="eyebrow">From frame to water</p><h2>How a prefab pool comes together</h2></div><a href="{frame}">The frame up close →</a></div>
 <div class="ba">
  <figure><span class="tag">1 · Frame</span>{ba1}<figcaption>The panels go up and are braced from outside.</figcaption></figure>
  <figure><span class="tag">2 · Liner</span>{ba2}<figcaption>The membrane covers floor, walls and steps.</figcaption></figure>
  <figure><span class="tag">3 · Water</span>{ba3}<figcaption>Filling, equipment set-up, first swim.</figcaption></figure>
 </div>
</div></section>
<section class="band band-ink"><div class="w">
 <div class="bh"><div><p class="eyebrow">How we work</p><h2>Four steps, one person in charge</h2></div><a href="{timeline}">The full timeline →</a></div>
 <ol class="steps"><li><b>Call or photo</b>Tell us what you have in mind and where.</li><li><b>Site visit</b>We measure and check ground, access, power and water.</li><li><b>Written quote</b>Every job listed, with a drawing and materials.</li><li><b>Build & handover</b>Frame, liner, filling and a walk-through.</li></ol>
</div></section>
{reviews}
<section class="band"><div class="w two">
 <div>{liner_fig}</div>
 <div><p class="eyebrow">Haogenplast liner</p><h2>You choose the colour of the water</h2>
 <p>The same water looks turquoise over a white liner, sea-green over sand, deep blue over charcoal. We bring samples to the site visit so you can see them in the light of your own garden.</p>
 <p><a href="{colours}">How to choose a colour →</a> · <a href="{liner}">All about the liner →</a></p></div>
</div></section>
<section class="band band-sand"><div class="w"><div class="bh"><div><p class="eyebrow">Projects</p><h2>Pools we have handed over</h2></div><a href="{erga}">All photos →</a></div>
{gal}</div></section>
<section class="band"><div class="w two">
 <div class="offer"><p class="eyebrow">Our promise</p><h2>What you get along with the pool</h2>
 <ul class="ticks"><li>A written quote with every job and material listed</li><li>Haogenplast liner with a 10-year written warranty</li><li>Equipment set up and explained at handover</li><li>Phone and WhatsApp for anything you need afterwards</li></ul>
 <a class="btn" href="#forma">Ask for a quote</a></div>
 <div><p class="eyebrow">Guides</p><h2>Before you decide</h2>
 <ul class="guide-list"><li><a href="{permit}">Do I need a permit?</a></li><li><a href="{price}">What the price depends on</a></li><li><a href="{visit}">What happens at the site visit</a></li><li><a href="{salt}">Salt or chlorine</a></li><li><a href="{heat}">Warm water from April</a></li><li><a href="{weekly}">How much care it needs</a></li></ul></div>
</div></section>
""".format(wa=B.WA, wai=B.WA_ICON, form1=B.form("en", "Find out what pool fits your space", "forma"),
           trust=B.trust("en"), reviews=B.reviews("en"), places=places, cards=cards,
           hero=B.pic("pisina-petrino-spiti-limnos", "en", "(min-width: 1000px) 40vw, 100vw", eager=True),
           hero_cap=B.PHOTOS["pisina-petrino-spiti-limnos"][1],
           ba1=pc("skeletos-pisinas-prokat-panels", "(min-width: 1000px) 30vw, 33vw"),
           ba2=pc("gkri-liner-pisinas-topothetisi", "(min-width: 1000px) 30vw, 33vw"),
           ba3=pc("tirkouaz-nero-pisinas-leuko-liner", "(min-width: 1000px) 30vw, 33vw"),
           liner_fig=B.fig("liner-psifida-gemisma-pisinas", "en"),
           gal=B.gallery(["pisina-prokat-thea-thalassa", "anthraki-liner-pisina-skalia", "yperypsomeni-pisina-fotismeni",
                          "pisina-me-xaplostres-kai-deck"], "en", "gal gal-4"),
           lap=L("lap"), vs=L("vs"), frame=L("frame"), timeline=L("timeline"), colours=L("colours"), liner=L("liner"), erga=L("projects"),
           permit=L("permit"), price=L("price"), visit=L("visit"), salt=L("salt"), heat=L("heat"), weekly=L("weekly"))


HOME = dict(path="/en/", title="Pools for villas, Airbnb & hotels | Pisina Prokat - Spartakos",
            desc="Prefab pools for rental villas, Airbnb, studios and hotels in Greece: built out of season, equipment for many bathers, 10-year liner warranty. Free quote.",
            h1="Pools for villas and holiday lets", short="Home", hero="pisina-petrino-spiti-limnos", body=_home, cls="home", form_id="forma-2",
            form_title="Ready? The quote is free.",
            faq=[("How soon can I swim?", "Building on site takes weeks, because the frame arrives ready-made and there is no concrete to cure. The exact schedule, together with the time for the approval, is written in the quote."),
                 ("How much does it cost?", "We don't give 'from' prices, because two pools of the same size can differ a lot in digging, equipment and access. After the site visit you get a written quote with every job listed, free of charge."),
                 ("Do you work outside Attica?", "Yes, all over Greece. We have handed over pools on Limnos, Mykonos, Rhodes, Corfu and Salamina, and in Oropos and Trikala."),
                 ("What warranty do I get?", "The Haogenplast liner has a 10-year written warranty. Equipment is covered by each manufacturer's warranty, and we stand behind our own work.")],
            faq_title="What everyone asks before they call")


def _projects(p, B):
    groups = [("Pools in gardens and on terraces", ["pisina-prokat-thea-thalassa", "pisina-petrino-spiti-limnos", "pisina-gazon-xylini-stefani",
                                                    "pisina-me-xaplostres-kai-deck", "skouro-liner-pisina-deck", "anthraki-liner-pisina-skalia"]),
              ("Overflow and raised pools", ["pisina-yperxeilisis-skouro-liner", "pisina-yperxeilisis-thea-lofoi", "yperypsomeni-pisina-me-kanape",
                                             "yperypsomeni-pisina-fotismeni", "kanali-yperxeilisis-schara-konta", "pisina-ydromasaz-limnos-pergola"]),
              ("After dark", ["pisina-limnos-fota-vrady", "fotismos-pisinas-led-vrady", "pisina-psifida-deck-vradini", "skouro-liner-pisina-kipos-vrady"]),
              ("During construction", ["skeletos-pisinas-prokat-panels", "ekskafi-pisinas-panels-solines", "antiridies-panels-pisinas-prokat",
                                       "dapedo-pisinas-prokat-prin-liner", "gooniaka-skalia-pisinas-prokat", "skeletos-yperypsomenis-pisinas",
                                       "kanali-yperxeilisis-skeletos", "skimmer-pisinas-prokat-panel", "xylino-deck-pisinas-kataskevi"]),
              ("Liner, steps and details", ["gkri-liner-pisinas-topothetisi", "skalia-pisinas-leuko-liner", "skalia-se-olo-to-platos-pisinas",
                                            "liner-psifida-gemisma-pisinas", "pisina-prokat-gemisma-liner-ammou", "stomio-epistrofis-pisinas-liner",
                                            "anoxeidoti-skala-pisinas", "stefani-pisinas-marmaro-leuko", "xylini-stefani-pisinas-leptomereia"])]
    out = """<section class="phero"><div class="w">{crumbs}<p class="eyebrow">Projects</p><h1>Projects: prefab pools we have built</h1>
<p class="lead">Photos from real projects, from Limnos to Corfu: finished pools, pools at night and moments from construction. Tap a photo to see it large.</p>
<div class="cta"><a class="btn" href="#forma">I want a quote too</a><a class="btn btn-wa" href="https://wa.me/{wa}">{wai}WhatsApp</a></div></div></section>""".format(
        crumbs=B.crumbs(p), wa=B.WA, wai=B.WA_ICON)
    for h, names in groups:
        out += '<section class="band"><div class="w"><h2>%s</h2>%s</div></section>' % (h, B.gallery(names, "en"))
    out += B.trust("en") + B.reviews("en")
    return out


PAGES = {"home": HOME}

PAGES["projects"] = dict(
    slug="erga", short="Projects", title="Projects: photos of our prefab pools | Pisina Prokat - Spartakos",
    desc="Photos of prefab pools we have built: Limnos, gardens, terraces, overflow pools, lighting at night and construction stages.",
    h1="Projects", hero="pisina-petrino-spiti-limnos", body=_projects,
    rel=["overflow", "hotel", "raised", "villa"])


def _faq(p, B):
    return """<section class="phero"><div class="w">{crumbs}<p class="eyebrow">FAQ</p><h1>Frequently asked questions about prefab pools</h1>
<p class="lead">The answers we give on the phone every day, gathered on one page. If your question is missing, message us on WhatsApp.</p></div></section>""".format(crumbs=B.crumbs(p))


PAGES["faq"] = dict(
    slug="erotiseis", short="FAQ", title="Prefab pool FAQ: lifespan, permit, timing | Pisina Prokat - Spartakos",
    desc="Answers about prefab pools: lifespan, permit, build time, liner, electricity, water, winter, warranty and how the price is worked out.",
    h1="FAQ", hero="tirkouaz-nero-pisinas-leuko-liner", body=_faq, faq_title="The answers",
    faq=[("What exactly is a prefab pool?", 'A permanent pool whose walls are galvanised steel panels, made in a factory and bolted together on site, sealed with a PVC liner. See <a href="/en/skeletos-pisinas-prokat/">the frame</a> and <a href="/en/liner-haogenplast/">the liner</a>.'),
         ("How long does it last?", "The frame never touches the water and is made to live in the ground, so it lasts for decades. The liner has a 10-year written warranty and usually lasts longer. When it wears out, only the liner is replaced."),
         ("Do I need a building permit?", 'For a pool with up to 50 m² of water surface, a small-scale works approval prepared by an engineer is usually enough. More on the <a href="/en/adeia-gia-pisina-prokat/">pool permit</a> page.'),
         ("How long does construction take?", 'Weeks, not months. The exact time depends on size, ground, access and equipment, and it is written in the quote. See <a href="/en/chronodiagramma-kataskevis/">the timeline</a>.'),
         ("Can I choose any shape?", "Rectangle, L-shape, with a recess for steps or a bench. The panels give straight lines. The liner is cut to the exact final shape."),
         ("What depth do you recommend?", "For most family pools 1.20 to 1.50 m. Less for small pools and spas. We don't recommend head-first dives in private pools of this depth."),
         ("How much electricity does it use?", 'The pump is the biggest consumer. With a variable-speed pump and a good schedule, consumption drops noticeably. See <a href="/en/michanostasio-pisinas/">plant room</a>.'),
         ("How much water does the first fill need?", "As much as the pool's volume: length × width × average depth. An 8 × 4 m pool with an average depth of 1.40 m needs about 45 cubic metres. On islands it often comes by water truck."),
         ("What happens in winter?", 'The pool stays full. We lower the level a little, protect the pipes and put on a cover. See <a href="/en/xeimerino-kleisimo-pisinas/">winter closing</a>.'),
         ("Do you build on islands?", 'Yes. Panels and liner travel easily by truck and ferry, and most of the rental properties we work for are on islands. See <a href="/en/pisina-gia-vila-kai-katalyma/">pools for villas</a>.'),
         ("How is the price worked out?", 'After the site visit, in a written quote per item. We don\'t give "from" prices. See <a href="/en/timi-pisinas-prokat/">what sets the price</a>.'),
         ("Do you build pools for licensed tourist properties?", 'Yes. We adapt the technical details to whatever your engineer specifies for the property. See the <a href="/en/pisina-xenodocheiou/">hotel pool</a>.')],
    rel=["price", "permit", "timeline", "warranty"])


def _contact(p, B):
    return """<section class="phero"><div class="w">{crumbs}<p class="eyebrow">Contact</p><h1>Contact Pisina Prokat - Spartakos</h1>
<p class="lead">The fastest way: a photo of the space on WhatsApp or Viber, with the area and rough dimensions. The technician usually answers the same day. We speak English and Greek.</p>
<div class="cta"><a class="btn" href="tel:{tel}">Call {phone}</a><a class="btn btn-wa" href="https://wa.me/{wa}">{wai}WhatsApp {mobile}</a></div></div></section>
<section class="band"><div class="w contact-g">
 <div class="card"><h2>Details</h2><p><b>Phone:</b> <a href="tel:{tel}">{phone}</a><br><b>WhatsApp · Viber:</b> <a href="https://wa.me/{wa}">{mobile}</a><br><b>Email:</b> <a href="mailto:{email}">{email}</a><br><b>Hours:</b> Monday–Saturday 8:00–20:00</p>
 <p><b>Office:</b> {addr}</p><p>We build at your property, anywhere in Greece.</p>
 <ul class="areas"><li>Attica</li><li>Salamina</li><li>Cyclades</li><li>Dodecanese</li><li>Ionian</li><li>North Aegean</li><li>Thessaly</li></ul></div>
 <div><iframe class="map" title="Map" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q=SPARTAKOS%20PISINA%20Xenofontos%20112%20Kallithea&output=embed"></iframe>
 <p class="small"><a href="{maps}" rel="noopener">Open in Google Maps</a></p></div>
</div></section>""".format(crumbs=B.crumbs(p), tel=B.PHONE_TEL, phone=B.PHONE, wa=B.WA, wai=B.WA_ICON, mobile=B.MOBILE, email=B.EMAIL,
                           addr=B.ADDR["en"], maps=B.MAPS)


PAGES["contact"] = dict(
    slug="epikoinonia", short="Contact", title="Contact us about a prefab pool | Pisina Prokat - Spartakos",
    desc="Phone, WhatsApp, Viber and email for a prefab pool in Greece. Send a photo of your space and get a written quote free of charge.",
    h1="Contact", hero="pisina-me-xaplostres-kai-deck", body=_contact)


PAGES["privacy"] = dict(
    slug="aporrito", short="Privacy", title="Privacy and use of photos | Pisina Prokat - Spartakos",
    desc="How we use the details you send through the quote form, and the terms for using the photos on this website.",
    h1="Privacy", hero="xylini-stefani-pisinas-leptomereia", no_form=True,
    body="""<section class="phero"><div class="w w-n"><h1>Privacy and photos</h1></div></section>
<section class="band"><div class="w w-n prose">
<h2>Who is responsible</h2><p>The «Pisina Prokat - Spartakos» website belongs to Πισίνες Σπάρτακος (Spartakos Pools), Xenofontos 112, 176 74 Kallithea, email pisina.gr@gmail.com.</p>
<h2>What we collect</h2><p>Only what you type into the form: name, phone, area, dimensions and comments. We email them to our technician so they can answer you about your pool. We don't sell them, we don't pass them to third parties for advertising and we don't send newsletters.</p>
<p>The site uses no tracking cookies. Fonts load from Google Fonts and the map from Google Maps, which have their own terms.</p>
<p>You can ask us to delete your details with an email to pisina.gr@gmail.com.</p>
<h2 id="photos">Photos</h2><p>Project photos belong to Πισίνες Σπάρτακος. You may share them with a link to this page. For any other use, ask for permission on the <a href="/en/epikoinonia/">contact page</a>. Liner photos marked "manufacturer photo" belong to Haogenplast.</p>
</div></section>""")

NOT_FOUND = dict(title="Page not found | Pisina Prokat - Spartakos", desc="This address does not exist. See our prefab pools or ask for a quote.",
                 h1="Page not found", hero="tirkouaz-nero-pisinas-leuko-liner",
                 body="""<section class="phero"><div class="w w-n"><h1>Page not found</h1><p class="lead">The address may have changed. Start from the {{k:home|home page}}, the {{k:projects|projects}} or send us a quote request below.</p></div></section>""")

from pages_en2 import PAGES as _P2  # noqa: E402
from pages_en3 import PAGES as _P3  # noqa: E402
PAGES.update(_P2)
PAGES.update(_P3)
