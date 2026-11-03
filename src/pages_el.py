"""Greek pages, part 1: navigation, form, home, projects, FAQ, contact, privacy, 404.
Part 2 (pool types, sales pages) in pages_el2.py, part 3 (build, planning, care) in pages_el3.py."""

AREA = "Αττική, νησιά, όλη η Ελλάδα"

NAV = [("villa", "Βίλα & Airbnb"), ("hotel", "Ξενοδοχείο"), ("skimmer", "Πισίνες"), ("liner", "Liner"), ("projects", "Έργα"),
       ("faq", "Ερωτήσεις"), ("contact", "Επικοινωνία")]

MENU = [
    ("Για καταλύματα", [("villa", "Πισίνα για βίλα & Airbnb"), ("hotel", "Πισίνα ξενοδοχείου"),
                        ("rentready", "Έτοιμη πριν τη σεζόν"), ("rentcare", "Συντήρηση στη σεζόν")]),
    ("Πισίνες προκάτ", [("skimmer", "Πισίνα με skimmer"), ("overflow", "Πισίνα υπερχείλισης"),
                        ("raised", "Υπερυψωμένη πισίνα"), ("lap", "Μακριά πισίνα κολύμβησης"),
                        ("family", "Οικογενειακή πισίνα")]),
    ("Υλικά & εξοπλισμός", [("frame", "Χαλύβδινος σκελετός"), ("liner", "Liner Haogenplast"), ("colours", "Χρώμα νερού"),
                            ("steps", "Σκαλιά & πάγκοι"), ("coping", "Στεφάνη & περίγυρος"), ("equipment", "Μηχανοστάσιο"),
                            ("salt", "Πισίνα με αλάτι"), ("heat", "Ζεστό νερό"), ("lights", "Φωτισμός LED")]),
    ("Πριν ξεκινήσετε", [("visit", "Αυτοψία"), ("permit", "Άδεια για πισίνα"), ("timeline", "Χρονοδιάγραμμα"),
                         ("price", "Τι επηρεάζει την τιμή"), ("offer", "Τι περιέχει η προσφορά"), ("vs", "Προκάτ ή μπετόν"),
                         ("warranty", "Εγγύηση")]),
    ("Φροντίδα", [("weekly", "Φροντίδα της εβδομάδας"), ("cloudy", "Θολό ή πράσινο νερό"), ("winter", "Χειμερινό κλείσιμο"),
                  ("cover", "Κάλυμμα & ασφάλεια")]),
    ("Pisina Prokat - Spartakos", [("projects", "Έργα"), ("faq", "Συχνές ερωτήσεις"), ("contact", "Επικοινωνία")]),
]

FORM = dict(eb="Δωρεάν προσφορά", h="Πείτε μας για τον χώρο σας. Η προσφορά δεν σας δεσμεύει.",
            p="Συμπληρώστε τα βασικά. Ο τεχνικός σας καλεί, κλείνουμε αυτοψία και παίρνετε γραπτή, αναλυτική προσφορά για τη δική σας πισίνα.",
            perks=["Απάντηση συνήθως την ίδια μέρα", "Γραπτή προσφορά ανά εργασία, χωρίς ψιλά γράμματα", "Μία ομάδα από την εκσκαφή ως το πρώτο μπάνιο"],
            name="Όνομα", phone="Τηλέφωνο", area="Περιοχή ή νησί του καταλύματος", type="Τι σας ενδιαφέρει",
            opts=["Πισίνα για βίλα / Airbnb", "Πισίνα ξενοδοχείου", "Υπερχείλιση", "Πισίνα για το σπίτι μου", "Δεν ξέρω ακόμα"],
            dims="Περίπου διαστάσεις χώρου", msg="Κάτι ακόμα;", send="Θέλω προσφορά", alt="ή στείλτε τα ίδια με",
            note="Τα στοιχεία σας πηγαίνουν μόνο στον τεχνικό μας.", privt="Απόρρητο")


