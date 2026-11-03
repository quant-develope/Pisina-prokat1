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
    rel=["overflow", "coping", "equipment", "family"])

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
    rel=["family", "coping", "lights", "hotel"])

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
        ("The photo that brings bookings", """<p>An {{k:overflow|overflow}} turns the surface into a mirror. A dark or mosaic liner gives depth to the colour. LED lights give you a second photo of the same pool, the evening one. And a hydromassage spa beside it becomes a reason to stay longer.</p>{{ph:pisina-limnos-fota-vrady}}"""),
        ("Obligations and safety", """<p>Pools at rental properties may have extra requirements depending on the type of operating licence. What applies to you is for your engineer to define. We take care of the technical side: depth markings, suction covers, non-slip steps.</p>"""),
    ],
    faq=[("Do you offer maintenance during the season?", "In Attica we can discuss it. On islands we train the person in charge at handover and stay available by phone and WhatsApp."),
         ("How early should I start?", "The earlier the better. A request in October or November leaves plenty of time for paperwork and construction before spring.")],
    gal=["pisina-prokat-thea-thalassa", "pisina-yperxeilisis-thea-lofoi", "pisina-ydromasaz-limnos-pergola"],
    rel=["hotel", "rentready", "rentcare", "overflow"])

PAGES["hotel"] = S(
    slug="pisina-xenodocheiou", short="Hotel pool", kicker="For hotels and apartment complexes",
    title="Pool for a small hotel or apartment complex in Greece",
    desc="Prefab pool for a small hotel, studios or apartment complex: large surface, shallow zone, filtration for many bathers, built out of season.",
    h1="Pool for a hotel: heavy use, short works",
    lead="In a small hotel or a complex of studios the pool works from morning to night with dozens of bathers. We design it for that, and build it while the property is closed.",
    ticks=["Works only out of season", "Filtration and disinfection for many bathers", "Shallow zone, benches and lighting for a shared space"],
    hero="pisina-me-xaplostres-kai-deck",
    answer="A hotel pool differs from a private one in three ways: bather load, safety in a shared space and a build that does not touch the season. A prefab frame helps with all three.",
    secs=[
        ("Size and shape for shared use", """<p>In a complex with many rooms, water surface matters more than depth. A long pool with a shallow zone for children and a bench along one wall takes more people without feeling crowded. See {{k:steps|steps and benches}} and the {{k:family|family pool}} with a shallow end.</p>"""),
        ("Water that copes with many bathers", """<ul class="ticks"><li>Filter and pump sized for frequent turnover, with headroom for the busy days of August.</li><li>{{k:salt|Salt chlorination}} with automatic pH, so disinfection does not depend on staff hours.</li><li>More return inlets for even circulation across a large surface.</li><li>A {{k:equipment|plant room}} the technician can reach without crossing the guest area.</li></ul>"""),
        ("Safety and regulations", """<p>Pools at tourist accommodation may have extra obligations, depending on the type of property and its operating licence. Your engineer and the relevant authorities set what applies to yours. We handle the technical side: anti-slip liner on the steps, depth marking on the coping, {{k:lights|lighting}} for the evening and a {{k:cover|cover}} for winter.</p>"""),
        ("A schedule that respects bookings", """<p>We start in winter, when the property is closed. Crews work in a defined area and {{k:timeline|construction}} ends before the first booking. See also <a href="/en/pisina-etoimi-prin-ti-sezon/">when to start</a>.</p>"""),
    ],
    faq=[("Does a hotel pool need a different permit?", "That depends on the property and its licence. Your engineer checks it from the start, and we adapt the technical details to the requirements."),
         ("Can it be larger than 50 m²?", "Yes. Above 50 m² of water surface a building permit is usually needed instead of a small-scale works approval. We discuss it at the site visit.")],
    gal=["pisina-me-xaplostres-kai-deck", "pisina-yperxeilisis-thea-lofoi", "fotismos-pisinas-led-vrady"],
    rel=["villa", "rentcare", "rentready", "overflow"])

