"""English pages, part 2: pool types and sales pages (service landing pages)."""


def S(**kw):
    kw.setdefault("article", True)
    kw.setdefault("service", True)
    return kw


PAGES = {}

PAGES["skimmer"] = S(
    slug="pisina-prokat-me-skimmer", short="Skimmer pool", kicker="Our most requested pool",
    title="Prefab skimmer pool for gardens and holiday homes",
    desc="Prefab skimmer pool: how it cleans the surface, how many skimmers you need, which coping suits it. Written quote free of charge.",
    h1="Skimmer pool: the safe choice for a home",
    lead="Most of the pools we hand over in gardens are skimmer pools. They work without a balance tank, need a small plant room and are the easiest to look after.",
    ticks=["Smaller plant room, less water to fill", "Water a little below the coping, so waves stay inside", "Goes with any coping: marble, stone, timber"],
    hero="pisina-gazon-xylini-stefani",
    answer="A skimmer is an opening in the pool wall at water level. It collects leaves, dust and oils and sends the water to the filter. It is the simplest and most economical system for a private pool.",
    secs=[
        ("How the water circulates", """<p>The pump draws water from two points: the skimmers at the surface and the main drain on the floor. The water passes through the filter, then through the salt cell or heater if there is one, and returns through the inlets in the walls.</p>
<p>We aim the return inlets so the surface drifts towards the skimmers. That way whatever falls into the water ends up in the basket rather than on the floor.</p>{{ph:skimmer-pisinas-prokat-panel}}"""),
        ("How many skimmers", """<p>As a rule of thumb, one skimmer per 25 m² of water surface. A 7 × 3.5 m pool takes one, a 9 × 4 m pool two. Position matters more than number: skimmers go on the side the prevailing wind pushes the surface towards. We check this at the {{k:visit|site visit}}.</p>"""),
        ("The coping shows, so it matters", """<p>Because the water sits 15 to 20 centimetres below the edge, the coping is part of the picture. White marble for a clean Mediterranean look, timber or composite for warmth, stone for houses with stone walls. All on the {{k:coping|coping and surround}} page.</p>{{ph:xylini-stefani-pisinas-leptomereia}}"""),
        ("Who it suits", """<ul class="ticks"><li>Families who want a pool without fuss.</li><li>Holiday homes that stay closed for weeks: less machinery, fewer surprises.</li><li>Windy plots, where an overflow pool would lose water.</li></ul>
<p>If the plot has a view and the pool is the centrepiece, also look at the {{k:overflow|overflow pool}}.</p>"""),
    ],
    faq=[("Does a skimmer clean worse than an overflow?", "An overflow skims the whole edge, a skimmer specific points. With the right positions and inlets, a skimmer pool stays spotless."),
         ("How often do I empty the basket?", "Usually once a week, more often in autumn with falling leaves. It takes a minute."),
         ("Can it become an overflow pool later?", "Not in practice, because the wall, gutter and plant room all change. We decide before the design.")],
    gal=["pisina-skimmer-mple-liner", "anoxeidoti-skala-pisinas", "pisina-petrino-spiti-limnos"],
    rel=["overflow", "coping", "equipment", "courtyard"])