def _home(p, B):
    L = lambda k: B.path_of("el", k)  # noqa: E731
    pc = lambda n, s="(min-width: 1000px) 30vw, 100vw": B.pic(n, "el", s, zoom=False)  # noqa: E731
    svc = [("villa", "pisina-psifida-deck-vradini", "Πισίνα για βίλα & Airbnb", "Κατασκευή τον χειμώνα, φωτογραφίες που φέρνουν κρατήσεις το καλοκαίρι."),
           ("hotel", "pisina-me-xaplostres-kai-deck", "Πισίνα ξενοδοχείου", "Για studios, διαμερίσματα και μικρά ξενοδοχεία με πολλούς λουόμενους."),
           ("overflow", "pisina-yperxeilisis-skouro-liner", "Πισίνα υπερχείλισης", "Η επιφάνεια-καθρέφτης που ξεχωρίζει στις πλατφόρμες κρατήσεων."),
           ("rentready", "pisina-prokat-thea-thalassa", "Έτοιμη πριν τη σεζόν", "Το ημερολόγιο ανάποδα από την πρώτη κράτηση."),
           ("rentcare", "tirkouaz-nero-pisinas-leuko-liner", "Συντήρηση στη σεζόν", "Αυτοματισμοί και ρουτίνα για κάθε αλλαγή επισκεπτών."),
           ("family", "skalia-se-olo-to-platos-pisinas", "Ρηχή ζώνη για παιδιά", "Για καταλύματα που φιλοξενούν οικογένειες.")]
    cards = "".join('<a href="%s">%s<span><b>%s</b><small>%s</small><i>Δείτε περισσότερα →</i></span></a>' % (L(k), pc(n), t, s) for k, n, t, s in svc)
    places = "".join("<span>%s</span>" % x for x in ["Λήμνος", "Μύκονος", "Ρόδος", "Κέρκυρα", "Σαλαμίνα", "Ωρωπός", "Τρίκαλα", "Καλλιθέα", "Αττική"] * 2)
    return """<section class="hero"><div class="w hero-g">
 <div>
  <p class="eyebrow">Πισίνες για βίλες, Airbnb και ξενοδοχεία · {area}</p>
  <h1>Πισίνα για βίλα και κατάλυμα, <em>στημένη τον χειμώνα</em>, έτοιμη για την πρώτη κράτηση</h1>
  <p class="lead">Πισίνες προκάτ για βίλες προς ενοικίαση, Airbnb, studios και μικρά ξενοδοχεία. Χαλύβδινος σκελετός, liner Haogenplast με γραπτή εγγύηση 10 ετών, εξοπλισμός για πολλούς λουόμενους και μία ομάδα από την αυτοψία ως το πρώτο γέμισμα.</p>
  <ul class="ticks"><li>Κατασκευή εκτός σεζόν, χωρίς να χαθεί κράτηση</li><li>Αυτόματη απολύμανση για σπίτια με αλλαγές επισκεπτών</li><li>Πισίνα και ζακούζι για κατάλυμα στη Λήμνο</li></ul>
  <div class="cta"><a class="btn btn-l" href="#forma">Θέλω δωρεάν προσφορά</a><a class="btn btn-wa btn-l" href="https://wa.me/{wa}">{wai}Φωτογραφία στο WhatsApp</a></div>
  <p class="hero-note">Ή καλέστε: <a href="tel:+302121048320">+30 212 104 8320</a> · Δευτέρα–Σάββατο</p>
 </div>
 <figure class="arch">{hero}<figcaption>{hero_cap}</figcaption></figure>
</div></section>
{form1}
{trust}
<div class="places" aria-label="Πού έχουμε φτιάξει πισίνες"><div class="places-t">{places}</div></div>
<section class="band"><div class="w"><div class="bh"><div><p class="eyebrow">Τι φτιάχνουμε</p><h2>Διαλέξτε πισίνα. Τα υπόλοιπα τα αναλαμβάνουμε εμείς.</h2></div><a href="{lap}">Και πισίνα κολύμβησης →</a></div>
<div class="svc">{cards}</div></div></section>
<section class="band band-sand"><div class="w">
 <div class="bh"><div><p class="eyebrow">Γιατί προκάτ</p><h2>Ίδια πισίνα, χωρίς τους μήνες της οικοδομής</h2></div><a href="{vs}">Προκάτ ή μπετόν; Η σύγκριση →</a></div>
 <div class="pgain">
  <div><h3>Χωρίς σκελετό από εργοστάσιο</h3><ul><li>Καλούπια, σίδερα, μπετόν και αναμονή να «τραβήξει».</li><li>Μάστορες που αλλάζουν σε κάθε φάση.</li><li>Χρονοδιάγραμμα που ξεφεύγει με κάθε βροχή.</li><li>Ρωγμή στο μπετόν σημαίνει σπάσιμο.</li></ul></div>
  <div><h3>Με σκελετό Pisina Prokat - Spartakos</h3><ul><li>Panels χάλυβα με ακρίβεια χιλιοστού, έτοιμα από το εργοστάσιο.</li><li>Μία ομάδα από την πρώτη μέτρηση ως το πρώτο μπάνιο.</li><li>Ξέρετε από την αρχή πότε θα κολυμπήσετε.</li><li>Σε 15 ή 20 χρόνια αλλάζει μόνο το liner, όχι η πισίνα.</li></ul></div>
 </div>
</div></section>
<section class="band"><div class="w">
 <div class="bh"><div><p class="eyebrow">Από τον σκελετό στο νερό</p><h2>Έτσι γίνεται μια πισίνα προκάτ</h2></div><a href="{frame}">Ο σκελετός από κοντά →</a></div>
 <div class="ba">
  <figure><span class="tag">1 · Σκελετός</span>{ba1}<figcaption>Τα panels στήνονται και στηρίζονται από έξω.</figcaption></figure>
  <figure><span class="tag">2 · Liner</span>{ba2}<figcaption>Η μεμβράνη ντύνει δάπεδο, τοιχώματα και σκαλιά.</figcaption></figure>
  <figure><span class="tag">3 · Νερό</span>{ba3}<figcaption>Γέμισμα, ρύθμιση εξοπλισμού, πρώτο μπάνιο.</figcaption></figure>
 </div>
</div></section>
<section class="band band-ink"><div class="w">
 <div class="bh"><div><p class="eyebrow">Πώς δουλεύουμε</p><h2>Τέσσερα βήματα, ένας υπεύθυνος</h2></div><a href="{timeline}">Το χρονοδιάγραμμα αναλυτικά →</a></div>
 <ol class="steps"><li><b>Τηλέφωνο ή φωτογραφία</b>Μας λέτε τι έχετε στο μυαλό σας και πού.</li><li><b>Αυτοψία</b>Μετράμε, βλέπουμε έδαφος, πρόσβαση, ρεύμα, νερό.</li><li><b>Γραπτή προσφορά</b>Κάθε εργασία χωριστά, με σχέδιο και υλικά.</li><li><b>Κατασκευή & παράδοση</b>Στήσιμο, liner, γέμισμα και οδηγίες χρήσης.</li></ol>
</div></section>
{reviews}
<section class="band"><div class="w two">
 <div>{liner_fig}</div>
 <div><p class="eyebrow">Liner Haogenplast</p><h2>Το χρώμα του νερού το διαλέγετε εσείς</h2>
 <p>Το ίδιο νερό φαίνεται τιρκουάζ πάνω σε λευκό liner, πράσινο της θάλασσας πάνω σε άμμο, βαθύ μπλε πάνω σε ανθρακί. Φέρνουμε δείγματα στην αυτοψία και τα βλέπετε στο φως του δικού σας κήπου.</p>
 <p><a href="{colours}">Πώς διαλέγω χρώμα →</a> · <a href="{liner}">Όλα για το liner →</a></p></div>
</div></section>
<section class="band band-sand"><div class="w"><div class="bh"><div><p class="eyebrow">Έργα</p><h2>Πισίνες που έχουμε παραδώσει</h2></div><a href="{erga}">Όλες οι φωτογραφίες →</a></div>
{gal}</div></section>
<section class="band"><div class="w two">
 <div class="offer"><p class="eyebrow">Η δέσμευσή μας</p><h2>Τι παίρνετε μαζί με την πισίνα</h2>
 <ul class="ticks"><li>Γραπτή προσφορά με κάθε εργασία και υλικό χωριστά</li><li>Liner Haogenplast με γραπτή εγγύηση 10 ετών</li><li>Ρύθμιση εξοπλισμού και επίδειξη στην παράδοση</li><li>Τηλέφωνο και WhatsApp για ό,τι χρειαστείτε μετά</li></ul>
 <a class="btn" href="#forma">Ζητήστε προσφορά</a></div>
 <div><p class="eyebrow">Οδηγοί</p><h2>Πριν αποφασίσετε</h2>
 <ul class="guide-list"><li><a href="{permit}">Χρειάζομαι άδεια;</a></li><li><a href="{price}">Από τι εξαρτάται η τιμή</a></li><li><a href="{visit}">Τι γίνεται στην αυτοψία</a></li><li><a href="{salt}">Αλάτι ή χλώριο</a></li><li><a href="{heat}">Ζεστό νερό από τον Απρίλιο</a></li><li><a href="{weekly}">Πόση φροντίδα θέλει</a></li></ul></div>
</div></section>
""".format(area="Όλη η Ελλάδα", wa=B.WA, wai=B.WA_ICON, form1=B.form("el", "Μάθετε τι πισίνα χωράει στον χώρο σας", "forma"),
           trust=B.trust("el"), reviews=B.reviews("el"), places=places, cards=cards,
           hero=B.pic("pisina-petrino-spiti-limnos", "el", "(min-width: 1000px) 40vw, 100vw", eager=True),
           hero_cap=B.PHOTOS["pisina-petrino-spiti-limnos"][0],
           ba1=pc("skeletos-pisinas-prokat-panels", "(min-width: 1000px) 30vw, 33vw"),
           ba2=pc("gkri-liner-pisinas-topothetisi", "(min-width: 1000px) 30vw, 33vw"),
           ba3=pc("tirkouaz-nero-pisinas-leuko-liner", "(min-width: 1000px) 30vw, 33vw"),
           liner_fig=B.fig("liner-psifida-gemisma-pisinas", "el"),
           gal=B.gallery(["pisina-prokat-thea-thalassa", "anthraki-liner-pisina-skalia", "yperypsomeni-pisina-fotismeni",
                          "pisina-me-xaplostres-kai-deck"], "el", "gal gal-4"),
           lap=L("lap"), vs=L("vs"), frame=L("frame"), timeline=L("timeline"), colours=L("colours"), liner=L("liner"), erga=L("projects"),
           permit=L("permit"), price=L("price"), visit=L("visit"), salt=L("salt"), heat=L("heat"), weekly=L("weekly"))


