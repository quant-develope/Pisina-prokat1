// Worker "pisina-prokat1": since 2026-12-26 this site is merged into the main site spartakos-pisina.com.
// The owner chose one strong site instead of several similar ones (Google treats a group of near-identical
// sites with the same phone and address as a doorway network). Every request gets a permanent 301
// to the closest page of the main site, so links and Google signals move there.
// The old pages stay in site/ and in git history; to undo, restore worker.js from git.

const MAIN = "https://spartakos-pisina.com";

// old path on this site -> page of spartakos-pisina.com
const TARGET = {
  "/": "/pisina-gia-vila/",
  "/adeia-gia-pisina-prokat/": "/pisina-xoris-adeia/",
  "/aftopsia-pisinas/": "/contacts/",
  "/antikatastasi-liner-pisinas/": "/antikatastasi-liner/",
  "/aporrito/": "/privacy-policy/",
  "/chroma-nerou-pisinas/": "/chromata-liner-pisinas/",
  "/chronodiagramma-kataskevis/": "/chronos-kataskevis-pisinas/",
  "/eggyisi-pisinas/": "/diarkeia-zois-pisinas-prokat/",
  "/en/": "/en/pisina-gia-vila/",
  "/en/adeia-gia-pisina-prokat/": "/en/pisina-xoris-adeia/",
  "/en/aftopsia-pisinas/": "/en/contacts/",
  "/en/aporrito/": "/en/privacy-policy/",
  "/en/chroma-nerou-pisinas/": "/en/chromata-liner-pisinas/",
  "/en/chronodiagramma-kataskevis/": "/en/chronos-kataskevis-pisinas/",
  "/en/eggyisi-pisinas/": "/en/diarkeia-zois-pisinas-prokat/",
  "/en/epikoinonia/": "/en/contacts/",
  "/en/erga/": "/en/ta-erga-mas/",
  "/en/erotiseis/": "/en/syxnes-erotiseis/",
  "/en/fota-pisinas-led/": "/en/fotismos-pisinas/",
  "/en/frontida-pisinas-evdomada/": "/en/programma-syntirisis-pisinas/",
  "/en/kalymma-kai-asfaleia/": "/en/kalymma-pisinas/",
  "/en/liner-haogenplast/": "/en/liner-haogenplast/",
  "/en/michanostasio-pisinas/": "/en/michanostasio-pisinas/",
  "/en/oikogeniaki-pisina/": "/en/oikogeneiaki-pisina/",
  "/en/pisina-etoimi-prin-ti-sezon/": "/en/pote-na-kataskevasete-pisina/",
  "/en/pisina-gia-vila-kai-katalyma/": "/en/pisina-gia-vila/",
  "/en/pisina-kolymvisis-makria/": "/en/pisina-gia-kolymvisi/",
  "/en/pisina-me-alati/": "/en/ilektrolysi-alatos-pisinas/",
  "/en/pisina-prokat-me-skimmer/": "/en/pisina-me-skimmer/",
  "/en/pisina-prokat-yperxeilisis/": "/en/pisines-me-kanali-ypercheilisis/",
  "/en/pisina-xenodocheiou/": "/en/pisina-xenodocheiou/",
  "/en/prokat-i-beton/": "/en/typoi-pisinas-kataskevi/",
  "/en/skalia-kai-pagkakia-pisinas/": "/en/skala-pisinas/",
  "/en/skeletos-pisinas-prokat/": "/en/metallika-panels-pisinas/",
  "/en/stefani-kai-periigyros/": "/en/dapedo-gyro-apo-pisina/",
  "/en/syntirisi-pisinas-katalymatos/": "/en/syntirisi-pisinas-apo-apostasi/",
  "/en/thola-prasina-nera/": "/en/prasino-nero-pisinas/",
  "/en/ti-periechei-i-prosfora/": "/en/kostos-pisinas/",
  "/en/timi-pisinas-prokat/": "/en/kostos-pisinas/",
  "/en/xeimerino-kleisimo-pisinas/": "/en/kleisimo-pisinas-xeimona/",
  "/en/yperypsomenes-pisines/": "/en/yperypsomeni-pisina-prokat/",
  "/en/zesto-nero-pisinas/": "/en/thermansi-pisinas/",
  "/epikoinonia/": "/contacts/",
  "/erga/": "/ta-erga-mas/",
  "/erotiseis/": "/syxnes-erotiseis/",
  "/fota-pisinas-led/": "/fotismos-pisinas/",
  "/frontida-pisinas-evdomada/": "/programma-syntirisis-pisinas/",
  "/kalymma-kai-asfaleia/": "/kalymma-pisinas/",
  "/liner-haogenplast/": "/liner-haogenplast/",
  "/michanostasio-pisinas/": "/michanostasio-pisinas/",
  "/oikogeniaki-pisina/": "/oikogeneiaki-pisina/",
  "/pisina-etoimi-prin-ti-sezon/": "/pote-na-kataskevasete-pisina/",
  "/pisina-gia-avli/": "/mikri-pisina-avli/",
  "/pisina-gia-vila-kai-katalyma/": "/pisina-gia-vila/",
  "/pisina-kolymvisis-makria/": "/pisina-gia-kolymvisi/",
  "/pisina-me-alati/": "/ilektrolysi-alatos-pisinas/",
  "/pisina-prokat-me-skimmer/": "/pisina-me-skimmer/",
  "/pisina-prokat-yperxeilisis/": "/pisines-me-kanali-ypercheilisis/",
  "/pisina-se-nisi/": "/pisines-prokat-nisia/",
  "/pisina-xenodocheiou/": "/pisina-xenodocheiou/",
  "/pisina-ydromasaz-spa/": "/mini-pisina/",
  "/prokat-i-beton/": "/typoi-pisinas-kataskevi/",
  "/skalia-kai-pagkakia-pisinas/": "/skala-pisinas/",
  "/skeletos-pisinas-prokat/": "/metallika-panels-pisinas/",
  "/stefani-kai-periigyros/": "/dapedo-gyro-apo-pisina/",
  "/syntirisi-pisinas-katalymatos/": "/syntirisi-pisinas-apo-apostasi/",
  "/thola-prasina-nera/": "/prasino-nero-pisinas/",
  "/ti-periechei-i-prosfora/": "/kostos-pisinas/",
  "/timi-pisinas-prokat/": "/kostos-pisinas/",
  "/xeimerino-kleisimo-pisinas/": "/kleisimo-pisinas-xeimona/",
  "/yperypsomenes-pisines/": "/yperypsomeni-pisina-prokat/",
  "/zesto-nero-pisinas/": "/thermansi-pisinas/"
};

export default {
  async fetch(request) {
    const url = new URL(request.url);
    let path = url.pathname;
    if (!path.endsWith("/") && !/\.[a-z0-9]+$/i.test(path)) path += "/";
    const target = TARGET[path] || (path === "/robots.txt" ? path : /^\/sitemap.*\.xml$/.test(path) ? "/sitemap.xml"
      : path === "/en" || path.startsWith("/en/") ? "/en/" : "/");
    return new Response(null, { status: 301, headers: { Location: MAIN + target, "Cache-Control": "public, max-age=86400" } });
  },
};
