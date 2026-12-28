"""Blog posts, legal pages and redirects carried over from the old Pixpa site.
Old addresses are kept exactly (glpxstudio.com/blog/<slug>, /terms-and-conditions, /privacy-policy)
so Google keeps the rankings those pages already have.
Source text lives in _blog_src/*.md. Runs from areas.py after finish.py."""
import re, pathlib, html as H
import markdown
import build, finish
from build import page, closer, BOOK, ROOT

SITE = "https://www.glpxstudio.com/"
SRC = ROOT / "_blog_src"

# Newest first, same order as the old blog index
POSTS = [
    "ai-headshots-vs-photographer-orlando",
    "headshots-con-ia-o-fotografo",
    "how-to-look-natural-in-photos",
    "como-salir-natural-en-las-fotos",
    "website-photos-small-business",
    "fotos-para-pagina-web-negocio",
    "conference-photography-orlando",
    "fotografia-conferencias-orlando",
    "linkedin-headshots-orlando",
    "foto-perfil-linkedin",
    "team-headshots-orlando-how-it-works",
    "fotos-corporativas-equipo-orlando",
    "realtor-headshots-branding-orlando",
    "fotos-para-realtors-orlando",
    "music-release-content-plan",
    "contenido-lanzamiento-musical",
    "studio-vs-on-location-headshots-orlando",
    "sesion-estudio-o-exteriores",
    "how-often-update-brand-photos",
    "product-photography-small-business-orlando",
    "holiday-party-photography-orlando",
    "prepare-for-branding-photoshoot",
    "branding-photography-cost-orlando",
    "album-cover-photography-orlando",
    "social-video-orlando-brands",
    "how-much-do-headshots-cost-orlando",
    "best-places-for-branding-photos-in-orlando",
    "branding-photos-vs-headshots",
    "what-to-wear-for-headshots-orlando",
    "actor-headshots-orlando-commercial-vs-theatrical",
    "how-to-choose-the-perfect-photographer",
    "your-local-guide-finding-the-best-photographer-in-orlando-near-me",
    "branding-photography-orlando-professional-services-to-elevate-your-business-brand",
    "essential-qualities-to-consider-when-hiring-an-orlando-photographer-for-your-next-shoot",
    "the-essential-role-of-digitals-in-your-modeling-career-why-you-need-them",
    "how-to-prepare-for-your-first-professional-photoshoot-a-photographers-guide",
    "why-professional-photography-matters-for-your-brand",
    "15-creative-poses-to-enhance-your-model-photography-portfolio",
]
TOPIC = {  # where each post should send readers next
    "ai-headshots-vs-photographer-orlando": ("Headshots", "headshots.html"),
    "headshots-con-ia-o-fotografo": ("Headshots", "headshots.html"),
    "how-to-look-natural-in-photos": ("Headshots", "headshots.html"),
    "como-salir-natural-en-las-fotos": ("Headshots", "headshots.html"),
    "website-photos-small-business": ("Commercial", "commercial-photography-orlando.html"),
    "fotos-para-pagina-web-negocio": ("Commercial", "commercial-photography-orlando.html"),
    "conference-photography-orlando": ("Corporate event", "corporate-event-photography-orlando.html"),
    "fotografia-conferencias-orlando": ("Corporate event", "corporate-event-photography-orlando.html"),
    "linkedin-headshots-orlando": ('Headshots', 'headshots.html'),
    "foto-perfil-linkedin": ('Headshots', 'headshots.html'),
    "fotos-corporativas-equipo-orlando": ('Team headshots', 'corporate-headshots-orlando.html'),
    "fotos-para-realtors-orlando": ('Branding', 'branding.html'),
    "music-release-content-plan": ('Editorial', 'editorial.html'),
    "contenido-lanzamiento-musical": ('Editorial', 'editorial.html'),
    "sesion-estudio-o-exteriores": ('Branding', 'branding.html'),
    "how-often-update-brand-photos": ("Branding", "branding.html"),
    "product-photography-small-business-orlando": ("Commercial", "commercial-photography-orlando.html"),
    "holiday-party-photography-orlando": ("Corporate event", "corporate-event-photography-orlando.html"),
    "prepare-for-branding-photoshoot": ("Branding", "branding.html"),
    "branding-photography-cost-orlando": ("Branding", "branding.html"),
    "realtor-headshots-branding-orlando": ("Branding", "branding.html"),
    "team-headshots-orlando-how-it-works": ("Team headshots", "corporate-headshots-orlando.html"),
    "album-cover-photography-orlando": ("Editorial", "editorial.html"),
    "social-video-orlando-brands": ("Video", "videography-orlando.html"),
    "how-much-do-headshots-cost-orlando": ("Headshots", "headshots.html"),
    "studio-vs-on-location-headshots-orlando": ("Branding", "branding.html"),
    "best-places-for-branding-photos-in-orlando": ("Branding", "branding.html"),
    "branding-photos-vs-headshots": ("Branding", "branding.html"),
    "what-to-wear-for-headshots-orlando": ("Headshots", "headshots.html"),
    "actor-headshots-orlando-commercial-vs-theatrical": ("Headshots", "headshots.html"),
    "how-to-choose-the-perfect-photographer": ("Branding", "branding.html"),
    "your-local-guide-finding-the-best-photographer-in-orlando-near-me": ("Headshots", "headshots.html"),
    "branding-photography-orlando-professional-services-to-elevate-your-business-brand": ("Branding", "branding.html"),
    "essential-qualities-to-consider-when-hiring-an-orlando-photographer-for-your-next-shoot": ("Headshots", "headshots.html"),
    "the-essential-role-of-digitals-in-your-modeling-career-why-you-need-them": ("Editorial", "editorial.html"),
    "how-to-prepare-for-your-first-professional-photoshoot-a-photographers-guide": ("Branding", "branding.html"),
    "why-professional-photography-matters-for-your-brand": ("Branding", "branding.html"),
    "15-creative-poses-to-enhance-your-model-photography-portfolio": ("Editorial", "editorial.html"),
}
# Spanish posts and their English pair (hreflang). Spanish pages get lang="es" and Spanish page chrome.
ES = {
    "headshots-con-ia-o-fotografo": "ai-headshots-vs-photographer-orlando",
    "como-salir-natural-en-las-fotos": "how-to-look-natural-in-photos",
    "fotos-para-pagina-web-negocio": "website-photos-small-business",
    "fotografia-conferencias-orlando": "conference-photography-orlando",
    "fotos-corporativas-equipo-orlando": "team-headshots-orlando-how-it-works",
    "foto-perfil-linkedin": "linkedin-headshots-orlando",
    "fotos-para-realtors-orlando": "realtor-headshots-branding-orlando",
    "contenido-lanzamiento-musical": "music-release-content-plan",
    "sesion-estudio-o-exteriores": "studio-vs-on-location-headshots-orlando",
}
EN_OF = {v: k for k, v in ES.items()}