HOME = dict(path="/", title="Πισίνα για βίλα, Airbnb & ξενοδοχείο | Pisina Prokat - Spartakos",
            desc="Πισίνες προκάτ για βίλες προς ενοικίαση, Airbnb, studios και ξενοδοχεία: κατασκευή εκτός σεζόν, εξοπλισμός για πολλούς λουόμενους. Δωρεάν προσφορά.",
            h1="Πισίνα για βίλα και κατάλυμα", short="Αρχική", hero="pisina-petrino-spiti-limnos", body=_home, cls="home", form_id="forma-2", form_title="Έτοιμοι; Η προσφορά είναι δωρεάν.",
            faq=[("Πόσο γρήγορα θα κολυμπήσω;", "Η κατασκευή στο οικόπεδο μετριέται σε εβδομάδες, γιατί ο σκελετός έρχεται έτοιμος και δεν περιμένουμε μπετόν να στεγνώσει. Το ακριβές πρόγραμμα, μαζί με τον χρόνο της έγκρισης, το γράφουμε στην προσφορά."),
                 ("Πόσο κοστίζει;", "Δεν δίνουμε τιμές «από», γιατί δύο πισίνες ίδιου μεγέθους μπορεί να διαφέρουν πολύ σε εκσκαφή, εξοπλισμό και πρόσβαση. Μετά την αυτοψία παίρνετε γραπτή προσφορά με κάθε εργασία χωριστά, χωρίς χρέωση."),
                 ("Δουλεύετε εκτός Αττικής;", "Ναι, σε όλη την Ελλάδα. Έχουμε παραδώσει πισίνες σε Λήμνο, Μύκονο, Ρόδο, Κέρκυρα, Σαλαμίνα, Ωρωπό και Τρίκαλα."),
                 ("Τι εγγύηση έχει;", "Το liner Haogenplast έχει γραπτή εγγύηση 10 ετών. Για τον εξοπλισμό ισχύει η εγγύηση κάθε κατασκευαστή, και την κατασκευή την υποστηρίζουμε εμείς.")],
            faq_title="Ό,τι ρωτάνε όλοι πριν πάρουν τηλέφωνο")