PAGES["overflow"] = S(
    slug="pisina-prokat-yperxeilisis", short="Overflow pool", kicker="For views and wow",
    title="Prefab overflow pool: water level with the deck",
    desc="Overflow pool with steel frame and liner: gutter and grating, balance tank, dark liner for a mirror finish. Ask for a free quote.",
    h1="Overflow pool: the surface becomes a mirror",
    lead="The water sits exactly level with the deck and spills gently into a gutter with a grating. The pool looks like a lake reflecting the sky, the house and the view.",
    ticks=["Even skimming across the whole surface", "The look that stands out at villas and rentals", "Edge levelled to the millimetre before the liner"],
    hero="pisina-yperxeilisis-skouro-liner",
    answer="In an overflow pool the water spills over the edge into a gutter, flows to a balance tank and the pump sends it from there to the filter. It needs a slightly larger plant room than a skimmer pool, but gives the most striking look.",
    secs=[
        ("Gutter, grating, tank", """<p>The gutter can run around the whole pool or along one or two sides. A grating covers it and you walk on it normally. Below the gutter, pipes take the water to a tank, usually hidden next to the plant room.</p>
<p>In our build the gutter has its own steel frame and is lined with the same liner, so the colour carries on without a break.</p>{{ph:kanali-yperxeilisis-skeletos}}"""),
        ("Why it needs a tank", """<p>Every body that enters the pool raises the level, and the extra water spills into the gutter. The balance tank holds it until it returns. We size it from the water surface and how many people will swim at once. A float valve tops up the water when evaporation lowers the level.</p>"""),
        ("Which liner gives the mirror", """<p>The darker the liner, the stronger the reflection. Charcoal, dark grey or black make the surface look like glass. Light colours give bright, tropical water with less mirror. See {{k:colours|water colour}}.</p>{{ph:pisina-yperxeilisis-thea-lofoi}}"""),
        ("Where it pays off most", """<ul class="ticks"><li>Plots with a view of the sea, a village or the mountains.</li><li>Villas and rentals, where photos bring bookings: see {{k:villa|pool for villas}}.</li><li>Modern houses with floors at the same level as the water.</li></ul>
<p>On very windy plots or under lots of trees, a {{k:skimmer|skimmer pool}} is often more practical.</p>"""),
    ],
    faq=[("Does it lose more water?", "The movement at the edge slightly increases evaporation. The water that spills over isn't lost: it returns from the tank."),
         ("Can you hear the water?", "A low trickle in the gutter, which most people like. With the right level in the tank it doesn't gulp air or make noise."),
         ("Can an existing pool be converted?", "Only by rebuilding, because the whole edge and plant room change. In a new pool we design it from the start.")],
    gal=["kanali-yperxeilisis-schara-konta", "pisina-yperxeilisis-thea-lofoi", "pisina-prokat-thea-thalassa"],
    rel=["villa", "colours", "equipment", "skimmer"])

PAGES["courtyard"] = S(
    slug="pisina-gia-avli", short="Courtyard pool", kicker="Small spaces",
    title="Small courtyard pool: a prefab pool in a few m²",
    desc="Small prefab pool for courtyards and small plots: sizes that work, steps that double as seating, a hidden plant room, heating. Free quote.",
    h1="Courtyard pool: a cool dip where you didn't expect one",
    lead="A courtyard of 15 or 20 square metres is enough for a real pool. Designed well, a small pool becomes the most used room of the house from May to October.",
    ticks=["From about 3 × 2 m of water", "Full-width steps that become a seat", "Less water, faster warming, lower bills"],
    hero="mikri-pisina-avli-kataskevi",
    answer="In a courtyard every centimetre counts: the pool is designed together with the seating, the steps and the plant room. For 2 to 4 people, a pool of about 4 × 2.5 m is enough.",
    secs=[
        ("How much space you need", """<p>Besides the water, allow a walkway around it, even 60 centimetres on one or two sides. In very narrow yards the pool can sit against a wall, as long as the pipes stay accessible for repairs.</p>
<table><tr><th>Water</th><th>For whom</th></tr><tr><td>3 × 2 m</td><td>Cooling off for 2 adults, play for children</td></tr><tr><td>4 × 2.5 m</td><td>Family of four, seating on the steps</td></tr><tr><td>5 × 2.5 m</td><td>A few strokes, room for friends</td></tr></table>"""),
        ("Steps that are also a sofa", """<p>In a small pool, steps shouldn't eat water for no reason. We make them wide, across the full width or in a corner, so you can sit with the water at your waist. The liner covers them like the rest of the pool. More on {{k:steps|steps and benches}}.</p>{{ph:skalia-se-olo-to-platos-pisinas}}"""),
        ("A plant room you don't see", """<p>A small pump, a filter and the control panel fit in a pit under the deck or a cabinet against a wall. We put it as close to the pool as possible, with sound insulation when it is next to a bedroom. See {{k:equipment|plant room}}.</p>"""),
        ("Small pool, longer season", """<p>Less water warms up faster. With a cover that keeps the heat in at night and a small heat pump, you swim from April to late October. See {{k:heat|warm water}}.</p>"""),
    ],
    faq=[("Does a small pool need a permit?", "For up to 50 m² of water surface a small-scale works approval is usually enough. We explain the process on the permit page."),
         ("Can it have hydromassage?", "Yes. With massage jets and a separate pump, a small pool becomes a spa. See the hydromassage pool."),
         ("Will a digger fit in my yard?", "Usually yes, as there are very small machines. If not, we dig by hand or build a raised pool.")],
    gal=["pisina-ydromasaz-limnos-pergola", "skalia-pisinas-leuko-liner", "yperypsomeni-pisina-me-kanape"],
    rel=["raised", "spa", "steps", "permit"])

