"""Builds junctura.org into docs/. Run from the repository root: python3 site/build.py"""
import hashlib
import html
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
OUT = os.path.join(ROOT, "docs")
BASE_URL = "https://junctura.org/"
EMAIL = "contact@junctura.org"
# Stripe payment links for reader support. Empty means the buttons are not shown.
SUPPORT_ONCE = ""
SUPPORT_MONTHLY = ""
esc = html.escape

NAV = [("index", "Home"), ("services", "Services"), ("projects", "Projects"), ("about", "About"),
       ("support", "Support"), ("contact", "Contact")]

MAIL = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'

PAGES = {}

PAGES["index"] = ("Junctura", "Research, data and digital infrastructure for communities in Northeastern Pennsylvania.", f"""
<h1>Research, data and digital infrastructure for Northeastern Pennsylvania</h1>
<p class="lede">Junctura Media builds the maps, data systems and websites that local governments, nonprofits and community groups need, and runs free public projects that put the region's records and data within anyone's reach.</p>
<p><a href="services.html">See the services</a> or write to {MAIL}.</p>

<h2>Services</h2>
<ul class="services">
  <li><h3>Research support</h3><p>Custom analyses and reports on the questions in front of you, with maps and dashboards that show the answer.</p></li>
  <li><h3>Data services</h3><p>Data platforms, open data hubs and applications that keep your information organized and usable.</p></li>
  <li><h3>Digital infrastructure</h3><p>Websites, domains, content systems and news feeds, set up to be kept up by the people who use them.</p></li>
  <li><h3>Content</h3><p>Multimedia, video, curriculum, and data and mapping products for outreach and teaching.</p></li>
</ul>

<h2>Public projects</h2>
<ul class="projects">
  <li><h3><a href="https://civiccircuitry.com">Civic Circuitry</a></h3><p>Junctura's community program: participatory research and digital media made with residents.</p></li>
  <li><h3><a href="https://nepanext.com">NEPA Next</a></h3><p>A civic and policy lab for Northeastern Pennsylvania, updated every Friday. A Civic Circuitry project.</p></li>
  <li><h3><a href="https://nepadata.com">NEPA Data</a></h3><p>Open data, maps and plain readings for the region's ten counties. A NEPA Next project.</p></li>
</ul>
""")

PAGES["services"] = ("Services", "Research support, data services, digital infrastructure and content from Junctura Media.", f"""
<h1>Services</h1>
<p class="lede">Junctura works with local governments, nonprofits and community groups in Northeastern Pennsylvania and across the state.</p>
<ul class="services">
  <li><h3>Research support</h3>
    <p>Answers to specific questions, drawn from public and local data.</p>
    <ul><li>Custom data analyses</li><li>Reports on a single issue</li><li>Story maps and dashboards</li><li>Maps and map layers</li></ul></li>
  <li><h3>Data services</h3>
    <p>Systems that hold your data and make it usable by others.</p>
    <ul><li>Data platforms and services</li><li>Open data hubs</li><li>Applications</li><li>Maps and map layers</li></ul></li>
  <li><h3>Digital infrastructure</h3>
    <p>The working parts of an organization's public presence.</p>
    <ul><li>Content management systems</li><li>Website and domain management</li><li>Information and news feed portals</li><li>Integrated social media</li></ul></li>
  <li><h3>Content</h3>
    <p>Material made for outreach, teaching and public meetings.</p>
    <ul><li>Custom multimedia projects</li><li>Video</li><li>Curriculum development</li><li>Data and mapping products</li><li>Drone imagery</li></ul></li>
</ul>
<p class="write">To start a project, write to {MAIL} with what you need. Work is scoped and priced in writing before it begins.</p>
""")

PAGES["projects"] = ("Projects", "Civic Circuitry, NEPA Next and NEPA Data, the public projects of Junctura Media.", """
<h1>Projects</h1>
<p class="lede">Alongside client work, Junctura runs public projects that are free to use.</p>
<ul class="projects">
  <li><h3><a href="https://civiccircuitry.com">Civic Circuitry</a></h3><span class="site">civiccircuitry.com</span>
    <p>Junctura's community program. Civic Circuitry uses participatory action research and digital media to work with residents on the questions that shape their places, and it is the home of the projects below.</p></li>
  <li><h3><a href="https://nepanext.com">NEPA Next</a></h3><span class="site">nepanext.com</span>
    <p>A civic and policy lab for Northeastern Pennsylvania, and a Civic Circuitry project. It keeps a weekly record of the region's public decisions, a rundown of news and research, reports, and resources for policy and development. Updated every Friday.</p></li>
  <li><h3><a href="https://nepadata.com">NEPA Data</a></h3><span class="site">nepadata.com</span>
    <p>An open data hub for the ten counties of Northeastern Pennsylvania, and a NEPA Next project: maps, tables and plain readings, with every figure naming its source.</p></li>
</ul>
<p>Earlier projects, now closed, are described on the <a href="about.html#earlier">About</a> page.</p>
""")

