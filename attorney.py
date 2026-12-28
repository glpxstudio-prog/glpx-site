"""Attorney headshots page: attorney-headshots-orlando.html
Search Console (Sep 28 to Dec 26 2026) showed 338 US impressions for attorney headshot searches and no page for them.
Runs from areas.py after services2.py and before finish.py. Adds the sitemap entry and the links in from related pages.
Photos: Tesoro Law session, plus four portraits of two people Gerson supplied for this page. Captions say the firm, not a job title, because not everyone pictured is an attorney."""
import json
from build import page, frame, sheet, faq, closer, reviews_section, BOOK, ROOT

SITE = "https://www.glpxstudio.com/"
FNAME = "attorney-headshots-orlando.html"

firm_frames = [
    frame("law-firm-headshot-6.jpg", "Law firm headshot of a woman in a blush blazer on a charcoal backdrop", "Tesoro Law", "01", pick=True),
    frame("law-firm-headshot-3.jpg", "Law firm headshot of a man in a light grey blazer and black shirt", "Tesoro Law", "02"),
    frame("law-firm-headshot-5.jpg", "Law firm headshot of a smiling woman in a black dress with arms crossed", "Tesoro Law", "03"),
    frame("law-firm-headshot-2.jpg", "Law firm headshot of a smiling woman in a navy plaid jacket", "Tesoro Law", "04"),
    frame("law-firm-headshot-4.jpg", "Law firm headshot of a smiling woman in a white shirt and pearls", "Tesoro Law", "05"),
    frame("law-firm-headshot-1.jpg", "Law firm headshot of a woman in a blue striped shirt", "Tesoro Law", "06"),
]

pair_frames = [
    frame("attorney-headshot-man.jpg", "Headshot of a bearded man in a grey plaid suit and burgundy tie on a grey backdrop", "Solo", "01"),
    frame("attorney-headshot-woman.jpg", "Headshot of a smiling woman with long dark hair in a navy suit on a grey backdrop", "Solo", "02"),
    frame("attorney-headshot-together.jpg", "Man and woman in navy suits photographed side by side on a grey backdrop", "Together", "03", cls="frame--wide"),
]

body = f'''  <section class="page-hero page-hero--ink">
    <div class="wrap">
      <div class="hero-copy">
        <p class="eyebrow">Attorney &amp; law firm headshots · Orlando, FL</p>
        <h1>Attorney headshots that look like <em>someone you'd hire.</em></h1>
        <p class="lede">Headshots for Orlando attorneys, solo or the whole firm. In an Orlando studio or at your office. I coach you through every frame, so you look confident and approachable, not like a passport photo.</p>
        <div class="hero-actions">
          <a class="btn btn--red" href="{BOOK}" target="_blank" rel="noopener">Get a quote</a>
          <a class="btn btn--ghost" href="#firm">See a law firm set</a>
        </div>
      </div>
      <figure class="print">
        <img src="assets/img/hs-tesoro.jpg" alt="Attorney headshot in a black blazer on a charcoal backdrop" style="object-position:50% 30%">
        <figcaption><span>Headshot · Tesoro Law</span><span>Fr. 01</span></figcaption>
      </figure>
    </div>
  </section>

  <div class="credits"><div class="wrap">
    <span><b>Solo</b> attorneys</span><span>Partners &amp; <b>associates</b></span><span><b>Paralegals</b> &amp; staff</span><span>Whole <b>firms</b></span>
  </div></div>

  <section class="section dark" id="firm">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">One firm, one look</p>
        <h2>Six people. Same backdrop. One team.</h2>
        <p>The Tesoro Law team, all on the same charcoal backdrop with the same light. Everyone still looks like themselves, and the team page looks like one firm.</p>
      </div>
      {sheet(firm_frames, ["GLPX STUDIO", "TESORO LAW", "▸ ORLANDO"], "sheet--3")}
    </div>
  </section>

  <section class="section cream">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">Solo and together</p>
        <h2>One for each bio. One for the homepage.</h2>
        <p>Everyone gets their own headshot. Then we take a few side by side, so your website has a photo that says you work as a team.</p>
      </div>
      {sheet(pair_frames, ["GLPX STUDIO", "SOLO + TOGETHER", "▸ ORLANDO"])}
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <div class="section-head"><p class="eyebrow">Where your headshot works</p><h2>They look you up before they call.</h2></div>
      <div class="steps">
        <div class="step"><h3>Your firm bio</h3><p>The page people check right before they pick up the phone. Yours should match everyone else's on the team page.</p></div>
        <div class="step"><h3>LinkedIn</h3><p>Referrals start with other professionals. Cropped to read clearly in that tiny circle.</p></div>
        <div class="step"><h3>Legal directories</h3><p>The same current photo on every profile, instead of a different decade on each one.</p></div>
        <div class="step"><h3>Press &amp; speaking</h3><p>A print-ready file on hand for when someone asks for a photo by end of day.</p></div>
      </div>
    </div>
  </section>

  <section class="section dark">
    <div class="wrap split">
      <div>
        <p class="eyebrow">Solo or whole firm</p>
        <h2>A studio session, or I come to you.</h2>
        <p>Just you? We book a session in an Orlando studio and take the time to find your best angle and expression.</p>
        <p>The whole firm? I bring the lights and backdrop to your conference room. People step in for a few minutes each, then go back to work. When you hire someone new, I match their headshot to the rest.</p>
        <p>We can also go past the headshot. A wider portrait like this one gives your website a photo with some room to breathe. For more than that, see <a href="branding.html" style="color:var(--red)">branding photography</a>.</p>
        <div><a class="btn btn--red" href="{BOOK}" target="_blank" rel="noopener">Plan it on a quick call</a></div>
      </div>
      <figure class="print">
        <img src="assets/img/attorney-portrait-together.jpg" alt="Full-length portrait of a man in a grey plaid jacket and a woman in a black blazer dress on a warm, styled studio set">
        <figcaption><span>Portrait · Studio set</span><span>Fr. 04</span></figcaption>
      </figure>
    </div>
  </section>

  <section class="section cream">
    <div class="wrap split">
      <div>
        <p class="eyebrow">What to wear</p>
        <h2>Dress for the first meeting.</h2>
        <ul class="ticks">
          <li><span>A blazer or suit that fits your shoulders</span><span>Yes</span></li>
          <li><span>Solid navy, charcoal or black</span><span>Yes</span></li>
          <li><span>A second jacket or shirt</span><span>Bring it</span></li>
          <li><span>Thin stripes and tiny checks</span><span>Careful</span></li>
          <li><span>Hair and makeup</span><span>Add-on</span></li>
        </ul>
        <p>More in the guide on <a href="blog/what-to-wear-for-headshots-orlando/">what to wear for headshots</a>.</p>
      </div>
      <div>
        <p class="eyebrow">Pricing</p>
        <h2>Quoted for your firm.</h2>
        <p>It depends on how many people, how many looks, and whether we shoot at your office or in a studio. Tell me on a quick call and I'll send a quote within 24 hours.</p>
        <div><a class="btn btn--red" href="{BOOK}" target="_blank" rel="noopener">Get a quote</a></div>
      </div>
    </div>
  </section>

{reviews_section(["ashana", "melany"], "Clients on their headshots.")}
  <section class="section">
    <div class="wrap">
      <div class="section-head"><p class="eyebrow">Questions</p><h2>Attorney headshot FAQ.</h2></div>
      {faq([
        ("How much do attorney headshots cost in Orlando?", "At GLPX Studio, attorney headshots are quoted by the number of people and looks, and by whether we shoot at your office or in a studio. You get a quote within 24 hours of a quick call."),
        ("Can you photograph our attorneys at the office?", "Yes. I bring lights and a backdrop and set up in a conference room or a quiet corner, in Downtown Orlando, Winter Park, Lake Nona and nearby. Each person only steps away for a few minutes."),
        ("Can you match the headshots already on our website?", "Usually very close. Send me a link to your team page before the shoot and I'll plan the backdrop, light and crop around it. If the old set is too mixed to match, I'll tell you."),
        ("What should an attorney wear for a headshot?", "A blazer or suit that fits well, in a solid color like navy, charcoal or black. Bring a second option. Skip thin stripes and tiny checks, which can shimmer on screens."),
        ("I hate having my photo taken. Can you work with that?", "Yes. Most people walk in saying that. I guide your posture, your hands and your expression the whole time, so you never have to guess."),
        ("Can the session be in Spanish?", "Yes. Sessions run in English or Spanish, which helps when your team is bilingual too."),
      ])}
    </div>
  </section>

{closer("Look like the one <em>they call.</em>", "Headshots for one attorney or the whole firm. Quoted within 24 hours.")}'''