PAGES["raised"] = S(
    slug="yperypsomenes-pisines", short="Raised pool", kicker="Without deep digging",
    title="Raised prefab pool with cladding and a built-in bench",
    desc="Raised or semi-sunken prefab pool: the answer to rock, slopes and tight access. Clad in timber, stone or render, with a bench to sit on.",
    h1="Raised pool: when the pool becomes garden furniture",
    lead="The same steel frame can stand partly or fully above the ground. Clad on the outside, it becomes a wall to lean on, a bench to sit on, a planter for greenery.",
    ticks=["Less digging and less spoil", "The answer to rock, slopes and tight access", "Edge at seating height"],
    hero="yperypsomeni-pisina-me-kanape",
    answer="A raised pool has its walls fully or partly above ground, clad on the outside. A popular option is semi-sunken: for example 70 cm in the ground and 50 cm above.",
    secs=[
        ("When it is the best answer", """<ul class="ticks"><li>When there is rock just under the topsoil.</li><li>On a sloping plot, where one side needs digging and the other doesn't.</li><li>When a digger can't get in.</li><li>When you want the pool at the height of a terrace or deck.</li></ul>{{ph:skeletos-yperypsomenis-pisinas}}"""),
        ("What it wears", """<p>The panels are sealed from inside by the liner. Outside they need cladding, which also sets the style:</p>
<ul><li><b>Timber or composite decking</b> in horizontal boards, warm and modern.</li><li><b>White render</b> on cement board, for an island look.</li><li><b>Stone or tile</b>, for houses with stone walls.</li></ul>
<p>A wide coping on top makes a comfortable seat.</p>"""),
        ("Seating, plants, light", """<p>A raised pool asks you to sit beside it. We build in a bench along the wall, planters at the corners and a hidden strip light under the coping that makes the pool seem to float at night. See {{k:lights|LED lighting}}.</p>{{ph:yperypsomeni-pisina-fotismeni}}"""),
        ("Safety", """<p>A 60 or 80 centimetre wall makes an accidental fall by a small child harder, but it doesn't replace supervision, a fence or a {{k:cover|cover}}.</p>"""),
    ],
    faq=[("Is it cheaper than an in-ground pool?", "You save on digging and removing soil, but you add the cladding. If you ask, we price both options for the same space."),
         ("Does it hold up without soil around it?", "Yes, the frame is braced and based for the water pressure without support from the soil.")],
    rel=["courtyard", "coping", "lights", "spa"])

PAGES["spa"] = S(
    slug="pisina-ydromasaz-spa", short="Hydromassage spa pool", kicker="A spa in the garden",
    title="Prefab spa pool with hydromassage for homes and rentals",
    desc="Small spa pool with hydromassage jets, heating and seating, on a steel frame with liner. Like our project on Limnos. Ask for a quote.",
    h1="Hydromassage spa pool: warm water and massage in a few m²",
    lead="A small pool with massage jets, warm water and seats in the water. It fits on a terrace, under a pergola or next to a larger pool.",
    ticks=["Massage jets with their own pump", "Heating for use beyond summer", "Seating on steps and benches"],
    hero="pisina-ydromasaz-limnos-pergola",
    answer="It is a small prefab pool, shallower, with benches in the water and jets that push out water mixed with air. It works like a hot tub, but it is a permanent build with a liner, like our pools.",
    secs=[
        ("The Limnos project", """<p>For a guesthouse on Limnos we built a hydromassage pool under a reed pergola, next to the garden table. Guests sit in the water looking at the landscape, and at night the lights change the whole yard. "We have the best pool and jacuzzis in Limnos," the owner wrote in a Google review.</p>{{ph:pisina-limnos-fota-vrady}}"""),
        ("How the hydromassage works", """<p>Apart from the filter circulation, a spa pool has a second pump just for the jets. The jets mix water with air and we place them at back height when you are seated. The pump starts with a button next to the pool and switches off on a timer.</p>"""),
        ("Warm water", """<p>A spa is worth more when the water is warm. Because the volume is small, a heat pump warms it fast and keeps it there at low cost, especially with a cover when not in use. See {{k:heat|warm water}}.</p>"""),
        ("Spa next to a big pool", """<p>If you are building a full pool too, the spa can sit beside it, a little higher, so it spills into it. They share the plant room and water chemistry, but the spa has its own heating and massage pump.</p>"""),
    ],
    faq=[("How is it different from a ready-made hot tub?", "A ready-made tub is a plastic shell in a fixed shape. A spa pool is designed to your space, sunk or clad as you like, and has a pool liner and pool equipment."),
         ("How many people does it seat?", "As many as we design for. 4 to 6 seats on benches around the sides are common."),
         ("Does it need different care?", "The same as a pool, with slightly more frequent chemistry checks when the water is warm and many people use it.")],
    gal=["pisina-ydromasaz-limnos-pergola", "pisina-petrino-spiti-limnos", "pisina-limnos-fota-vrady"],
    rel=["courtyard", "heat", "villa", "raised"])