PAGES["about"] = ("About", "Junctura Media, a Pennsylvania business in Wilkes-Barre, and its earlier projects.", """
<h1>About</h1>
<p class="lede">Junctura Media is a Pennsylvania business in Wilkes-Barre, owned and run by Frank Sindaco.</p>
<p>It was registered in 2023 as Commonwealth Digital Media and took the name Junctura Media in 2024. The work has stayed the same: research, data and digital tools for communities, with public projects that anyone can use.</p>

<h2 id="earlier">Earlier projects</h2>
<p>These projects are closed. Their materials are kept in Junctura's archive.</p>
<ul class="archive">
  <li><h3>Community Data PA</h3>
    <p>Data systems, apps and maps for communities and organizations across Pennsylvania, built on ArcGIS Online. It produced a statewide set of community indicators, a vulnerability map, and a custom boundary structure for joining census data with data that communities collect themselves. The project hub is still online as an archive: <a href="https://community-data-pa-communitydata.hub.arcgis.com/">Community Data PA hub</a>.</p></li>
  <li><h3>Pennsylvania COVID-19 information hub</h3><span class="when">2020</span>
    <p>In the first months of the pandemic, the hub gathered county case counts, state guidance and a statewide list of resources, and shared them through a public discussion group.</p></li>
  <li><h3>People's Census</h3><span class="when">from 2017</span>
    <p>A design for community data: a geodatabase that nests census figures and community collected information in one boundary structure, so that places can be described in their own terms and compared across lines that usually keep data apart.</p></li>
  <li><h3>Powering Forward Listening Project</h3><span class="when">2023</span>
    <p>Small group conversations with Northeastern Pennsylvania residents about the shifts in the fossil fuel system and its workforce: the hopes, fears, opportunities and barriers people saw, and their visions for the future. Run with Cortico and Deloitte, using conversation tools from the MIT Center for Constructive Communication. Participants received a gift card for their time.</p></li>
</ul>
""")


def support_buttons():
    if not SUPPORT_ONCE:
        return '<p class="muted">Payment links will appear here shortly.</p>'
    b = f'<a class="btn" href="{esc(SUPPORT_ONCE)}">Support once</a>'
    if SUPPORT_MONTHLY:
        b += f' <a class="btn alt" href="{esc(SUPPORT_MONTHLY)}">Support monthly</a>'
    return '<div class="btns">' + b + "</div>"


PAGES["support"] = ("Support and policies", "How reader support works, and Junctura's refund, cancellation and privacy policies.", f"""
<h1>Support and policies</h1>
<p class="lede">NEPA Next, NEPA Data and Civic Circuitry are free. Readers who find them useful can support them with a one time or monthly payment.</p>
{support_buttons()}

<h2>About support payments</h2>
<dl class="policy">
  <dt>Who receives them</dt>
  <dd>Support payments go to Junctura Media, a Pennsylvania business. They are not donations to a charity and are not tax deductible.</dd>
  <dt>Payment processing</dt>
  <dd>Payments are processed by Stripe. Junctura never sees or stores card numbers.</dd>
  <dt>Refunds</dt>
  <dd>Support payments are not refunded. A payment made in error, such as a duplicate charge, is returned in full; write to {MAIL}.</dd>
  <dt>Monthly support</dt>
  <dd>Cancel at any time by writing to {MAIL}. No further payments are taken after cancellation.</dd>
  <dt>Client services</dt>
  <dd>Work for clients is scoped and priced in writing before it begins, and any refund follows that written agreement.</dd>
</dl>

<h2 id="privacy">Privacy</h2>
<dl class="policy">
  <dt>This site</dt>
  <dd>The site sets no cookies and runs no analytics or tracking.</dd>
  <dt>Email</dt>
  <dd>Messages sent to {MAIL} are used only to answer them and to send receipts. They are not shared or sold.</dd>
  <dt>Payments</dt>
  <dd>Stripe handles card details under its own privacy policy. Junctura receives the name, email address and amount of each payment.</dd>
</dl>
<p>Questions about any of this go to {MAIL}.</p>
""")

PAGES["contact"] = ("Contact", "How to reach Junctura Media.", f"""
<h1>Contact</h1>
<p class="lede">Write to {MAIL}.</p>
<p>For a project, say what you need, who it is for and when you need it. For anything about a support payment, include the date and amount.</p>
<p>Junctura Media<br>Wilkes-Barre, Pennsylvania</p>
""")

PAGES["404"] = ("Not found", "Page not found.", """
<h1>Not found</h1>
<p>That page is not here. Try the <a href="/index.html">home page</a>.</p>
""")