def _projects(p, B):
    groups = [("Πισίνες σε κήπους και βεράντες", ["pisina-prokat-thea-thalassa", "pisina-petrino-spiti-limnos", "pisina-gazon-xylini-stefani",
                                                   "pisina-me-xaplostres-kai-deck", "skouro-liner-pisina-deck", "anthraki-liner-pisina-skalia"]),
              ("Υπερχείλιση και υπερυψωμένες", ["pisina-yperxeilisis-skouro-liner", "pisina-yperxeilisis-thea-lofoi", "yperypsomeni-pisina-me-kanape",
                                                "yperypsomeni-pisina-fotismeni", "kanali-yperxeilisis-schara-konta", "pisina-ydromasaz-limnos-pergola"]),
              ("Το βράδυ", ["pisina-limnos-fota-vrady", "fotismos-pisinas-led-vrady", "pisina-psifida-deck-vradini", "skouro-liner-pisina-kipos-vrady"]),
              ("Στη φάση της κατασκευής", ["skeletos-pisinas-prokat-panels", "ekskafi-pisinas-panels-solines", "antiridies-panels-pisinas-prokat",
                                           "dapedo-pisinas-prokat-prin-liner", "gooniaka-skalia-pisinas-prokat", "skeletos-yperypsomenis-pisinas",
                                           "kanali-yperxeilisis-skeletos", "skimmer-pisinas-prokat-panel", "xylino-deck-pisinas-kataskevi"]),
              ("Liner, σκαλιά και λεπτομέρειες", ["gkri-liner-pisinas-topothetisi", "skalia-pisinas-leuko-liner", "skalia-se-olo-to-platos-pisinas",
                                                  "liner-psifida-gemisma-pisinas", "pisina-prokat-gemisma-liner-ammou", "stomio-epistrofis-pisinas-liner",
                                                  "anoxeidoti-skala-pisinas", "stefani-pisinas-marmaro-leuko", "xylini-stefani-pisinas-leptomereia"])]
    out = """<section class="phero"><div class="w">{crumbs}<p class="eyebrow">Έργα</p><h1>Έργα: πισίνες προκάτ που έχουμε φτιάξει</h1>
<p class="lead">Φωτογραφίες από πραγματικά έργα, από τη Λήμνο ως την Κέρκυρα: τελειωμένες πισίνες, πισίνες τη νύχτα και στιγμές από την κατασκευή. Πατήστε μια φωτογραφία για να τη δείτε μεγάλη.</p>
<div class="cta"><a class="btn" href="#forma">Θέλω κι εγώ προσφορά</a><a class="btn btn-wa" href="https://wa.me/{wa}">{wai}WhatsApp</a></div></div></section>""".format(
        crumbs=B.crumbs(p), wa=B.WA, wai=B.WA_ICON)
    for h, names in groups:
        out += '<section class="band"><div class="w"><h2>%s</h2>%s</div></section>' % (h, B.gallery(names, "el"))
    out += B.trust("el") + B.reviews("el")
    return out