service = '<script type="application/ld+json">' + json.dumps({
    "@context": "https://schema.org", "@type": "Service", "name": "Attorney and law firm headshots",
    "serviceType": "Attorney headshot photography", "url": SITE + FNAME, "provider": {"@id": SITE + "#business"},
    "areaServed": {"@type": "City", "name": "Orlando"},
    "audience": {"@type": "Audience", "audienceType": "Attorneys and law firms"},
}, ensure_ascii=False) + "</script>\n"

# desktop: the wide photo takes its height from the two solo headshots, so the row lines up
style = ("<style>@media (min-width:761px){.frame--wide{grid-template-rows:1fr auto}"
         ".frame--wide img{position:absolute;inset:0;height:100%;aspect-ratio:auto;object-position:50% 20%}}</style>\n")

page(FNAME, "Attorney Headshots in Orlando, FL · GLPX Studio",
     "Attorney and law firm headshots in Orlando. Solo or the whole firm, in a studio or at your office, with coaching and one matching look. Custom quotes.",
     body, service + style)

# ------------------------------------------------------------------ links in from related pages
LINKS = [
    ("headshots.html", "for actors, lawyers, doctors,", f'for actors, <a href="{FNAME}">lawyers</a>, doctors,'),
    ("headshots.html", "See <a href='corporate-headshots-orlando.html'>corporate team headshots</a>.",
     f"See <a href='corporate-headshots-orlando.html'>corporate team headshots</a> or <a href='{FNAME}'>attorney headshots</a>."),
    ("corporate-headshots-orlando.html", "<span>Law &amp; <b>finance</b></span>", f'<span><a href="{FNAME}">Law</a> &amp; <b>finance</b></span>'),
    ("headshots-downtown-orlando.html", "On site headshots for downtown law firms,", f'On site headshots for downtown <a href="{FNAME}">law firms</a>,'),
]
for f, old, new in LINKS:
    p = ROOT / f
    head, main, rest = p.read_text().partition("<main>")
    if old not in rest:
        raise SystemExit(f"attorney.py: text to link not found in {f}: {old}")
    p.write_text(head + main + rest.replace(old, new, 1))

sm = (ROOT / "sitemap.xml").read_text()
if f"{SITE}{FNAME}<" not in sm:
    (ROOT / "sitemap.xml").write_text(sm.replace("</urlset>", f"  <url><loc>{SITE}{FNAME}</loc></url>\n</urlset>"))
print("attorney page:", FNAME)