# --- checks -----------------------------------------------------------------
INTERNAL = ["coded values", "cv os", "cvos", "eeg", "reciprocal governance", "claim register", "fable", "juxtapositive",
            "epcamr", "the book", "framework"]
BANNED = ["tapestry", "testament", "delve", "underscore", "navigating", "not just", "multifaceted", "foster",
          "seamless", "pivotal", "crucial", "moreover"]


def visible(page_html):
    return re.sub(r"<[^>]+>", " ", page_html)


def check(pages):
    problems = []
    for u in (SUPPORT_ONCE, SUPPORT_MONTHLY):
        if u and not u.startswith("https://buy.stripe.com/"):
            problems.append("support link is not a Stripe payment link: " + u)
    if SUPPORT_MONTHLY and not SUPPORT_ONCE:
        problems.append("a monthly support link needs a one time link too")
    for name, text in pages.items():
        if any(ord(c) > 127 for c in text):
            problems.append(name + ": a character outside ASCII")
        words = visible(text).lower()
        for t in INTERNAL:
            if re.search(r"\b" + re.escape(t) + r"\b", words):
                problems.append(name + ": internal term " + t)
        for t in BANNED:
            if t in words:
                problems.append(name + ": banned word " + t)
        for m in re.finditer(r"\S*-\S*", visible(text)):
            tok = m.group(0)
            if not re.fullmatch(r"[\w.:/@-]*(COVID-19|Wilkes-Barre|hub\.arcgis\.com|community-data-pa)[\w.:/@,-]*", tok):
                problems.append(name + ": a dash in " + tok)
    return problems


def page(slug, title, desc, body, css_ver):
    nav = "".join(f'<a href="{s}.html"{" aria-current=\"page\"" if s == slug else ""}>{esc(n)}</a>' for s, n in NAV)
    full = title if slug == "index" else title + " | Junctura Media"
    canonical = BASE_URL + ("" if slug == "index" else slug + ".html")
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:site_name" content="Junctura Media">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<link rel="preload" href="fonts/public-sans-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="icon" href="brand/junctura_favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="style.css?v={css_ver}">
</head>
<body>
<a class="skip" href="#main">Skip to the content</a>
<div class="wrap">
<header class="mast">
  <a class="brand" href="index.html"><picture><source srcset="brand/junctura_horizontal_color_dark.svg" media="(prefers-color-scheme: dark)"><img src="brand/junctura_horizontal_color_light.svg" alt="Junctura Media, home" width="167" height="40"></picture></a>
  <nav aria-label="Site">{nav}</nav>
</header>
<main id="main">{body}</main>
<footer class="foot">
  <p>Junctura Media, a Pennsylvania business in Wilkes-Barre. {MAIL}</p>
  <p><a href="support.html">Support and policies</a>. <a href="support.html#privacy">Privacy</a>.</p>
</footer>
</div>
</body>
</html>
"""


def main():
    css = open(os.path.join(SITE, "style.css"), "rb").read()
    ver = hashlib.sha256(css).hexdigest()[:10]
    built = {}
    for s, (t, d, b) in PAGES.items():
        h = page(s, t, d, b, ver)
        head, sep, rest = h.partition("<body>")
        built[s] = head + sep + rest.replace("Wilkes-Barre", '<span class="nw">Wilkes-Barre</span>')
    problems = check(built)
    if any(c > 127 for c in css):
        problems.append("style.css: a character outside ASCII")
    if problems:
        print("Build stopped, nothing written:")
        for p in problems:
            print("  " + p)
        sys.exit(1)
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, "fonts"))
    for s, h in built.items():
        open(os.path.join(OUT, s + ".html"), "w", encoding="utf-8", newline="\n").write(h)
    shutil.copy(os.path.join(SITE, "style.css"), OUT)
    for f in os.listdir(os.path.join(SITE, "fonts")):
        shutil.copy(os.path.join(SITE, "fonts", f), os.path.join(OUT, "fonts", f))
    shutil.copytree(os.path.join(SITE, "brand"), os.path.join(OUT, "brand"))
    open(os.path.join(OUT, "CNAME"), "w").write("junctura.org")
    open(os.path.join(OUT, ".nojekyll"), "w").write("")
    open(os.path.join(OUT, "robots.txt"), "w").write("User-agent: *\nAllow: /\n")
    urls = "".join(f"<url><loc>{BASE_URL}{'' if s == 'index' else s + '.html'}</loc></url>" for s in PAGES if s != "404")
    open(os.path.join(OUT, "sitemap.xml"), "w").write(
        '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + urls + "</urlset>\n")
    print("built", len(built), "pages into docs/; checks clean")


if __name__ == "__main__":
    main()
