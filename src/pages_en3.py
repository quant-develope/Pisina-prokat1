"""English pages, part 3: materials & equipment, planning, care."""


def G(**kw):
    kw.setdefault("article", True)
    return kw


PAGES = {}

# ---------------- materials & equipment ----------------
PAGES["frame"] = G(
    slug="skeletos-pisinas-prokat", short="Steel frame", kicker="Materials",
    title="Prefab pool frame: galvanised steel wall panels",
    desc="What a prefab pool frame is made of: galvanised steel panels, braces, a concrete footing. Why it lasts for decades.",
    h1="The frame: steel you don't see, holding the whole pool",
    lead="Under the liner and behind the coping there is a wall of galvanised steel panels. It is why a prefab pool goes up quickly and stays straight for decades.",
    ticks=["Panels made to factory precision", "Galvanising that protects against ground moisture", "A brace at every joint"],
    hero="skeletos-pisinas-prokat-panels",
    answer="The frame is made of galvanised steel panels bolted together on a concrete footing and braced from outside with triangular supports. The water never touches it, because the liner seals the pool from inside.",
    secs=[
        ("Panels, bolts, braces", """<p>Each panel is a steel sheet with ribs that make it rigid. The panels are bolted together along their full height to form the walls. Behind each joint goes a triangular brace, standing on the footing, that keeps the wall vertical when the pool fills.</p>{{ph:antiridies-panels-pisinas-prokat}}"""),
        ("Footing and backfill", """<p>The panels stand on a perimeter concrete footing, carefully levelled. Once the pipes are in, the space behind the walls is filled with lean concrete or suitable material so the frame locks into the ground. The pool floor is finished smooth for the liner to sit right.</p>{{ph:ekskafi-pisinas-panels-solines}}"""),
        ("Why it lasts", """<p>Galvanising protects the steel from rust in damp ground. The pool water never touches it, and the panels don't crack with heat and cold the way rigid concrete can. When, after many years, the pool needs refreshing, the {{k:reline|liner}} changes, not the wall.</p>"""),
        ("Shapes it gives", """<p>Straight lines: rectangle, L-shape, recesses for steps or a bench, a gutter for an {{k:overflow|overflow}}. Corners and steps are also built from steel parts before the liner.</p>{{ph:gooniaka-skalia-pisinas-prokat}}"""),
    ],
    faq=[("Does the frame rust?", "The steel is galvanised and never in contact with the pool water. In normal ground with proper drainage it stays protected for decades."),
         ("Is it earthquake-proof?", "A steel frame has some flexibility and doesn't crack like rigid concrete. Footing and backfill are designed for each plot's ground.")],
    gal=["skeletos-pisinas-prokat-panels", "kanali-yperxeilisis-skeletos", "skimmer-pisinas-prokat-panel"],
    rel=["liner", "vs", "timeline", "raised"])

PAGES["liner"] = G(
    slug="liner-haogenplast", short="Haogenplast liner", kicker="Materials",
    title="Haogenplast pool liner: waterproofing, colour, warranty",
    desc="What a pool liner is, why we choose Haogenplast, how it is cut and welded, how long it lasts and what the 10-year written warranty covers.",
    h1="Haogenplast liner: the surface you touch every day",
    lead="The liner is the membrane covering the floor, walls and steps. It does two jobs at once: it makes the pool watertight and gives it its colour.",
    ticks=["Reinforced PVC made for pools", "Dozens of colours, textures and patterns", "10-year written warranty"],
    hero="liner-psifida-gemisma-pisinas",
    answer="A liner is a PVC sheet for pools, cut and welded to each pool's dimensions. We use Haogenplast, with a 10-year written warranty. It is soft to the touch, has no grout lines like tiles and is replaced without demolition.",
    secs=[
        ("From measuring to welding", """<p>Once the frame is up and the floor finished, we measure the pool point by point. The liner is cut and heat-welded to fit like a glove. It hooks into a profile at the top of the walls and, with the air sucked out from behind, sits without wrinkles before the water goes in.</p>{{ph:gkri-liner-pisinas-topothetisi}}"""),
        ("Why Haogenplast", """<p>Haogenplast has made pool membranes for decades and has one of the richest colour ranges: plain colours, 3D textures, stone, mosaic and wood looks. The sheets are protected against UV and pool chemicals, which matters under the Greek sun.</p>{{ph:liner-haogenplast-stoneflex-pearl-pisina}}"""),
        ("How to look after it", """<ul class="ticks"><li>Correct pH and chlorine: the most important thing for keeping the colour. See {{k:weekly|weekly care}}.</li><li>Never drain the pool fully without a reason.</li><li>Brushes and robots made for liners, never metal ones.</li><li>A cover in winter, for less sun and less dirt.</li></ul>"""),
        ("When it eventually wears", """<p>After many years, the liner is replaced in a few days and the frame stays as it is. See {{k:reline|liner replacement}}.</p>"""),
    ],
    faq=[("Does it puncture easily?", "Not in normal use. A small cut from a sharp object is repaired with a special patch, even underwater."),
         ("Is it slippery?", "A liner is as smooth as a glossy tile. For steps there is a non-slip version with a textured surface.")],
    gal=["liner-haogenplast-matrix-dune-pisina", "liner-haogenplast-pacific-pisina", "liner-haogenplast-larch-nature-pisina"],
    rel=["colours", "reline", "warranty", "frame"])