PAGES["lap"] = S(
    slug="pisina-kolymvisis-makria", short="Lap pool", kicker="For people who swim",
    title="Lap pool at home: a long, narrow prefab pool",
    desc="A long, narrow pool for swimming at home: the length you need, depth, steps that stay out of the way, counter-current swimming. Free quote.",
    h1="Lap pool: length for strokes, not just for dips",
    lead="If you want to swim every morning, the pool is designed differently: long and narrow, with an even depth and steps that don't cut across your lane.",
    ticks=["10–15 m long, 2.5–3.5 m wide", "Even depth for worry-free turns", "Fits along the plot or the boundary wall"],
    hero="anthraki-liner-pisina-skalia",
    answer="For real swimming you need at least 10 m of length. The width can be small, 2.5 to 3.5 m, so a lap pool often fits along the side of a plot.",
    secs=[
        ("Length, width, depth", """<p>Under 8 m you feel you are always turning. At 10 m you swim comfortably; at 12 or 15 m the pool feels like a lane in a public pool. We keep the depth even, around 1.30 to 1.40 m, so you can stand along the whole length and turn safely.</p>{{ph:skouro-liner-pisina-deck}}"""),
        ("Steps in the right place", """<p>Steps in the middle of the lane get in the way. We put them at one end, across the full width, or replace them with a {{k:steps|stainless steel ladder}} on the side so the water stays clear.</p>"""),
        ("Counter-current swimming", """<p>Shorter pools can have a counter-current unit: a jet that pushes a strong current and holds you in place while you swim. It needs its own pump and power, and we plan it before the panels go up.</p>"""),
        ("How a long pool looks", """<p>A long pool with a dark liner and decking along its length looks like a water channel in the garden. With an LED line on one wall, it becomes a strip of light at night. See {{k:colours|water colour}} and {{k:lights|lighting}}.</p>"""),
    ],
    faq=[("Does a 12 m pool need a permit?", "What counts is water surface, not length. A 12 × 3 m pool has 36 m², so a small-scale works approval is usually enough."),
         ("Does a narrow pool warm up?", "As much as any pool of the same volume. A cover keeps the heat better at night.")],
    gal=["anthraki-liner-pisina-skalia", "pisina-psifida-deck-vradini", "skouro-liner-pisina-deck"],
    rel=["family", "steps", "permit", "heat"])

PAGES["family"] = S(
    slug="oikogeniaki-pisina", short="Family pool", kicker="For children and parents",
    title="Family pool with a shallow area for children",
    desc="Family prefab pool: shallow area for children, wide steps, non-slip liner, safety cover and easy care. Ask for a quote.",
    h1="Family pool: shallow for the little ones, deep for the big ones",
    lead="A pool that grows with your children: a shallow area for first swims, wide steps where parents can sit, enough depth for teenagers.",
    ticks=["Shallow area for play and first swims", "Non-slip liner on the steps", "Salt chlorination, gentle on the eyes"],
    hero="pisina-me-xaplostres-kai-deck",
    answer="A family pool usually has two depth zones, full-width steps and provision for a cover or fence. Depth runs from about 0.90 m in the shallow end to 1.50 m in the deep end.",
    secs=[
        ("Two depths, a gentle change", """<p>The floor slopes gently from shallow to deep, not with a sudden step. Children know how far they can go and adults have room to swim. A darker band in the liner or a row of lights can mark where the depth changes.</p>{{ph:skalia-pisinas-leuko-liner}}"""),
        ("Steps for everyone", """<p>Wide steps across the full width are the favourite spot in a family pool: little ones play, parents sit waist-deep. For steps we order a liner with a non-slip texture. See {{k:steps|steps and benches}}.</p>"""),
        ("Water that doesn't sting", """<p>With {{k:salt|salt chlorination}} the chlorine is made slowly from the water itself, in a steady amount. Eyes sting less, skin dries out less, and you don't store chemicals in a house with children.</p>"""),
        ("Safety that doesn't spoil the garden", """<p>A low glass fence with a self-closing gate, a cover that takes weight, or both. We design it with the pool so it doesn't look like a last-minute add-on. See {{k:cover|cover and safety}}.</p>"""),
    ],
    faq=[("What size for a family of four?", "From 7 × 3.5 m upwards gives room for play and a little swimming. If your yard is smaller, see the courtyard pool."),
         ("At what age can a child swim without armbands?", "That is for parents to judge. A pool must always be supervised by an adult, however shallow it is.")],
    gal=["pisina-gazon-xylini-stefani", "skalia-se-olo-to-platos-pisinas", "tirkouaz-nero-pisinas-leuko-liner"],
    rel=["cover", "salt", "steps", "lap"])

