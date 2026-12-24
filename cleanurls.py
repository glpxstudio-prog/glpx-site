"""Last step of areas.py: Cloudflare Pages serves /page, not /page.html.
Rewrites every internal link, canonical, og:url, schema @id and sitemap entry to the clean form,
so a rebuild matches the live site instead of pointing Google at redirects."""
import re, pathlib

ROOT = pathlib.Path(__file__).parent
SKIP = {"index-v1.html", "index-v2.html", "artifact-v2.html", "artifact-index.html"}
DIRS = (".git", ".venv", "_guide_src", "_blog_src")
HOST = r"https://www\.glpxstudio\.com/"


def clean(text):
    text = re.sub(r'((?:href="|content="|url=|"|<loc>|\()' + HOST + r'(?:[\w./-]*?/)?)index\.html(?=["#?<)])', r"\1", text)
    text = re.sub(r'(' + HOST + r'[\w./-]+?)\.html(?=["#?<)\s])', r"\1", text)
    text = re.sub(r'href="/?index\.html(?=["#?])', 'href="/', text)
    text = re.sub(r'href="(?!https?:|mailto:|tel:|sms:)([\w./-]*/)index\.html(?=["#?])', r'href="\1', text)
    text = re.sub(r'href="(?!https?:|mailto:|tel:|sms:)([\w./-]+?)\.html(?=["#?])', r'href="\1', text)
    # links written with single quotes (FAQ answers) and the old-address redirect stubs
    text = re.sub(r"href='/?index\.html(?=['#?])", "href='/", text)
    text = re.sub(r"href='(?!https?:|mailto:|tel:|sms:)([\w./-]+?)\.html(?=['#?])", r"href='\1", text)
    text = re.sub(r'((?:url=|location\.replace\(")(?:\.\./)+)index\.html(?=")', r"\1", text)
    text = re.sub(r'((?:url=|location\.replace\(")(?:\.\./)+[\w./-]+?)\.html(?=")', r"\1", text)
    return text


for p in [*ROOT.rglob("*.html"), ROOT / "sitemap.xml"]:
    if p.name in SKIP or any(d in p.relative_to(ROOT).parts for d in DIRS):
        continue
    old = p.read_text()
    new = clean(old)
    if new != old:
        p.write_text(new)
print("clean URLs done")