PAGES["colours"] = G(
    slug="chroma-nerou-pisinas", short="Water colour", kicker="Design",
    title="What colour will the water be? Choosing a pool liner",
    desc="How liner colour changes water colour: white for turquoise, sand for sea-green, grey and charcoal for deep blue. With photos of real pools.",
    h1="Water colour: choose the feeling first, then the liner",
    lead="Water has no colour of its own. It takes the colour of the liner, the sky and the depth. So before you choose a shade, think about what you want to feel when you look at the pool.",
    ticks=["Samples in your hand, in your own garden's light", "Plain, textured, stone, mosaic, wood", "Photos of real pools"],
    hero="tirkouaz-nero-pisinas-leuko-liner",
    answer="A white liner gives light turquoise water. Sand gives blue-green, like a beach. Light grey gives a cool, clean blue. Dark grey, charcoal and black give deep blue or green and a mirror-like surface.",
    secs=[
        ("Four colour families", """<table><tr><th>Liner</th><th>Water it gives</th><th>Suits</th></tr>
<tr><td>White</td><td>Bright turquoise</td><td>Island houses, white marble</td></tr>
<tr><td>Sand</td><td>Blue-green, like a beach</td><td>Stone, timber, green gardens</td></tr>
<tr><td>Light grey</td><td>Cool, clean blue</td><td>Modern houses, concrete, grey paving</td></tr>
<tr><td>Charcoal, black</td><td>Deep blue-green, mirror</td><td>Overflow pools, views, minimalism</td></tr></table>{{ph:skouro-liner-pisina-deck}}"""),
        ("Sun and depth change everything", """<p>The same liner looks lighter at noon in July and darker on a cloudy afternoon. It is lighter in the shallows and more intense in the deep end. That is why we bring samples to the {{k:visit|site visit}}; if you can, put them in a bucket of water in the sun.</p>"""),
        ("Patterns: stone, mosaic, wood", """<p>Besides plain colours, Haogenplast makes liners that look like stone, tiles, mosaic and wood, plus 3D textures that hide dust and small marks better. A good choice when you want the pool to look more "built".</p>{{ph:liner-haogenplast-stonetile-sapphire-pisina}}"""),
        ("Practical points", """<ul class="ticks"><li>Very light liners show dust on the floor more easily. Very dark ones show scale at the waterline.</li><li>Dark liners warm the water a little faster in the sun.</li><li>In a pool with children, lighter colours help you see the floor.</li></ul>"""),
    ],
    faq=[("Which colour do most people choose?", "In recent years light grey and sand. White stays a favourite on the islands, charcoal in overflow pools."),
         ("Does the colour fade?", "With correct water chemistry, very little. Heavily chlorinated, acidic water is what bleaches a liner.")],
    gal=["liner-haogenplast-mavro-pisina", "liner-haogenplast-ammos-pisina", "liner-haogenplast-light-green-pisina",
         "liner-haogenplast-navy-blue-pisina", "liner-haogenplast-anoixto-gkri-pisina", "liner-haogenplast-3d-sky-blue-pisina"],
    rel=["liner", "overflow", "reline", "lights"])

PAGES["steps"] = G(
    slug="skalia-kai-pagkakia-pisinas", short="Steps & benches", kicker="Design",
    title="Pool steps, benches and ladders: what to choose",
    desc="Full-width steps, corner steps, an underwater bench or a stainless ladder: pros, space, safety and liner for each way into the pool.",
    h1="Steps and benches: the busiest spot in the pool",
    lead="Most people spend more time on the steps than they expect: sitting, talking, watching the children. So the way into the pool deserves design.",
    ticks=["Full-width or corner steps", "A bench in the water for relaxing", "A stainless ladder when every metre of water counts"],
    hero="skalia-se-olo-to-platos-pisinas",
    answer="Built-in steps are made from steel parts together with the frame and covered with the same liner. A stainless ladder hangs on the wall and takes no space inside the water.",
    secs=[
        ("Full-width steps", """<p>The friendliest entry: wide, shallow treads that lead gently into the water. They become a seat, a children's area and a spot for a drink in the water. They take about one to one and a half metres of the pool's length.</p>{{ph:skalia-pisinas-leuko-liner}}"""),
        ("Corner steps", """<p>A triangle or quarter-circle in a corner takes less water and leaves the rest of the length free for swimming. A good choice for medium pools. See also {{k:lap|lap pool}}.</p>{{ph:gooniaka-skalia-pisinas-prokat}}"""),
        ("A bench in the water", """<p>A step-bench along one wall, about 45 centimetres below the surface. Ideal in a {{k:spa|hydromassage spa}} and in {{k:courtyard|small pools}} where you want many people to sit.</p>"""),
        ("Stainless steel ladder", """<p>It hangs on the edge and rests on the wall. It takes no space, can be added to an existing pool and is the classic solution at the deep end. It is fixed into anchors set in the coping.</p>{{ph:anoxeidoti-skala-pisinas}}"""),
    ],
    faq=[("Are liner steps slippery?", "For steps we recommend a liner with a non-slip texture. You feel the difference underfoot straight away."),
         ("Can I have both steps and a ladder?", "Yes, and in large pools it is the best solution: steps in the shallow end, a ladder in the deep end.")],
    rel=["family", "courtyard", "lap", "liner"])

PAGES["coping"] = G(
    slug="stefani-kai-periigyros", short="Coping & surround", kicker="Design",
    title="Pool coping and surround: marble, stone, timber",
    desc="Coping and paving around the pool: marble, stone, porcelain, timber or composite decking. Heat underfoot, slip resistance, drainage falls.",
    h1="Coping and surround: the frame that makes a pool look expensive",
    lead="The coping is the first line your eye sees and the first surface your foot touches. With the paving around it, it decides whether the pool looks island-style, modern or rustic.",
    ticks=["White marble that stays cool", "Timber or composite decking for warmth", "Falls that take water away from the pool"],
    hero="stefani-pisinas-marmaro-leuko",
    answer="For coping we prefer materials that don't get too hot in the sun and aren't slippery: light marble or stone with a treated surface, special porcelain or decking. The paving around must fall away from the pool so dirt doesn't run into the water.",
    secs=[
        ("Marble and stone", """<p>Light marble with a non-slip finish is the classic Greek choice: cool underfoot, bright, timeless. Stone goes with old houses and dry-stone walls. Dark materials are better avoided on the coping, because they burn in August.</p>{{ph:stefani-pisinas-marmaro-leuko}}"""),
        ("Timber and composite decking", """<p>Decking gives a warm, natural look and feels pleasant barefoot. Composite needs less care than solid timber. Decks are built on a subframe so they breathe and dry out.</p>{{ph:xylino-deck-pisinas-kataskevi}}"""),
        ("Lawn up to the water", """<p>Natural or artificial grass up to the coping gives the most garden-like look. It needs a narrow strip of coping or deck in between, so soil and clippings don't end up in the water.</p>{{ph:pisina-gazon-xylini-stefani}}"""),
        ("Falls and drainage", """<p>The paving around the pool falls slightly outwards and, where needed, has a channel drain. That way rain and irrigation water don't wash soil and fertiliser into the pool, one of the most common causes of {{k:cloudy|green water}}.</p>"""),
    ],
    faq=[("How wide should the coping be?", "Usually 30 to 40 centimetres. On raised pools we make it wider for comfortable sitting."),
         ("Do you do it or another crew?", "We coordinate it, so that coping, water level and skimmer or gutter match to the millimetre. You choose the materials.")],
    rel=["skimmer", "raised", "lights", "cloudy"])