PAGES["villa"] = S(
    slug="pisina-gia-vila-kai-katalyma", short="Pool for villas", kicker="For hospitality businesses",
    title="Pool for villas, Airbnb and rentals: ready for the season",
    desc="Prefab pool for villas, Airbnb and holiday rentals: built in winter, equipment for many swimmers, a look that wins bookings. Free quote.",
    h1="Pool for villas and rentals: built in winter, booked in summer",
    lead="On booking platforms, villas with a pool stand out from the first photo. A prefab pool is built off-season, without months of building site, and is ready when the first guests arrive.",
    ticks=["A schedule that fits your booking calendar", "Equipment for many swimmers every day", "Overflow, dark liner and lighting for photos"],
    hero="pisina-psifida-deck-vradini",
    answer="For a rental three things matter: the pool must be ready before the season, it must handle heavy use without trouble, and it must look great in photos. We plan all three from the start.",
    secs=[
        ("Count back from the first booking", """<p>The order is: site visit, quote, {{k:permit|approval}}, construction, filling, water balancing. If you ask for a quote in autumn, the pool is comfortably ready before Easter. On islands we also plan around ferry schedules and local crews. See {{k:timeline|timeline}}.</p>"""),
        ("Equipment for hard work", """<ul class="ticks"><li>Filter and pump with headroom, so the water is filtered many times a day.</li><li>{{k:salt|Salt chlorination}} with automatic pH control: steady disinfection without daily chlorine by hand.</li><li>Variable-speed pump for lower power bills all season.</li><li>A cleaning robot, so the pool doesn't depend on when the service crew comes.</li></ul>"""),
        ("The photo that brings bookings", """<p>An {{k:overflow|overflow}} turns the surface into a mirror. A dark or mosaic liner gives depth to the colour. LED lights give you a second photo of the same pool, the evening one. And a {{k:spa|hydromassage spa}} beside it becomes a reason to stay longer.</p>{{ph:pisina-limnos-fota-vrady}}"""),
        ("Obligations and safety", """<p>Pools at rental properties may have extra requirements depending on the type of operating licence. What applies to you is for your engineer to define. We take care of the technical side: depth markings, suction covers, non-slip steps.</p>"""),
    ],
    faq=[("Do you offer maintenance during the season?", "In Attica we can discuss it. On islands we train the person in charge at handover and stay available by phone and WhatsApp."),
         ("How early should I start?", "The earlier the better. A request in October or November leaves plenty of time for paperwork and construction before spring.")],
    gal=["pisina-prokat-thea-thalassa", "pisina-yperxeilisis-thea-lofoi", "pisina-ydromasaz-limnos-pergola"],
    rel=["overflow", "spa", "island", "timeline"])