def hreflang(slug):
    en = ES.get(slug, slug)
    es = EN_OF.get(slug, slug if slug in ES else None)
    if not es:
        return ""
    return (f'<link rel="alternate" hreflang="en" href="{SITE}blog/{en}/">\n'
            f'<link rel="alternate" hreflang="es" href="{SITE}blog/{es}/">\n'
            f'<link rel="alternate" hreflang="x-default" href="{SITE}blog/{en}/">\n')


REL = re.compile(r'((?:href|src)=")(?!https?:|mailto:|tel:|sms:|#|/|data:)')


def read(slug):
    raw = (SRC / f"{slug}.md").read_text().strip("\n")
    lines = raw.split("\n")
    title = lines[0].lstrip("# ").strip()
    date = lines[1].split(":", 1)[1].strip() if lines[1].startswith("date:") else ""
    body = "\n".join(lines[2:]).strip()
    return title, date, body


def to_html(md):
    out = markdown.markdown(md, extensions=["tables", "sane_lists"])
    out = re.sub(r"<h1>(.*?)</h1>", r"<h2>\1</h2>", out)  # one h1 per page
    return out


def clamp(s, n=155):
    """Trim to n characters on a word boundary. Google cuts the snippet near 160."""
    if len(s) <= n:
        return s
    return s[:n].rsplit(" ", 1)[0].rstrip(",;:.") + "…"


def excerpt(md, n=28, floor=90):
    """Opening prose, taking as many paragraphs as a usable snippet needs.

    A post that opens with one short punchy line used to produce a 65
    character description, under the ~70 Google wants, so keep adding
    paragraphs until there is enough to work with."""
    out = []
    for para in md.split("\n\n"):
        q = para.strip()
        if not q or q.startswith(("#", "-", "|", "*", "1.")):
            continue
        out.append(re.sub(r"[*_`]", "", q))
        if len(" ".join(out)) >= floor:
            break
    words = " ".join(out).split()
    return " ".join(words[:n]) + ("…" if len(words) > n else "")