PAGES["equipment"] = G(
    slug="michanostasio-pisinas", short="Plant room", kicker="Equipment",
    title="Pool plant room: pump, filter, control panel",
    desc="What goes in a pool plant room: pump, sand filter, control panel, heating, salt. Where it goes, how much noise it makes, how to cut electricity use.",
    h1="Plant room: the heart that keeps the water clean",
    lead="A pool is only as clean as its plant room is well designed. Pump, filter and panel must match the water volume, the pipework and how the pool is used.",
    ticks=["Equipment sized for your pool", "Variable-speed pump for low power use", "Close to the pool, away from bedrooms"],
    hero="ekskafi-pisinas-panels-solines",
    answer="A plant room has at least a pump, a filter and an electrical panel with a timer. Often a salt chlorinator, a heat pump and, for overflow pools, the balance tank are added.",
    secs=[
        ("Pump", """<p>The pump circulates the water. We choose it so the whole pool volume passes through the filter several times a day, without oversizing. Variable-speed pumps run for many hours at low speed and use far less than old single-speed ones.</p>"""),
        ("Filter", """<p>Sand or glass media filters are the most common: simple, durable, cleaned by backwashing with a turn of a valve. Filter size follows the pump. Inlets, pipes and valves are designed together so the water isn't squeezed anywhere.</p>{{ph:stomio-epistrofis-pisinas-liner}}"""),
        ("Panel and automation", """<p>The panel has protections, a timer for the pump and switches for lights and hydromassage. With a few extra parts the pool can be run from your phone: filter schedule, lights, temperature. Useful for {{k:villa|rentals}} and holiday homes.</p>"""),
        ("Where and how", """<p>The closer to the pool, the lower the losses and the cheaper it runs. It can be a pit in the ground, a small room or a cabinet. It needs ventilation, a drain for backwash and sound insulation if it sits next to a bedroom.</p>"""),
    ],
    faq=[("How many hours does the pump run?", "Several hours a day in summer, fewer in spring and autumn. We set the exact schedule at handover."),
         ("Is it noisy?", "A modern pump at low speed is barely audible. We place the plant room so it doesn't disturb you.")],
    rel=["salt", "heat", "weekly", "skimmer"])

PAGES["salt"] = G(
    slug="pisina-me-alati", short="Salt water pool", kicker="Equipment",
    title="Salt water pool (salt chlorination): how it works",
    desc="Salt chlorination for pools: how it makes chlorine, how much salt it needs, what you gain in comfort and care, what to watch. A guide.",
    h1="Salt water pool: chlorine made from the water itself",
    lead="A salt water pool isn't the sea. The water holds very little salt, far less than seawater, and a device turns it into chlorine bit by bit, all day long.",
    ticks=["Steady disinfection without daily chlorine by hand", "Softer water for eyes and skin", "Automatic pH control as an option"],
    hero="tirkouaz-nero-pisinas-leuko-liner",
    answer="A salt chlorinator passes lightly salted water through a cell with electrodes and makes chlorine. The chlorine disinfects and turns back into salt, so the salt isn't used up; it is only topped up when water leaves the pool.",
    secs=[
        ("What you gain", """<ul class="ticks"><li>No buying or storing chlorine tablets or liquid.</li><li>Steady disinfection, without the ups and downs of chlorine doses.</li><li>Pleasanter water, eyes sting less.</li><li>Ideal for {{k:villa|rentals}} and holiday homes you are away from.</li></ul>"""),
        ("What to watch", """<p>pH tends to rise in salt pools, so it needs checking or automatic dosing. The cell is cleaned of scale once or twice a year. And metal things around the pool, such as furniture, appreciate a rinse with fresh water now and then.</p>"""),
        ("Is it fine with a liner?", """<p>Yes. Salt doesn't affect the liner, and the steady chemistry of salt chlorination helps it keep its colour. The steel panels are behind the liner and never touch the water.</p>"""),
        ("When you don't need it", """<p>In very small pools used lightly, a simple automatic chlorine feeder may be enough. We discuss it at the {{k:visit|site visit}}.</p>"""),
    ],
    faq=[("Does the water taste salty?", "Barely. Most people don't notice, because the salt level is much lower than the sea's."),
         ("Can it be added to an existing pool?", "Yes, it goes into the plant room after the filter. We often do it together with a liner replacement.")],
    rel=["equipment", "weekly", "family", "cloudy"])