PAGES["island"] = S(
    slug="pisina-se-nisi", short="Pool on an island", kicker="Cyclades, Dodecanese, Ionian, Aegean",
    title="Pool on a Greek island: prefab pool, shipped and built",
    desc="Prefab pool on a Greek island: panels and liner shipped by ferry, digging in rock, water by truck, a crew that stays to the end. Limnos, Mykonos, Rhodes, Corfu.",
    h1="Pool on an island: the materials travel, the crew stays to the end",
    lead="On the islands the hard part isn't the pool, it is the logistics: ferries, machines, water, crews. That is why a prefab pool suits them so well: everything fits on one truck.",
    ticks=["Projects on Limnos, Mykonos, Rhodes, Corfu, Salamina", "Frame and liner fit in one load", "The crew stays on the island until the water is in"],
    hero="pisina-petrino-spiti-limnos",
    answer="On an island, a prefab pool saves shipping rebar, formwork and concrete. Panels, pipes, liner and equipment are loaded together and arrive in one trip.",
    secs=[
        ("What travels and how", """<p>Galvanised panels stack like books, the liner comes folded to the pool's dimensions and the equipment in boxes. Everything is loaded on a truck in Attica and goes on the ferry, so the project doesn't wait for island suppliers.</p>{{ph:skeletos-pisinas-prokat-panels}}"""),
        ("Digging in rock and on slopes", """<p>In the Cyclades and the Dodecanese we often find rock just below the surface, or plots sloping towards the sea. Then the pool goes half in, half out, with cladding on the low side. See {{k:raised|raised pool}}. We arrange the digger with a local partner once we have seen the ground.</p>"""),
        ("Water for the first fill", """<p>On many islands mains water isn't enough to fill a pool. The first fill comes by water truck, booked in advance to arrive the day the liner is ready. After that, the pool only needs topping up for evaporation.</p>"""),
        ("Where we have worked", """<p>Limnos, Mykonos, Rhodes, Corfu, Salamina, and on the mainland, for example in Trikala and Oropos. On Limnos we built a pool and a hydromassage spa for a guesthouse, which you can see in our {{k:projects|projects}}.</p>{{ph:pisina-ydromasaz-limnos-pergola}}"""),
    ],
    faq=[("Do you charge extra for an island?", "Transport and the crew's accommodation are included in the quote as separate lines, so you know what you pay for."),
         ("What is the best season?", "Autumn and winter: ferries have space, crews are available and the pool is ready for the season.")],
    gal=["pisina-petrino-spiti-limnos", "pisina-limnos-fota-vrady", "mikri-pisina-avli-kataskevi"],
    rel=["villa", "raised", "overflow", "timeline"])

PAGES["reline"] = S(
    slug="antikatastasi-liner-pisinas", short="Liner replacement", kicker="Pool renovation",
    title="Pool liner replacement: a new look without demolition",
    desc="Replacing the liner in an existing pool: when it is needed, how it is done, new Haogenplast colours, checking walls and pipes. Ask for a quote.",
    h1="Liner replacement: your pool, new again",
    lead="Faded colour, wrinkles, a leak nobody can find? Usually the pool isn't the problem, the membrane is. A new liner gives the same pool a new look, new watertightness and a new warranty.",
    ticks=["No demolition, no rubble", "New colour or pattern from the Haogenplast range", "New liner with a 10-year written warranty"],
    hero="gkri-liner-pisinas-topothetisi",
    answer="A liner replacement means draining, removing the old membrane, checking and repairing walls and floor, measuring, fitting the new liner and refilling. We also do it in pools we didn't build.",
    secs=[
        ("When it is time for a new liner", """<ul class="ticks"><li>The colour has faded badly at the waterline.</li><li>The membrane has gone stiff or cracked at corners and steps.</li><li>The level drops faster than evaporation. See {{k:cloudy|water problems}}.</li><li>You simply want a different colour or pattern.</li></ul>"""),
        ("How the replacement is done", """<p>We drain the pool, handling the water properly, remove the old liner and check walls, corners and floor. Anything not smooth is fixed, because a new liner shows every bump. We measure precisely, the liner is cut and welded to the pool's dimensions and fitted with a vacuum so it sits without wrinkles. As it fills, flanges and fittings go back on.</p>{{ph:dapedo-pisinas-prokat-prin-liner}}"""),
        ("A chance to upgrade", """<p>With the pool empty, it is the best moment for anything else you wanted: LED lighting instead of old lamps, new inlets, salt chlorination, a ladder or steps. See {{k:lights|LED lighting}} and {{k:salt|salt water pool}}.</p>"""),
        ("Which colour now", """<p>If the old one was classic blue, many people move to white for turquoise water or to charcoal for deep blue. We bring samples and you see them inside your own pool. See {{k:colours|water colour}}.</p>{{ph:liner-haogenplast-stonetile-sapphire-pisina}}"""),
    ],
    faq=[("Do you put liners in concrete pools?", "Yes, if the surface is in good condition or can be repaired. Many old tiled pools are renovated this way."),
         ("How long is the pool out of use?", "A few days of work plus filling. The exact schedule depends on wall repairs and is written in the quote.")],
    gal=["gkri-liner-pisinas-topothetisi", "liner-psifida-gemisma-pisinas", "pisina-prokat-gemisma-liner-ammou"],
    rel=["liner", "colours", "warranty", "lights"])