PAGES = {"home": HOME}

PAGES["projects"] = dict(
    slug="erga", short="Έργα", title="Έργα: φωτογραφίες από πισίνες προκάτ | Pisina Prokat - Spartakos",
    desc="Φωτογραφίες από πισίνες προκάτ που έχουμε κατασκευάσει: Λήμνος, κήποι, βεράντες, υπερχείλιση, φωτισμός το βράδυ και στάδια κατασκευής.",
    h1="Έργα", hero="pisina-petrino-spiti-limnos", body=_projects,
    rel=["overflow", "hotel", "raised", "villa"])


def _faq(p, B):
    return """<section class="phero"><div class="w">{crumbs}<p class="eyebrow">Ερωτήσεις</p><h1>Συχνές ερωτήσεις για πισίνες προκάτ</h1>
<p class="lead">Οι απαντήσεις που δίνουμε κάθε μέρα στο τηλέφωνο, μαζεμένες σε μία σελίδα. Αν η δική σας ερώτηση λείπει, γράψτε μας στο WhatsApp.</p></div></section>""".format(crumbs=B.crumbs(p))


PAGES["faq"] = dict(
    slug="erotiseis", short="Ερωτήσεις", title="Συχνές ερωτήσεις για πισίνα προκάτ | Pisina Prokat - Spartakos",
    desc="Απαντήσεις για πισίνες προκάτ: διάρκεια ζωής, άδεια, χρόνος κατασκευής, liner, ρεύμα, νερό, χειμώνας, εγγύηση και πώς βγαίνει η τιμή.",
    h1="Συχνές ερωτήσεις", hero="tirkouaz-nero-pisinas-leuko-liner", body=_faq, faq_title="Οι απαντήσεις",
    faq=[("Τι ακριβώς είναι μια πισίνα προκάτ;", 'Μόνιμη πισίνα με τοιχώματα από γαλβανισμένα χαλύβδινα panels, που φτιάχνονται στο εργοστάσιο και βιδώνονται στο έργο, και στεγάνωση από liner PVC. Δείτε <a href="/skeletos-pisinas-prokat/">τον σκελετό</a> και <a href="/liner-haogenplast/">το liner</a>.'),
         ("Πόσα χρόνια κρατάει;", "Ο σκελετός δεν ακουμπά νερό και είναι φτιαγμένος για να ζει στο έδαφος, άρα κρατάει δεκαετίες. Το liner έχει γραπτή εγγύηση 10 ετών και συνήθως ζει περισσότερο. Όταν κουραστεί, αλλάζει μόνο αυτό."),
         ("Θέλει οικοδομική άδεια;", 'Για πισίνα με επιφάνεια νερού έως 50 m² αρκεί συνήθως έγκριση εργασιών μικρής κλίμακας, που την ετοιμάζει μηχανικός. Περισσότερα στη σελίδα <a href="/adeia-gia-pisina-prokat/">άδεια για πισίνα</a>.'),
         ("Πόσο καιρό κρατάει η κατασκευή;", 'Εβδομάδες, όχι μήνες. Ο ακριβής χρόνος εξαρτάται από μέγεθος, έδαφος, πρόσβαση και εξοπλισμό και τον γράφουμε στην προσφορά. Δείτε <a href="/chronodiagramma-kataskevis/">το χρονοδιάγραμμα</a>.'),
         ("Μπορώ να επιλέξω οποιοδήποτε σχήμα;", "Ορθογώνιο, σχήμα Γ, με εσοχή για σκαλιά ή πάγκο. Τα panels δίνουν ευθείες γραμμές. Το liner κόβεται ακριβώς στο τελικό σχήμα."),
         ("Τι βάθος προτείνετε;", "Για τις περισσότερες οικογενειακές πισίνες 1,20 έως 1,50 m. Για μικρές πισίνες και spa λιγότερο. Βουτιές με κεφάλι δεν προτείνουμε σε ιδιωτικές πισίνες αυτού του βάθους."),
         ("Πόσο ρεύμα καίει;", 'Ο μεγαλύτερος καταναλωτής είναι η αντλία. Με αντλία μεταβλητών στροφών και σωστό πρόγραμμα λειτουργίας η κατανάλωση πέφτει αισθητά. Δείτε <a href="/michanostasio-pisinas/">μηχανοστάσιο</a>.'),
         ("Πόσο νερό θέλει το πρώτο γέμισμα;", "Όσο ο όγκος της πισίνας: μήκος × πλάτος × μέσο βάθος. Μια πισίνα 8 × 4 m με μέσο βάθος 1,40 m θέλει περίπου 45 κυβικά. Σε νησιά συχνά έρχεται με βυτίο."),
         ("Τι γίνεται τον χειμώνα;", 'Η πισίνα μένει γεμάτη. Κατεβάζουμε λίγο τη στάθμη, προστατεύουμε τις σωληνώσεις και βάζουμε κάλυμμα. Δείτε <a href="/xeimerino-kleisimo-pisinas/">χειμερινό κλείσιμο</a>.'),
         ("Φτιάχνετε σε νησιά;", 'Ναι. Τα panels και το liner ταξιδεύουν εύκολα με φορτηγό και πλοίο, και τα περισσότερα καταλύματά μας είναι σε νησιά. Δείτε <a href="/pisina-gia-vila-kai-katalyma/">πισίνα σε νησί</a>.'),
         ("Πώς βγαίνει η τιμή;", 'Μετά την αυτοψία, με γραπτή προσφορά ανά εργασία. Δεν δίνουμε τιμές «από». Δείτε <a href="/timi-pisinas-prokat/">τι επηρεάζει την τιμή</a>.'),
         ("Αναλαμβάνετε πισίνες για καταλύματα με άδεια λειτουργίας;", 'Ναι. Τα τεχνικά τα προσαρμόζουμε σε ό,τι ορίσει ο μηχανικός σας για το κατάλυμα. Δείτε την <a href="/pisina-xenodocheiou/">πισίνα ξενοδοχείου</a>.')],
    rel=["price", "permit", "timeline", "warranty"])