PAGES["rentcare"] = S(
    slug="syntirisi-pisinas-katalymatos", short="Holiday-let pool care", kicker="For holiday-let owners",
    title="Pool care for a holiday let or Airbnb during the season",
    desc="How to keep the water crystal clear in a villa or Airbnb pool with guests changing every few days: automation, checks between bookings, rules for guests.",
    h1="Holiday-let pool care: water ready for every arrival",
    lead="In a rented villa, guests see the pool before they see the living room. If the water is cloudy, the review is written that same day. The answer is a little automation and a steady routine between bookings.",
    ticks=["Automatic disinfection and pH", "A 20-minute routine at every changeover", "Training for the person in charge at handover"],
    hero="tirkouaz-nero-pisinas-leuko-liner",
    answer="The water in a holiday-let pool stays stable when disinfection runs automatically and someone checks three things at every changeover: level, cleanliness and readings.",
    secs=[
        ("Equipment that does the work", """<ul class="ticks"><li>{{k:salt|Salt chlorination}} with automatic pH dosing: disinfection carries on when nobody is there.</li><li>A filter timer set for the hours with the most bathers.</li><li>A robot cleaner for the floor, so nobody has to vacuum every day.</li><li>A {{k:cover|cover}} for days without a booking.</li></ul>"""),
        ("The routine at every changeover", """<ol class="tl"><li>Test pH and chlorine, note them in a simple log.</li><li>Empty the skimmer baskets and pump strainer.</li><li>Brush the waterline, where sunscreen collects.</li><li>Check and top up the level.</li><li>Look at the filter gauge and backwash if it has risen.</li></ol><p>The full weekly routine is on the {{k:weekly|weekly care}} page.</p>"""),
        ("When the water clouds mid-season", """<p>A busy weekend with many children can cloud the water. A shock dose in the evening, the filter running overnight and a backwash in the morning usually do it. See what to do about {{k:cloudy|cloudy or green water}}.</p>"""),
        ("Rules for guests", """<p>A small card by the pool with three rules, shower before swimming, no glass, cover handled only by staff, prevents most problems. We write it with you at handover, in Greek and English.</p>"""),
    ],
    faq=[("Do you take on the maintenance?", "In Attica we can discuss it. Elsewhere we train the person in charge or your local partner and stay available by phone."),
         ("Should the pool be drained at the end of the season?", "No. A liner pool stays full over winter. See winter closing.")],
    gal=["tirkouaz-nero-pisinas-leuko-liner", "pisina-skimmer-mple-liner", "pisina-limnos-fota-vrady"],
    rel=["villa", "hotel", "weekly", "cloudy"])

PAGES["rentready"] = S(
    slug="pisina-etoimi-prin-ti-sezon", short="Ready before the season", kicker="For villas and holiday lets",
    title="A pool ready before the season: when a villa should start",
    desc="When the pool of a villa or holiday let should start so it is ready before the first booking: site visit, approval, construction, filling, photos.",
    h1="A pool ready before the first booking: the calendar backwards",
    lead="For a holiday-let owner the pool has one date that does not move: the first booking. We count backwards from there, and every step has its place.",
    ticks=["Start in autumn", "Approval and build in winter", "Photos for the platforms in spring"],
    hero="pisina-prokat-thea-thalassa",
    answer="If you ask for a quote in autumn, there is plenty of time for approval, construction and filling, so the pool can be photographed before spring bookings open.",
    secs=[
        ("The calendar", """<ol class="tl"><li><b>September–October:</b> photos on WhatsApp, {{k:visit|site visit}}, written {{k:offer|quote}}.</li><li><b>October–December:</b> the engineer prepares the {{k:permit|approval}}, we order liner and equipment.</li><li><b>Winter:</b> digging, frame, pipes, liner, whenever the weather allows.</li><li><b>Before Easter:</b> filling, water balancing, {{k:lights|lighting}}, deck.</li><li><b>Spring:</b> photos for the booking platforms, by day and by night.</li></ol>"""),
        ("What delays a project", """<ul class="ticks"><li>A request that arrives in March: the time for paperwork and building gets tight.</li><li>Design changes after the liner is ordered.</li><li>Water for the first fill not booked in time, especially on islands.</li><li>Power for the plant room not planned.</li></ul>"""),
        ("Photos that bring bookings", """<p>The first photos go up on the platforms before the first guest arrives. An {{k:overflow|overflow pool}} with clear, still water, shot in the morning and again at dusk with the lights on, gives two different pictures from the same spot.</p>"""),
    ],
    faq=[("Can you build during the season?", "We can, but at a working property we do not recommend it: noise and crews do not go with guests. Winter is the right time."),
         ("What if it rains a lot in winter?", "The schedule has room for weather. A prefab frame does not wait for anything to cure, so lost days are made up quickly.")],
    gal=["pisina-prokat-thea-thalassa", "pisina-psifida-deck-vradini", "pisina-prokat-etoimi-gia-nero"],
    rel=["villa", "hotel", "timeline", "permit"])