PAGES["heat"] = G(
    slug="zesto-nero-pisinas", short="Warm water", kicker="Equipment",
    title="Pool heating: heat pump, solar and covers compared",
    desc="How to swim from April to October: heat pump, solar collectors, insulating cover. What suits each pool and how to keep running costs down.",
    h1="Warm water: win two extra months of swimming a year",
    lead="In Greece pool water is pleasant from mid-June to September. With a little help, the season opens in April and closes at the end of October.",
    ticks=["Heat pump with low running costs", "A cover that keeps the heat in at night", "Solar heating where there is room"],
    hero="pisina-limnos-fota-vrady",
    answer="The most common solution is a heat pump, which takes heat from the air using a little electricity. Without a cover, though, much of the heat is lost every night. Heat pump and cover always work together.",
    secs=[
        ("Heat pump", """<p>It works like an air conditioner in reverse: it pulls heat from the air and gives it to the water. It is efficient while the air is mild, which is exactly spring and autumn when you need it. We size it from the volume, the area and how early you want to open the pool.</p>"""),
        ("A cover: the cheapest heating", """<p>The biggest heat loss is evaporation from the surface at night. An insulating cover cuts it and keeps the water clean too. Without it, the heat pump works much harder. See {{k:cover|cover and safety}}.</p>"""),
        ("Solar collectors", """<p>Where there is a south-facing roof or space near the pool, special collectors warm the water for free while the sun shines. They don't help much on cloudy days, so they are often combined with a heat pump.</p>"""),
        ("Spas and small pools", """<p>In {{k:spa|hydromassage spa pools}} and {{k:courtyard|small pools}} heating is worth it more than anywhere: the volume is small, the water warms fast and the cost stays low.</p>"""),
    ],
    faq=[("What temperature is comfortable?", "Most people feel comfortable at about 27–28 °C. For a spa we go higher."),
         ("Can I swim in winter?", "Technically yes, but costs rise steeply with cold air. For winter bathing a small spa makes more sense.")],
    rel=["cover", "spa", "equipment", "winter"])

PAGES["lights"] = G(
    slug="fota-pisinas-led", short="LED lighting", kicker="Equipment",
    title="LED pool lighting: how many lights, where, which colour",
    desc="LED lights for pools: how many you need, where they go, white or RGB, garden and deck lighting. With photos of pools at night.",
    h1="LED lighting: your pool has a night life too",
    lead="Greek summers live after sunset. With the right lighting the pool becomes the glowing centre of the garden, safe for an evening swim and beautiful even when nobody is in it.",
    ticks=["Low-energy LED lights", "Warm white or colour RGB", "Control by remote or phone"],
    hero="fotismos-pisinas-led-vrady",
    answer="The lights go into the wall below the surface, usually on one side so they don't dazzle anyone looking from the house. A medium pool needs 2 to 4 LED lights.",
    secs=[
        ("How many and where", """<p>We aim the lights away from the terrace and windows, so you see glowing water, not lamps. In long pools we spread them along the length. Steps are best lit, for safety at night. The lights are fixed to the panels before the liner and sealed with flanges.</p>{{ph:pisina-psifida-deck-vradini}}"""),
        ("White or colours", """<p>Warm white gives a calm, hotel-like look and brings out the liner colour. RGB lights change colours and scenes, popular for parties and with children. Many lights today do both.</p>"""),
        ("The garden around", """<p>A pool looks better when what surrounds it is lit too: a tree from below, a planter, a hidden strip under the coping of a {{k:raised|raised pool}}. A few low lights are enough.</p>{{ph:skouro-liner-pisina-kipos-vrady}}"""),
        ("Electrical safety", """<p>Pool lights run on low voltage, with a transformer in the plant room. The whole electrical installation follows the rules for wet areas.</p>"""),
    ],
    faq=[("Can lights be added to an existing pool?", "Yes, most easily when the pool is drained for a liner replacement. There are also lamps that simply replace the bulb in old fittings."),
         ("Do they use a lot of power?", "LEDs use very little compared with old halogen lamps.")],
    gal=["pisina-limnos-fota-vrady", "yperypsomeni-pisina-fotismeni", "skouro-liner-pisina-kipos-vrady"],
    rel=["colours", "raised", "villa", "equipment"])

# ---------------- planning ----------------
PAGES["visit"] = G(
    slug="aftopsia-pisinas", short="Site visit", kicker="Before you start",
    title="Pool site visit: what we check at your property",
    desc="What happens at the site visit for a prefab pool: measurements, ground, access for machines, power, water, plant room position. What to have ready.",
    h1="Site visit: one visit that saves you surprises",
    lead="Most surprises in a pool project hide in the ground, the access and the services. At the site visit we find them before we write the quote, not after.",
    ticks=["Measurements and pool position on the plot", "Ground, slopes, rainwater", "Access for machines and the truck"],
    hero="mikri-pisina-avli-kataskevi",
    answer="At the site visit we measure the space, look at the ground and access, locate power, water and drainage, and talk about the pool you want. From this comes a written quote, item by item.",
    secs=[
        ("What we look at", """<ul class="ticks"><li><b>Position</b>: sun, wind, trees, view, distance from the house and boundaries.</li><li><b>Ground</b>: soil, rock, old fill, water that collects when it rains.</li><li><b>Access</b>: where the digger gets in, where the soil goes, where the truck stops.</li><li><b>Services</b>: electrical panel, water supply, a drain point for backwash.</li><li><b>Plant room</b>: where it goes so it is close and quiet.</li></ul>"""),
        ("What to have ready", """<p>If you have a topographic survey or house drawings, keep them handy. Think about who will use the pool and whether you want {{k:heat|warm water}}, {{k:salt|salt}}, {{k:lights|lights}}. And if you have photos you like, show us: they say more than words.</p>"""),
        ("Outside Attica", """<p>For islands and other areas we start with photos, video and dimensions on WhatsApp. That gives a first picture before we organise a visit. See {{k:island|pool on an island}}.</p>"""),
        ("After the visit", """<p>You receive a written quote with every job and material listed separately, a drawing and a timeline. See {{k:offer|what the quote includes}}.</p>"""),
    ],
    faq=[("How long does the visit take?", "Usually about an hour, depending on the plot and your questions."),
         ("Does the visit commit me?", "No. The site visit and the quote commit you to nothing.")],
    rel=["offer", "price", "permit", "timeline"])