def _contact(p, B):
    return """<section class="phero"><div class="w">{crumbs}<p class="eyebrow">Επικοινωνία</p><h1>Επικοινωνία με τη Pisina Prokat - Spartakos</h1>
<p class="lead">Ο πιο γρήγορος δρόμος: μια φωτογραφία του χώρου στο WhatsApp ή στο Viber, με την περιοχή και περίπου τις διαστάσεις. Ο τεχνικός απαντά συνήθως την ίδια μέρα.</p>
<div class="cta"><a class="btn" href="tel:{tel}">Κλήση {phone}</a><a class="btn btn-wa" href="https://wa.me/{wa}">{wai}WhatsApp {mobile}</a></div></div></section>
<section class="band"><div class="w contact-g">
 <div class="card"><h2>Στοιχεία</h2><p><b>Τηλέφωνο:</b> <a href="tel:{tel}">{phone}</a><br><b>WhatsApp · Viber:</b> <a href="https://wa.me/{wa}">{mobile}</a><br><b>Email:</b> <a href="mailto:{email}">{email}</a><br><b>Ώρες:</b> Δευτέρα–Σάββατο 8:00–20:00</p>
 <p><b>Γραφείο:</b> {addr}</p><p>Η κατασκευή γίνεται στον δικό σας χώρο, σε όλη την Ελλάδα.</p>
 <ul class="areas"><li>Αττική</li><li>Σαλαμίνα</li><li>Κυκλάδες</li><li>Δωδεκάνησα</li><li>Ιόνιο</li><li>Βόρειο Αιγαίο</li><li>Θεσσαλία</li></ul></div>
 <div><iframe class="map" title="Χάρτης" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q=SPARTAKOS%20PISINA%20%CE%9E%CE%B5%CE%BD%CE%BF%CF%86%CF%8E%CE%BD%CF%84%CE%BF%CF%82%20112%20%CE%9A%CE%B1%CE%BB%CE%BB%CE%B9%CE%B8%CE%AD%CE%B1&output=embed"></iframe>
 <p class="small"><a href="{maps}" rel="noopener">Άνοιγμα στο Google Maps</a></p></div>
</div></section>""".format(crumbs=B.crumbs(p), tel=B.PHONE_TEL, phone=B.PHONE, wa=B.WA, wai=B.WA_ICON, mobile=B.MOBILE, email=B.EMAIL,
                           addr=B.ADDR["el"], maps=B.MAPS)