def write_nested(path_rel, title, desc, body, extra_head=""):
    """Build with the shared template, run the final pass, then move into a folder so the old URL works."""
    tmp = ROOT / "_tmp_page.html"
    page(tmp.name, title, desc, body, extra_head)
    # These pages are served at a folder URL, so the canonical must carry the
    # trailing slash. Without it the canonical points at a URL that 301s back
    # here, and the sitemap (which uses the slash form) disagrees with the page.
    url = SITE + path_rel.rstrip("/") + "/"
    finish.finish(tmp, url)
    html = tmp.read_text()
    tmp.unlink()
    depth = path_rel.rstrip("/").count("/") + 1
    html = REL.sub(lambda m: m.group(1) + "../" * depth, html)
    html = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', html)
    html = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', html)
    dest = ROOT / path_rel / "index.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html)


MONTHS = {m: i for i, pair in enumerate(["jan ene", "feb feb", "mar mar", "apr abr", "may may", "jun jun", "jul jul",
                                        "aug ago", "sep sep", "oct oct", "nov nov", "dec dic"], 1) for m in pair.split()}


def iso_date(date):
    """'Oct 06, 2026' or '25 nov 2026' -> '2026-10-06'. Schema.org dates must be ISO 8601."""
    month = MONTHS[re.search(r"[A-Za-z]{3}", date).group(0).lower()]
    day, year = re.findall(r"\d+", date)
    return f"{year}-{month:02d}-{int(day):02d}"


def article_ld(title, date, desc, url):
    import json
    return ('<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "BlogPosting", "headline": title,
        "datePublished": iso_date(date), "description": desc, "mainEntityOfPage": url,
        "author": {"@type": "Person", "@id": SITE + "about.html#gerson", "name": "Gerson Lopez", "url": SITE + "about.html"},
        "publisher": {"@type": "Organization", "name": "GLPX Studio", "logo": {"@type": "ImageObject", "url": SITE + "assets/img/logo-black.png"}},
        "image": SITE + "assets/img/br-director.jpg",
    }, ensure_ascii=False) + "</script>\n")


# ------------------------------------------------------------------ posts
index_rows = []
for i, slug in enumerate(POSTS):
    title, date, md = read(slug)
    desc = H.escape(clamp(excerpt(md, 26)).replace('"', "'"), quote=True)
    topic, topic_href = TOPIC[slug]
    es = slug in ES
    pool = [p for p in POSTS if (p in ES) == es]
    nxt = pool[(pool.index(slug) + 1) % len(pool)]
    nxt_title = read(nxt)[0]
    T = dict(journal="Blog", by="Por Gerson Lopez · GLPX Studio, Orlando FL", work="Trabaja con GLPX",
             h3="Fotos que también venden.", side="Fotografía de marca, headshots, editorial y eventos en Orlando. Cada sesión se cotiza después de una llamada gratuita.",
             cta="Agenda una llamada gratis", see="Ver trabajo", nexte="Siguiente en el blog", all="Todos los artículos →") if es else dict(
             journal="Journal", by="By Gerson Lopez · GLPX Studio, Orlando FL", work="Work with GLPX",
             h3="Photos that do some of the selling.", side="Branding, headshot, editorial and event photography across Orlando. Every shoot is quoted after a free call.",
             cta="Book a free call", see="See " + topic.lower() + " work", nexte="Next in the journal", all="All posts →")
    body = f'''  <section class="page-hero post-hero">
    <div class="wrap">
      <div class="hero-copy">
        <p class="eyebrow"><a href="blog/">{T["journal"]}</a> · {date}</p>
        <h1>{title}</h1>
        <p class="post-by">{T["by"]}</p>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap post-wrap">
      <article class="post">
{to_html(md)}
      </article>
      <aside class="post-side">
        <p class="eyebrow">{T["work"]}</p>
        <h3>{T["h3"]}</h3>
        <p>{T["side"]}</p>
        <a class="btn btn--red" href="{BOOK}" target="_blank" rel="noopener">{T["cta"]}</a>
        <a class="btn btn--ghost" href="{topic_href}">{T["see"]}</a>
      </aside>
    </div>
  </section>

  <section class="section cream">
    <div class="wrap post-next">
      <p class="eyebrow">{T["nexte"]}</p>
      <h2><a href="blog/{nxt}/">{nxt_title}</a></h2>
      <p><a href="blog/">{T["all"]}</a></p>
    </div>
  </section>

{closer("Ready when <em>you</em> are.")}'''
    url = f"{SITE}blog/{slug}/"
    write_nested(f"blog/{slug}", f"{title} · GLPX Studio", desc, body,
                 '<meta property="og:type" content="article">\n' + hreflang(slug) + article_ld(title, date, desc, url))
    if es:
        f = ROOT / "blog" / slug / "index.html"
        f.write_text(f.read_text().replace('<html lang="en">', '<html lang="es">', 1))
    index_rows.append(f'''      <a class="post-row" href="blog/{slug}/">
        <span class="kicker">{date}</span>
        <h3>{title}</h3>
        <p>{excerpt(md, 30)}</p>
      </a>''')