PAGES["permit"] = G(
    slug="adeia-gia-pisina-prokat", short="Pool permit", kicker="Before you start",
    title="Pool permit in Greece: small-scale approval up to 50 m²",
    desc="Do you need a permit for a prefab pool in Greece? When a small-scale works approval is enough, what the engineer does and when a full building permit is needed.",
    h1="Pool permit: the paperwork, simply explained",
    lead="A pool is a structure and needs approval. For most private pools, though, the process is much simpler than a full building permit.",
    ticks=["Up to 50 m² of water: small-scale works approval", "An engineer handles the process", "We explain the order of things from the first meeting"],
    hero="dapedo-pisinas-prokat-prin-liner",
    answer="For a pool with up to 50 m² of water surface, a small-scale works approval (έγκριση εργασιών μικρής κλίμακας), filed online by an engineer, is usually enough. Larger pools or special cases need a building permit.",
    secs=[
        ("What counts: water surface", """<p>The 50 m² limit refers to the water surface, not the deck or surround. An 8 × 4 m pool has 32 m², a 10 × 5 m pool has 50 m². That is why many people design just under the limit.</p>"""),
        ("Who does what", """<p>The design and filing are done by an engineer, yours or one we work with. We supply the pool's technical details: dimensions, depths, frame, plant room. The engineer checks whether the plot allows it and what distances must be kept.</p>"""),
        ("When more is needed", """<ul class="ticks"><li>Water surface over 50 m².</li><li>Traditional settlements, archaeological zones or areas with special rules.</li><li>Pools at rental properties, which may have extra requirements. See {{k:villa|pool for villas}}.</li></ul>
<p>In these cases approvals take longer, and we allow for it in the {{k:timeline|timeline}}.</p>"""),
        ("What our clients say", """<p>"He explained the small-scale permit process and the order of works from the very first meeting," a client wrote about us on Google (in Greek). That is exactly what we aim for: you know from the start what comes next.</p>"""),
    ],
    faq=[("Can I start before the approval is issued?", "No. Construction starts once the approval is issued. Meanwhile we prepare materials and the schedule."),
         ("Does a raised pool need approval?", "Yes, just like an in-ground one. A permanent pool is a permanent structure.")],
    rel=["timeline", "visit", "courtyard", "price"])

PAGES["timeline"] = G(
    slug="chronodiagramma-kataskevis", short="Timeline", kicker="How we work",
    title="Prefab pool build timeline, step by step",
    desc="The stages of a prefab pool from the first call to the first swim: site visit, approval, digging, frame, pipework, liner, filling, handover.",
    h1="From the first call to the first swim",
    lead="A prefab pool doesn't wait for concrete to dry, so building on site takes weeks. Here is the order, so you know what happens each day.",
    ticks=["One person in charge of every stage", "An exact schedule written in the quote", "A tidy site, no formwork or rebar"],
    hero="ekskafi-pisinas-panels-solines",
    answer="The steps are: site visit and quote, approval, digging, footing and frame, pipework and backfill, floor and liner, filling, equipment set-up and handover. Building on site is measured in weeks.",
    secs=[
        ("1. Site visit and quote", """<p>We see the space and give you a written, itemised quote with a drawing. See {{k:visit|site visit}} and {{k:offer|what the quote includes}}.</p>"""),
        ("2. Approval", """<p>The engineer prepares and files the {{k:permit|approval}}. Meanwhile panels, liner and equipment are ordered so everything is ready when we start.</p>"""),
        ("3. Digging and frame", """<p>We dig, pour the perimeter footing, set up panels and braces, and level them. Skimmers, inlets, lights and steps go in at this stage. See {{k:frame|frame}}.</p>{{ph:skeletos-pisinas-prokat-panels}}"""),
        ("4. Pipework and backfill", """<p>We connect every point to the plant room, pressure-test, and backfill behind the walls. Then the smooth floor is finished.</p>"""),
        ("5. Liner and filling", """<p>We measure, receive the liner made to the pool's dimensions, fit it and start filling. As the water rises, we open up flanges and fittings.</p>{{ph:pisina-prokat-gemisma-liner-ammou}}"""),
        ("6. Set-up and handover", """<p>We start the filter, salt, heating and lights. We balance the water chemistry and show you everything on site: valves, schedules, cleaning. Coping and surround are finished in parallel.</p>"""),
    ],
    faq=[("What is the best season to build?", "Autumn and winter, so the pool is ready in spring. But we build all year round, except on days of heavy rain."),
         ("Do I need to be there?", "We need access, power and water. We keep you updated with photos on WhatsApp at every stage.")],
    rel=["visit", "permit", "frame", "liner"])

PAGES["price"] = G(
    slug="timi-pisinas-prokat", short="What sets the price", kicker="Before you start",
    title="Prefab pool price: what drives it and how we quote",
    desc="What the price of a prefab pool depends on: size, system, digging, liner, equipment, access. Why we don't give 'from' prices and how you get a quote.",
    h1="How much does a prefab pool cost? What the price depends on",
    lead="Two pools of the same size can have very different prices. One goes into a flat garden with easy access, the other into rock on an island with an overflow and heating. That is why the price is worked out for each pool.",
    ticks=["Written quote item by item", "Free of charge and without commitment", "No 'from' prices that change along the way"],
    hero="pisina-gazon-xylini-stefani",
    answer="The price depends mainly on surface and depth, the system (skimmer or overflow), digging and ground, the liner, equipment (heating, salt, lights), the surround and access or transport. We give it in writing after the site visit.",
    secs=[
        ("The main factors", """<table><tr><th>Factor</th><th>Why it matters</th></tr>
<tr><td>Size and depth</td><td>More panels, a bigger liner, bigger equipment</td></tr>
<tr><td>Skimmer or overflow</td><td>Overflow needs a gutter, grating and tank</td></tr>
<tr><td>Ground</td><td>Rock and water need more work</td></tr>
<tr><td>Access</td><td>Small machines, digging by hand, removing soil</td></tr>
<tr><td>Liner</td><td>Plain, textured or patterned</td></tr>
<tr><td>Equipment</td><td>Salt, heating, lights, robot, automation</td></tr>
<tr><td>Surround</td><td>Coping, decking, paving</td></tr>
<tr><td>Location</td><td>Transport and crew accommodation on islands</td></tr></table>"""),
        ("Why we don't give 'from' prices", """<p>A "from" price usually means the simplest pool, on the easiest plot, with none of what you would actually want. Then the extras begin. We prefer to see the space and give you one price that holds, written item by item.</p>"""),
        ("How to keep costs in check", """<ul class="ticks"><li>Choose the size you will use, not the largest that fits. See {{k:courtyard|courtyard pool}}.</li><li>Skimmer instead of overflow where the view doesn't call for it.</li><li>A shallower pool: less digging, less water, less heating.</li><li>Equipment that can be added later (e.g. heating), with the connections ready now.</li></ul>"""),
        ("Running costs", """<p>Electricity for the pump, water for evaporation, a few chemicals. With a variable-speed pump, {{k:salt|salt}} and a {{k:cover|cover}} the season's costs stay reasonable. See {{k:equipment|plant room}}.</p>"""),
    ],
    faq=[("Can you give me a ballpark price on the phone?", "We don't give prices on the phone, because it would be guesswork. With photos and dimensions on WhatsApp we can discuss options before the site visit."),
         ("Are there hidden charges?", "The quote lists every job. If something changes, e.g. we hit unexpected rock, we tell you before doing it.")],
    rel=["offer", "visit", "vs", "courtyard"])