PAGES["contact"] = dict(
    slug="epikoinonia", short="Επικοινωνία", title="Επικοινωνία για πισίνα προκάτ | Pisina Prokat - Spartakos",
    desc="Τηλέφωνο, WhatsApp, Viber και email για πισίνα προκάτ. Στείλτε φωτογραφία του χώρου και πάρτε γραπτή προσφορά χωρίς χρέωση.",
    h1="Επικοινωνία", hero="pisina-me-xaplostres-kai-deck", body=_contact)


PAGES["privacy"] = dict(
    slug="aporrito", short="Απόρρητο", title="Απόρρητο και χρήση φωτογραφιών | Pisina Prokat - Spartakos",
    desc="Πώς χρησιμοποιούμε τα στοιχεία της φόρμας προσφοράς και ποιοι είναι οι όροι χρήσης των φωτογραφιών του ιστότοπου.",
    h1="Απόρρητο", hero="xylini-stefani-pisinas-leptomereia", no_form=True,
    body="""<section class="phero"><div class="w w-n"><h1>Απόρρητο και φωτογραφίες</h1></div></section>
<section class="band"><div class="w w-n prose">
<h2>Ποιος είναι υπεύθυνος</h2><p>Ο ιστότοπος «Pisina Prokat - Spartakos» ανήκει στην επιχείρηση Πισίνες Σπάρτακος, Ξενοφώντος 112, 176 74 Καλλιθέα, email pisina.gr@gmail.com.</p>
<h2>Τι στοιχεία συλλέγουμε</h2><p>Μόνο όσα γράφετε στη φόρμα: όνομα, τηλέφωνο, περιοχή, διαστάσεις και σχόλια. Τα στέλνουμε με email στον τεχνικό μας για να σας απαντήσει για την πισίνα σας. Δεν τα πουλάμε, δεν τα δίνουμε σε τρίτους για διαφήμιση και δεν στέλνουμε newsletter.</p>
<p>Ο ιστότοπος δεν χρησιμοποιεί cookies παρακολούθησης. Οι γραμματοσειρές φορτώνονται από το Google Fonts και ο χάρτης από το Google Maps, που έχουν τους δικούς τους όρους.</p>
<p>Μπορείτε να ζητήσετε διαγραφή των στοιχείων σας με ένα email στο pisina.gr@gmail.com.</p>
<h2 id="photos">Φωτογραφίες</h2><p>Οι φωτογραφίες έργων είναι της επιχείρησης Πισίνες Σπάρτακος. Μπορείτε να τις μοιραστείτε με σύνδεσμο προς αυτή τη σελίδα. Για άλλη χρήση, ζητήστε άδεια από τη σελίδα <a href="/epikoinonia/">επικοινωνίας</a>. Οι φωτογραφίες liner με την ένδειξη «φωτογραφία κατασκευαστή» ανήκουν στην Haogenplast.</p>
</div></section>""")

NOT_FOUND = dict(title="Η σελίδα δεν βρέθηκε | Pisina Prokat - Spartakos", desc="Η διεύθυνση δεν υπάρχει. Δείτε τις πισίνες προκάτ ή ζητήστε προσφορά.",
                 h1="Η σελίδα δεν βρέθηκε", hero="tirkouaz-nero-pisinas-leuko-liner",
                 body="""<section class="phero"><div class="w w-n"><h1>Η σελίδα δεν βρέθηκε</h1><p class="lead">Ίσως η διεύθυνση άλλαξε. Ξεκινήστε από την {{k:home|αρχική}}, τα {{k:projects|έργα}} ή γράψτε μας για προσφορά παρακάτω.</p></div></section>""")

from pages_el2 import PAGES as _P2  # noqa: E402
from pages_el3 import PAGES as _P3  # noqa: E402
PAGES.update(_P2)
PAGES.update(_P3)