blog_index = f'''  <section class="page-hero post-hero">
    <div class="wrap">
      <div class="hero-copy">
        <p class="eyebrow">The GLPX journal</p>
        <h1>Notes from <em>behind the camera.</em></h1>
        <p class="lede">Guides on hiring a photographer in Orlando, getting ready for a shoot, and making your photos work for your brand.</p>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap post-list">
{chr(10).join(index_rows)}
    </div>
  </section>

{closer("Have a shoot <em>in mind?</em>")}'''
write_nested("blog", "Journal · Photography Guides from GLPX Studio, Orlando",
             "Photography guides from GLPX Studio in Orlando: choosing a photographer, preparing for a shoot, branding photos, headshots and model digitals.",
             blog_index)

# ------------------------------------------------------------------ legal
for slug, label in [("terms-and-conditions", "Terms &amp; conditions"), ("privacy-policy", "Privacy policy")]:
    title, date, md = read(slug)
    body = f'''  <section class="page-hero post-hero">
    <div class="wrap"><div class="hero-copy">
      <p class="eyebrow">Legal · Last updated {date}</p>
      <h1>{label}</h1>
    </div></div>
  </section>
  <section class="section">
    <div class="wrap"><article class="post post--legal">
{to_html(md)}
    </article></div>
  </section>'''
    write_nested(slug, f"{title} · GLPX Studio", f"{H.unescape(label)} for GLPX Studio photography services in Orlando, FL.", body)

# ------------------------------------------------------------------ redirects from old Pixpa addresses
REDIRECTS = {
    "headshot": "headshots.html",
    "about-us": "about.html",
    "contact-us": "contact.html",
    "services": "index.html",
    "fashion-editorial": "editorial.html",
    "proofing": "client-gallery.html",
    "thank-you-page": "contact.html",
    "easter-photos": "branding.html",
    "home": "index.html",
    "homepage": "index.html",
    "newsletter": "index.html",
}
# Old Pixpa comment pages for each blog post (Search Console shows these as 404).
# Only the posts carried over from Pixpa had one, so new posts are skipped.
PIXPA_POSTS = [s for s in POSTS if s not in {
    "ai-headshots-vs-photographer-orlando", "headshots-con-ia-o-fotografo", "how-to-look-natural-in-photos", "como-salir-natural-en-las-fotos", "website-photos-small-business", "fotos-para-pagina-web-negocio",
    "realtor-headshots-branding-orlando", "team-headshots-orlando-how-it-works",
    "album-cover-photography-orlando", "social-video-orlando-brands",
    "how-often-update-brand-photos", "linkedin-headshots-orlando", "foto-perfil-linkedin", "fotos-corporativas-equipo-orlando", "fotos-para-realtors-orlando", "music-release-content-plan", "contenido-lanzamiento-musical", "sesion-estudio-o-exteriores", "product-photography-small-business-orlando", "holiday-party-photography-orlando", "prepare-for-branding-photoshoot", "branding-photography-cost-orlando", "conference-photography-orlando", "fotografia-conferencias-orlando"}]
for s in PIXPA_POSTS:
    REDIRECTS[f"blog-post-comments/{s}"] = f"blog/{s}/"
for old, new in REDIRECTS.items():
    target = SITE + ("" if new == "index.html" else new)
    up = "../" * (old.count("/") + 1)
    d = ROOT / old
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>Moved · GLPX Studio</title>
<link rel="canonical" href="{target}">
<meta name="robots" content="noindex, follow">
<meta http-equiv="refresh" content="0; url={up}{new}">
<script>location.replace("{up}{new}" + location.hash)</script>
</head><body><p>This page moved to <a href="{up}{new}">{target}</a>.</p></body></html>
''')

# ------------------------------------------------------------------ sitemap additions
sm = (ROOT / "sitemap.xml").read_text()
extra = [f"blog/{s}/" for s in POSTS] + ["blog/", "terms-and-conditions/", "privacy-policy/"]
add = "".join(f"  <url><loc>{SITE}{u}</loc></url>\n" for u in extra if f"{SITE}{u}<" not in sm)
(ROOT / "sitemap.xml").write_text(sm.replace("</urlset>", add + "</urlset>"))
print("blog posts:", len(POSTS), "redirects:", len(REDIRECTS))