PAGES["offer"] = G(
    slug="ti-periechei-i-prosfora", short="The quote", kicker="Before you start",
    title="What our quote for a prefab pool includes",
    desc="How our pool quote is written: jobs line by line, branded materials, drawing, timeline, what is excluded, warranties. Free of charge.",
    h1="Our quote: every job on its own line",
    lead="A good pool quote isn't a number at the bottom of a page. It is a document that lets you compare, decide and know what will happen.",
    ticks=["Jobs and materials line by line", "Clear limits: what is included and what isn't", "Timeline and warranties"],
    hero="pisina-prokat-etoimi-gia-nero",
    answer="Our quote describes the pool (dimensions, depths, system), every job from digging to handover, materials and equipment with brand and model, what is not included, the timeline and the warranties.",
    secs=[
        ("What it lists", """<ul class="ticks"><li><b>Description</b>: dimensions, depths, shape, skimmer or overflow, steps.</li><li><b>Jobs</b>: digging, footing, frame, pipework, backfill, floor, liner, filling, set-up.</li><li><b>Materials and equipment</b>: Haogenplast liner with colour code, pump, filter, salt, lights.</li><li><b>Options</b>: heating, cover, robot, coping, decking, as separate lines.</li></ul>"""),
        ("What is not included", """<p>We say it explicitly: e.g. approval fees, a power supply to the plant room if there isn't one, removing rock beyond what is visible at the site visit. That way there are no misunderstandings.</p>"""),
        ("How to compare quotes", """<p>Put quotes side by side and check: same dimensions and depths? Same liner thickness and brand? Same pump and filter size? Are backfill, floor and filling included? A lower price often hides a missing line.</p>"""),
        ("After signing", """<p>We agree the schedule and staged payments and place the orders. You have one person to ask, from the start to the {{k:warranty|warranty}}.</p>"""),
    ],
    faq=[("Is there a charge for the quote?", "No. The quote is free and without commitment."),
         ("How long is it valid?", "The validity period is written on the quote, because material prices change.")],
    rel=["price", "visit", "warranty", "timeline"])

PAGES["vs"] = G(
    slug="prokat-i-beton", short="Prefab or concrete", kicker="Comparison",
    title="Prefab pool or concrete pool? An honest comparison",
    desc="Prefab pool with steel frame and liner, or reinforced concrete pool with tiles? Build time, durability, care, renovation, shapes.",
    h1="Prefab or concrete: which pool suits you",
    lead="Both are permanent pools. They differ in how they are built, how long construction takes and what happens when, one day, they need renovating.",
    ticks=["Prefab: weeks, not months", "Liner with no grout lines, replaced without demolition", "Concrete: freedom for curved shapes"],
    hero="skeletos-pisinas-prokat-panels",
    answer="A prefab pool wins on speed, predictable cost, transport to islands and easy renovation. A concrete pool wins when you want free-form, curved shapes. For most rectangular home pools, prefab is the more sensible choice.",
    secs=[
        ("Comparison table", """<table><tr><th></th><th>Prefab with liner</th><th>Concrete with tiles</th></tr>
<tr><td>Building on site</td><td>Weeks</td><td>Months, with waiting</td></tr>
<tr><td>Walls</td><td>Galvanised steel, factory precision</td><td>Reinforced concrete, formwork on site</td></tr>
<tr><td>Waterproofing</td><td>Liner, one continuous membrane</td><td>Sealants and tile joints</td></tr>
<tr><td>Shapes</td><td>Straight lines</td><td>Free-form</td></tr>
<tr><td>Renovation</td><td>New liner in a few days</td><td>Breaking out and re-tiling</td></tr>
<tr><td>Islands</td><td>Everything in one load</td><td>Rebar, concrete, local crews</td></tr></table>"""),
        ("Time", """<p>With concrete you wait for formwork, rebar, pouring and curing before waterproofing and tiling. With prefab the frame arrives ready, and once it is backfilled the liner goes in. See {{k:timeline|timeline}}.</p>"""),
        ("Durability", """<p>Steel doesn't crack like rigid concrete when the ground moves slightly. A liner has no joints where algae hide. And if, after years, it needs refreshing, that is a {{k:reline|liner replacement}}, not a jackhammer.</p>"""),
        ("When we recommend concrete", """<p>When you want a curved, free-form pool, or when the pool is part of the house's structure, for example on a roof. In those cases we tell you honestly.</p>"""),
    ],
    faq=[("Is prefab always cheaper?", "It usually costs less for the same size and, above all, is more predictable, because the uncertainties of concrete are gone. The final comparison comes from a quote for your own space."),
         ("Does a liner pool look 'cheap'?", "No. With a good coping and a modern liner, most visitors can't tell the difference. Have a look at our projects.")],
    rel=["frame", "liner", "price", "timeline"])

