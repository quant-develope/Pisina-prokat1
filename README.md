# Pisina Prokat - Spartakos (fourth pools site)

> **2026-12-26: this site is merged into spartakos-pisina.com.** `worker.js` now answers every request with a
> permanent 301 to the closest page of the main site (map in `TARGET`). The owner chose one strong site
> instead of several similar ones. The old pages are kept in `site/` and `src/`; to bring the site back,
> restore the previous `worker.js` from git history.


Sales-first static site, Greek + English (35 + 35 pages), served by the Cloudflare worker `pisina-prokat1` (Workers Builds: push to `main` = deploy).

- Build: `python3 src/build.py` rewrites `site/` (commit `src/` and `site/` together). Needs Pillow.
- Pages: `src/pages_el*.py` and `src/pages_en*.py` (same keys in both languages; the build stops if one is missing).
  In text, `{{k:KEY|text}}` links to a page, `{{ph:NAME}}` inserts a photo with its caption, `{{cta}}` a call-to-action strip.
  Pages with `service=True` (pool types) get the trust bar and the Google reviews block.
- Photos: `src/photos/*.jpg` with Greek and English captions in `src/photos.py`. The build makes `img/NAME.jpg` (what Google Images indexes),
  WebP 600/1200 and a 1200×630 og image. Haogenplast photos are the manufacturer's and are captioned as such.
- Reviews: `REVIEWS` in `src/build.py`, only real Google reviews, word for word.
- SEO: canonical + hreflang el/en/x-default, `sitemap.xml` (index) → `sitemap-pages.xml` + `sitemap-images.xml`,
  JSON-LD (business with opening hours, Service on pool pages, breadcrumbs, Article, FAQ, ImageObject with licence info).
- Site address: `vars.SITE_URL` in `wrangler.jsonc`. When a custom domain is attached, change SITE_URL, rebuild, push, then set `REDIRECT` to `"on"`.
- Lead form: `worker.js` handles `POST /api/lead` and emails pisina.gr@gmail.com via Email Routing (binding LEAD), same as the other pool sites.
  If sending fails, the form offers WhatsApp / Viber / email with the message filled in.
- Design: whitewash cream, terracotta #c0532e, cobalt #2350a6, sun #e9a23b; Literata + Sofia Sans; arch-shaped photos;
  square buttons with a hard ink shadow; form right under the first screen; floating WhatsApp and a phone bar on mobile.
- Owner rules: prefab (prokat) pools only, no prices (price "on request"), light theme.

## Specialisation (owner decision 2026-11-03)

This site owns **pools for villas, holiday lets / Airbnb, studios and small hotels**. Do not add small/courtyard pool,
spa, island or liner-replacement pages: other Spartakos sites own those topics. Removed pages 301 in `worker.js` (MOVED).

Builds: push to `main` starts Cloudflare Workers Builds through the Cloudflare GitHub app. If a push gets no "Workers Builds" check on GitHub, the app link is broken (happened 2026-12-04, reconnected 2026-12-06): GitHub → Settings → Applications → Cloudflare Workers and Pages.