PAGES["warranty"] = G(
    slug="eggyisi-pisinas", short="Warranty", kicker="After handover",
    title="Prefab pool warranty: what is covered and for how long",
    desc="10-year written warranty on the Haogenplast liner, manufacturer warranty on equipment, support after handover. What is covered and what isn't.",
    h1="Warranty: your pool doesn't end on handover day",
    lead="You live with a pool for years. That is why we hand over written warranties, instructions and a phone number that answers.",
    ticks=["Haogenplast liner: 10-year written warranty", "Equipment: each manufacturer's warranty", "Phone and WhatsApp after handover"],
    hero="tirkouaz-nero-pisinas-leuko-liner",
    answer="The liner has a 10-year written warranty. Pump, filter, salt chlorinator, heating and lights are covered by each manufacturer's warranty. For our own work we are there for you with a visit or advice on the phone.",
    secs=[
        ("What the liner warranty covers", """<p>Watertightness and material durability in normal use, under Haogenplast's terms. The terms assume correct water chemistry, so we give you simple written instructions at handover. See {{k:weekly|weekly care}}.</p>"""),
        ("What it doesn't cover", """<ul class="ticks"><li>Damage from sharp objects or the wrong cleaning tools.</li><li>Fading from very high chlorine or low pH over long periods.</li><li>Draining the pool without reason or without instructions.</li></ul>"""),
        ("At handover", """<p>We show you on site: valves, schedules, backwash, measuring pH and chlorine, cleaning the skimmer. We leave written instructions and the warranty documents for every machine.</p>"""),
        ("And after", """<p>Anything that worries you, a photo on WhatsApp. Most of the time the answer is a five-minute adjustment. When it is needed, we come.</p>"""),
    ],
    faq=[("Does the warranty transfer if the house is sold?", "Each warranty's terms are set by the manufacturer. Keep the documents with the house papers.")],
    rel=["liner", "weekly", "offer", "reline"])

# ---------------- care ----------------
PAGES["weekly"] = G(
    slug="frontida-pisinas-evdomada", short="Weekly care", kicker="Care",
    title="Pool maintenance: a 20-minute weekly routine",
    desc="Simple weekly pool care: testing pH and chlorine, skimmer, robot, backwash, water level. A checklist for homes and holiday homes.",
    h1="Pool maintenance: a short routine once a week",
    lead="A well designed pool doesn't need daily work. With a few minutes a week and the equipment doing the rest, the water stays clean all season.",
    ticks=["Test pH and chlorine", "Clean the baskets and the floor", "Backwash when the pressure rises"],
    hero="xylini-stefani-pisinas-leptomereia",
    answer="Once a week: test pH and chlorine, empty the skimmer and pump baskets, brush the waterline, let the robot clean the floor and check the water level and the filter pressure gauge.",
    secs=[
        ("The checklist", """<ol><li><b>pH</b> between 7.2 and 7.6. The most important number: with the wrong pH chlorine doesn't work.</li><li><b>Chlorine</b> in the range set by the device or product maker.</li><li><b>Baskets</b> in the skimmer and pump pre-filter empty.</li><li><b>Brush</b> the waterline and corners.</li><li><b>Robot</b> or vacuum for the floor.</li><li><b>Level</b> at mid-height of the skimmer mouth.</li><li><b>Pressure gauge</b> on the filter: if it has risen noticeably, backwash.</li></ol>"""),
        ("Cleaning robot", """<p>An electric robot cleans floor and walls on its own and has its own filter. It is the biggest help in maintenance, especially for holiday homes. Make sure its brushes are suitable for liners.</p>"""),
        ("After a storm or a party", """<p>After heavy rain or lots of swimmers, test again and give the filter more running hours. If the water turns cloudy, see {{k:cloudy|cloudy or green water}}.</p>"""),
        ("Less work with the right equipment", """<p>{{k:salt|Salt chlorination}}, automatic pH control and a {{k:cover|cover}} cut the routine in half. We take it into account when we design the {{k:equipment|plant room}}.</p>"""),
    ],
    faq=[("Do I need to drain the pool every year?", "No. A liner pool isn't drained without reason. The water renews gradually through backwashing and topping up."),
         ("What do I do when I'm away for two weeks?", "With salt, a timer and a robot the pool looks after itself. Balance the chemistry before you leave and put the cover on if you have one.")],
    rel=["cloudy", "salt", "equipment", "winter"])

PAGES["cloudy"] = G(
    slug="thola-prasina-nera", short="Cloudy or green water", kicker="Care",
    title="Cloudy or green pool water: causes and how to fix it",
    desc="Why pool water turns cloudy or green and how to clear it step by step: pH, chlorine, filter, circulation, algae. And how to stop it happening again.",
    h1="Cloudy or green water: what it means and how to fix it",
    lead="Cloudy or green water is alarming, but it almost always has a simple explanation: wrong chemistry, too few filter hours or a dirty filter. The pool doesn't need draining.",
    ticks=["pH first, then chlorine", "Filter running non-stop until it clears", "Brushing to loosen algae"],
    hero="pisina-skimmer-mple-liner",
    answer="Green water means algae from too little chlorine. Cloudy water usually means high pH, lots of suspended particles or a filter that can't keep up. Correct the pH, raise chlorine temporarily, run the filter continuously and backwash.",
    secs=[
        ("Diagnosis in 2 minutes", """<table><tr><th>What you see</th><th>Likely cause</th></tr>
<tr><td>Green water, slimy walls</td><td>Algae: low chlorine, heat, rain</td></tr>
<tr><td>Milky, cloudy water</td><td>High pH, too few filter hours, dirty filter</td></tr>
<tr><td>Brown or yellowish</td><td>Metals in the water (e.g. from a borehole)</td></tr>
<tr><td>Foam</td><td>Residue from cosmetics or detergents</td></tr></table>"""),
        ("Step-by-step clean-up", """<ol><li>Empty the baskets and backwash the filter.</li><li>Bring pH to 7.2–7.4.</li><li>Raise chlorine temporarily, following the product instructions.</li><li>Brush walls, steps and floor.</li><li>Run the filter non-stop until the water clears, backwashing in between.</li><li>Vacuum whatever settles on the floor.</li></ol>
<div class="note">Don't drain the pool to "clean" it. A liner pool needs the weight of the water, and draining doesn't fix the cause.</div>"""),
        ("To stop it happening again", """<ul class="ticks"><li>More filter hours in hot weeks.</li><li>Paving that falls away from the pool, so soil doesn't wash in. See {{k:coping|surround}}.</li><li>Steady disinfection with {{k:salt|salt}} or an automatic feeder.</li><li>A {{k:cover|cover}} when the pool isn't in use.</li></ul>"""),
        ("When the level keeps dropping", """<p>In summer, evaporation can take a few centimetres a week. But if the level drops much faster, or stops dropping at a certain height, there may be a leak at a fitting or a pipe. Send us photos on WhatsApp.</p>"""),
    ],
    faq=[("Can I swim in cloudy water?", "Better not, because you can't see the floor and disinfection may be inadequate. Wait until it clears."),
         ("How long will the clean-up take?", "From a few hours for slight haze to a few days for very green water, depending on the filter.")],
    rel=["weekly", "salt", "equipment", "cover"])

PAGES["winter"] = G(
    slug="xeimerino-kleisimo-pisinas", short="Winter closing", kicker="Care",
    title="Closing a pool for winter and opening it in spring",
    desc="How to close a prefab pool for winter: water level, pipes, chemistry, cover, frost. And how to open it in spring without green water.",
    h1="Winter: the pool sleeps full of water",
    lead="A liner pool isn't drained in winter. It stays full, with clean, balanced water and a cover, so it wakes up easily in spring.",
    ticks=["Water stays in to protect the liner", "Pipes protected from frost", "A spring opening without a green surprise"],
    hero="pisina-yperxeilisis-thea-lofoi",
    answer="In November we clean the pool well, balance the chemistry, lower the level a little below skimmers and inlets where frost is a risk, protect the pipes and put on a cover. In mild climates the filter can run a few hours a day throughout winter.",
    secs=[
        ("Why we don't drain", """<p>The water holds the liner in place and protects the floor from sun and rain. An empty liner pool risks wrinkles, lifting from groundwater and fading.</p>"""),
        ("Closing steps", """<ol><li>Clean the floor, walls and filter.</li><li>Balance pH and chlorine, plus a winterising product if needed.</li><li>Where frost is possible: lower the level, drain pipes and pump, put floats in the water.</li><li>Cover, well secured.</li></ol>"""),
        ("Mild winter, half closing", """<p>On the coast and on the islands many people leave the filter running a few hours a day all winter and test the chemistry every two or three weeks. That way the pool is almost ready in April. With a {{k:heat|heat pump}} it can open even earlier.</p>"""),
        ("Opening in spring", """<p>Remove and clean the cover, top up the water, start the filter, backwash and bring pH and chlorine to the right levels. If the water is green, see {{k:cloudy|cloudy or green water}}.</p>"""),
    ],
    faq=[("Does a pool freeze in Attica?", "Rarely, and only on the surface. The bigger risk is exposed pipes and the pump, not the pool itself."),
         ("Can you close it for me?", "In Attica we can arrange it. Elsewhere we give you step-by-step instructions.")],
    rel=["cover", "weekly", "heat", "cloudy"])

PAGES["cover"] = G(
    slug="kalymma-kai-asfaleia", short="Cover & safety", kicker="Care",
    title="Pool covers and safety for children and pets",
    desc="Insulating, winter, safety or roller cover: which pool cover you need. Fences, alarms and safety rules for children and pets.",
    h1="Cover and safety: peace of mind around the water",
    lead="A good cover keeps the water warm and clean. A safety cover, a fence and a few rules keep children and animals safe.",
    ticks=["Insulating cover for heat and less evaporation", "Safety cover that takes weight", "Fence with a self-closing gate"],
    hero="pisina-gazon-xylini-stefani",
    answer="There are four main types: insulating (for heat), winter (for dirt), safety (secured, takes weight) and automatic roller. For children's safety, no cover replaces supervision and a fence.",
    secs=[
        ("Types of cover", """<table><tr><th>Cover</th><th>What it does</th></tr>
<tr><td>Insulating</td><td>Keeps heat in, reduces evaporation. Not a safety cover.</td></tr>
<tr><td>Winter</td><td>Keeps leaves and dust out in winter.</td></tr>
<tr><td>Safety</td><td>Stretched and anchored to the surround, takes weight.</td></tr>
<tr><td>Automatic roller</td><td>Opens and closes at the push of a button, ideal for daily use.</td></tr></table>"""),
        ("Safety for children", """<ul class="ticks"><li>An adult supervising whenever children are near the water.</li><li>A fence around the pool with a self-closing, self-latching gate.</li><li>A safety cover when the pool isn't in use.</li><li>Toys out of the water after swimming, so they don't tempt little ones.</li></ul>
<p>See also the {{k:family|family pool}}.</p>"""),
        ("Pets", """<p>Dogs get in easily but struggle to get out over high walls. Wide {{k:steps|steps}} or a pet ramp give them a way out. Claws rarely harm a properly fitted liner, but it helps if they have a set entry point.</p>"""),
        ("Technical safety", """<p>Covers on floor drains, low-voltage lights, depth markings and non-slip steps. We design them into every pool from the start.</p>"""),
    ],
    faq=[("Is an insulating cover safe for children?", "No. It floats on the water and doesn't take weight. For safety you need a safety cover or a fence."),
         ("Which cover do you recommend for a holiday home?", "A safety cover that also works as a winter cover: it keeps leaves and animals out while you are away.")],
    rel=["family", "heat", "winter", "steps"])
