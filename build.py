#!/usr/bin/env python3
# Copyright (c) 2026 Martial Systems LLC. All rights reserved.
"""Write the static demo site for Hollis Creek Eye Care, a fictional optometry practice."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "scripts"))
import intake_spec  # noqa: E402
ORIGIN = "https://martialsystems.github.io/optometrist-demo"
PHONE = "(463) 555-0148"
TEL = "+14635550148"
ADDR = "18 Lantern Street"
CITY = "Hollis Creek, IN 46000"

HOURS = [
    ("1", "Monday", "8:30 AM – 5:30 PM"),
    ("2", "Tuesday", "8:30 AM – 7:00 PM"),
    ("3", "Wednesday", "8:30 AM – 5:30 PM"),
    ("4", "Thursday", "8:30 AM – 7:00 PM"),
    ("5", "Friday", "8:30 AM – 3:00 PM"),
    ("6", "Saturday", "8:30 AM – 12:00 PM"),
    ("0", "Sunday", "Closed"),
]


def href(current: str, page: str, anchor: str) -> str:
    if current == page:
        return f"#{anchor}"
    filename = "index.html" if page == "index" else f"{page}.html"
    return f"{filename}#{anchor}"


REVIEWS = [
    ("Sample", "Priya N.", "They told me which part of the visit was my vision plan and which part was medical insurance before I ordered contacts. No surprises on the bill."),
    ("Sample", "Owen H.", "Seen the same day for a red, painful eye. They also told me plainly when a red eye should go to the emergency room instead."),
    ("Sample", "Helen C.", "The optician looked at the glasses I walked in with before suggesting a different frame size. The new pair doesn't slide down my nose."),
    ("Sample", "Marcus H.", "Saturday morning was the only time I could bring my son. The visit started on time and the doctor talked to him, not just to me."),
    ("Sample", "Renee L.", "Dr. Ellison explained my eye pressure numbers and what we're watching for. I left knowing when to come back and why."),
    ("Sample", "Tom B.", "My first contact lens fitting. They had me put the lenses in and take them out until I could do it without help."),
]

POSTS = [
    ("exam-check", "what-we-check-in-a-comprehensive-eye-exam", "What we check in a comprehensive eye exam", "12 Oct 2026 · About a 4 minute read", "phoropter", [400, 640, 960], 960, 720, "A phoropter, the instrument used to measure a glasses prescription, mounted in an exam room."),
    ("stale-prescription", "when-a-glasses-prescription-goes-stale", "When a glasses prescription goes stale", "3 Jun 2026 · About a 3 minute read", "readers", [560, 960], 960, 540, "A pair of orange reading glasses on a wooden table."),
    ("comfortable-frames", "frames-that-stay-comfortable", "Frames that stay comfortable", "18 Mar 2026 · About a 3 minute read", "woodframes", [400, 640, 960], 960, 720, "Several eyeglass frames laid out on a wooden surface."),
]

POST_EX = {'exam-check': 'The glasses are the last step. The doctor measures how each eye sees on its own, how the two work together, and checks the health of the eye.', 'stale-prescription': 'Squinting at road signs, taking your glasses off to read a phone, or headaches after desk work are reasons to be measured again.', 'comfortable-frames': "A frame that feels light in the hand can still hurt at 4 p.m. Usually it's the bridge, the temples, or lenses heavier than the frame was built for."}



def hours_table() -> str:
    rows = "\n".join(
        f'<tr data-day="{n}"><th scope="row">{day}</th><td>{span}</td></tr>'
        for n, day, span in HOURS
    )
    return f'<table class="hours"><caption>Office hours</caption>{rows}</table>'


def status_badge(el_id: str = "open-status") -> str:
    """Open/closed line. site.js fills in the text from data-hours."""
    return (
        f'<p class="status" id="{el_id}" data-tz="America/Chicago" '
        'data-hours="0:closed,1:0830-1730,2:0830-1900,3:0830-1730,4:0830-1900,5:0830-1500,6:0830-1200">'
        '<span class="dot" aria-hidden="true"></span><b>Open Monday to Saturday, closed Sundays</b></p>'
    )


def picture(name: str, widths: list[int], w: int, h: int, alt: str, priority: bool = False, sizes: str | None = None, eager: bool = False) -> str:
    avif = ", ".join(f"img/{name}-{x}.avif {x}w" for x in widths)
    webp = ", ".join(f"img/{name}-{x}.webp {x}w" for x in widths)
    extra = ' fetchpriority="high"' if priority else (' loading="eager" decoding="async"' if eager else ' loading="lazy" decoding="async"')
    sizes = sizes or "(min-width:1000px) 600px, calc(100vw - 2rem)"
    return (
        f'<picture><source type="image/avif" srcset="{avif}" sizes="{sizes}">'
        f'<source type="image/webp" srcset="{webp}" sizes="{sizes}">'
        f'<img src="img/{name}-{widths[-1]}.webp" width="{w}" height="{h}" alt="{alt}"{extra}></picture>'
    )


def split_head(kicker: str, heading_id: str, heading: str, intro: str = "", level: str = "h2") -> str:
    intro_html = f'<p class="split-head__intro">{intro}</p>' if intro else ""
    # id lives on the block so a hash jump lands the kicker, not the heading under it.
    return (
        f'<div class="split-head" data-split-head id="{heading_id}"><div class="split-head__title"><p class="kicker">{kicker}</p>'
        f'<{level}>{heading}</{level}></div>{intro_html}</div>'
    )


def carousel(label: str, slides: list[str], auto: bool = False, single: bool = False) -> str:
    items = "".join(f'<div class="slide" role="group" aria-roledescription="slide" aria-label="{i + 1} of {len(slides)}">{s}</div>' for i, s in enumerate(slides))
    cls = "carousel single" if single else "carousel"
    return (
        f'<div class="{cls}" role="region" aria-roledescription="carousel" aria-label="{label}"{" data-auto" if auto else ""}>'
        f'<div class="track" tabindex="0" data-layout-ignore>{items}</div>'
        '<div class="car-nav"><button type="button" class="car-btn" data-dir="-1" aria-label="Previous">'
        '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button>'
        '<button type="button" class="car-btn" data-dir="1" aria-label="Next">'
        '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button></div></div>'
    )


def review_card(src: str, name: str, text: str, h: str = "h3") -> str:
    return f'<article class="review"><span class="source">{src}</span><{h}>{name}</{h}><p>{text}</p></article>'


def review_carousel() -> str:
    return carousel("Patient reviews", [review_card(*r) for r in REVIEWS], auto=True)


def post_card(page, anchor, title, meta, img, widths, w, h, alt) -> str:
    return (
        f'<article class="post-card">{picture(img, widths, w, h, alt, sizes="(min-width:1000px) 640px, 90vw")}'
        f'<div class="pc-b"><p class="pc-d">{meta}</p><h3 class="pc-t"><a href="{page}.html#{anchor}">{title}</a></h3>'
        f'<p class="pc-x">{POST_EX[page]}</p><span class="pc-more" aria-hidden="true">Read the post →</span></div></article>'
    )


def post_carousel() -> str:
    return carousel("Blog posts", [post_card(*p) for p in POSTS], single=True)


MARK = ('<svg class="brand__mark" viewBox="0 0 48 48" width="48" height="48" aria-hidden="true" focusable="false">'
        '<rect width="48" height="48" rx="12" fill="#1f4e79"/>'
        '<path d="M7 24c4.5-7 10.2-10.5 17-10.5S36.5 17 41 24c-4.5 7-10.2 10.5-17 10.5S11.5 31 7 24z" fill="none" stroke="#fff" stroke-width="2.6"/>'
        '<circle cx="24" cy="24" r="6.2" fill="#f2b84b"/><circle cx="24" cy="24" r="2.6" fill="#1f4e79"/></svg>')


NAV = [
    ("Services", "services", "services"),
    ("Our team", "team", "our-team"),
    ("Insurance", "insurance", "insurance"),
    ("FAQ", "faq", "faq"),
    ("Reviews", "reviews", "reviews"),
    ("Blog", "blog", "blog"),
    ("Gallery", "gallery", "gallery"),
]


def nav(current: str) -> str:
    more = NAV + [
        ("Contact", "contact", "contact"),
        ("New patient forms", "health-history", "new-patient-forms"),
        ("Request an appointment", "appointment", "request-an-appointment"),
    ]
    def link(label, p, a):
        cur = ' aria-current="page"' if p == current and p != "index" else ""
        return f'<a href="{href(current, p, a)}"{cur}>{label}</a>'
    desk = "\n".join(link(*i) for i in NAV)
    mob = "\n".join(link(*i) for i in more)
    phone_svg = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg>'
    return f'''<header class="site-nav" data-nav><div class="container">
<a class="brand" href="{href(current, "index", "top")}">{MARK}<span class="brand__name"><b>Hollis Creek</b><small>Eye Care · Optometry</small></span></a>
<nav class="site-nav__links" aria-label="Main">{desk}</nav>
<a class="hcall" href="tel:{TEL}">{PHONE}</a>
<a class="hcall-icon" href="tel:{TEL}" aria-label="Call {PHONE}">{phone_svg}</a>
<a class="button button--sm hreq" href="{href(current, "appointment", "request-an-appointment")}">Request an appointment</a>
<details class="menu"><summary data-menu>Menu</summary><nav class="drop" aria-label="Menu">{mob}</nav></details>
</div></header>'''


def footer(current: str) -> str:
    def a(label, page, anchor):
        return f'<li><a href="{href(current, page, anchor)}">{label}</a></li>'

    return f'''<footer class="site-footer"><div class="container">
<div class="cols">
<div class="foot-id"><a class="brand-link foot-brand" href="{href(current, "index", "top")}">{MARK}<span class="foot-name">Hollis Creek Eye Care</span></a>
<p>Eye exams, glasses, and contacts for the whole family.</p></div>
<div><h2>The office</h2>
<p>{ADDR}<br>{CITY}</p>
<p><a href="tel:{TEL}">{PHONE}</a></p></div>
<div><h2>Patients</h2><ul>
{a("New patient forms", "health-history", "new-patient-forms")}
{a("Contact", "contact", "contact")}
{a("Accessibility", "accessibility", "accessibility")}
{a("Notice of privacy practices", "privacy", "notice-of-privacy-practices")}
{a("Photo credits", "gallery", "photo-credits")}
</ul></div>
</div>
<div class="fine"><p>Hollis Creek Eye Care is a fictional practice. Its doctors, address, phone number, and reviews are made up, and nothing on this site is medical advice. Photos are real, from Wikimedia Commons, and listed under <a href="{href(current, "gallery", "photo-credits")}">Photo credits</a>. Demo site by <a href="https://martialwebstudios.com/">Martial Web Studios</a>.</p></div>
</div></footer>'''


def mws_dock(current: str) -> str:
    """Martial Web Studios contact dock. Call and Request live in the header and hero,
    so the dock only carries Visit and Chat. Chat is filled in by chat-widget.js."""
    visit = "#visit" if current == "index" else href(current, "contact", "visit")
    pin_svg = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 21s-6-5.2-6-10a6 6 0 1 1 12 0c0 4.8-6 10-6 10z"/><circle cx="12" cy="11" r="2.2"/></svg>'
    chat_svg = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 5h14a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2h-8l-5 4v-4H5a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2z"/></svg>'
    return f"""<nav class="mws-dock" aria-label="Contact options"><a class="mws-dock-i" href="{visit}">{pin_svg}<span>Visit</span></a>
<button type="button" class="mws-dock-i mws-dock-chat" hidden aria-haspopup="dialog" aria-expanded="false" aria-label="Chat with Hollis Creek Eye Care">{chat_svg}
<span>Chat</span></button></nav>"""


def layout(current: str, title: str, description: str, body: str, extra_head: str = "") -> str:
    filename = "index.html" if current == "index" else f"{current}.html"
    canonical = ORIGIN + "/" if current == "index" else f"{ORIGIN}/{filename}"
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow, noarchive">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canonical}">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<link rel="stylesheet" href="style.css">
{extra_head}</head>
<body id="top">
<a class="skip" href="#main">Skip to content</a>
<div class="site-chrome">
<div class="demo-bar" role="note"><div class="container"><span class="demo-tag">Demo</span> A fictional practice<span class="hide-sm">. The names, address, phone number, and reviews are made up</span>. Built by <a href="https://martialwebstudios.com/">Martial Web Studios</a>.</div></div>
<div class="alert" role="note"><div class="container"><strong>If this is an eye emergency, call <a href="tel:911">911</a>.</strong><span class="hide-sm"> Sudden vision loss, chemical exposure, or a penetrating injury should not wait on a web form.</span></div></div>
{nav(current)}
</div>
<main id="main">
{body}
</main>
{footer(current)}
{mws_dock(current)}
<script src="same-page.js" defer></script>
<script src="scroll-nav.js" defer></script>
<script src="site.js" defer></script>
<script src="chat-widget.js" defer data-business="Hollis Creek Eye Care" data-accent="#1f4e79" data-config="chat-config.json" data-demo="true" data-narrow="959px" data-bottom-narrow="calc(16px + env(safe-area-inset-bottom))"></script>
</body>
</html>
'''


# Photo behind the right side of each page heading, cut on a diagonal and softly blurred. Decorative only.
PAGE_ART = {
    "services": "phoropter", "our-team": "waiting", "insurance": "examroom", "faq": "examroom",
    "reviews": "waiting", "blog": "woodframes", "gallery": "trays", "contact": "waiting",
    "new-patient-forms": "examroom", "request-an-appointment": "examroom", "accessibility": "hero",
    "privacy": "hero", "notice-of-privacy-practices": "hero", "page-not-found": "hero",
    "what-we-check-in-a-comprehensive-eye-exam": "phoropter", "when-a-glasses-prescription-goes-stale": "framewall",
}


def page_h(current: str, heading_id: str, heading: str, lede: str, extra: str = "") -> str:
    crumb = '<a href="index.html">Hollis Creek Eye Care</a>'
    art_name = PAGE_ART.get(heading_id, "framewall")
    art = f'<div class="page-head__art" data-layout-ignore aria-hidden="true"><img src="img/{art_name}-960.webp" alt="" width="960" height="720" loading="eager" decoding="async"></div>'
    return f'<section class="page-head page-head--art">{art}<div class="container">{split_head(crumb, heading_id, heading, "", "h1")}{extra}</div></section>'


def portrait(name: str) -> str:
    """Initials, not photos: the people are fictional, so no face stands in for them."""
    letters = "".join(w[0] for w in name.replace("Dr. ", "").replace(", OD", "").split()[:2])
    return f'<div class="portrait mono" aria-hidden="true">{letters}</div>'


ICONS = {
    "eye": '<svg viewBox="0 0 24 24"><path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>',
    "alert": '<svg viewBox="0 0 24 24"><path d="M12 3l10 18H2L12 3z"/><path d="M12 10v5M12 18h.01"/></svg>',
    "glasses": '<svg viewBox="0 0 24 24"><circle cx="6.5" cy="14" r="3.5"/><circle cx="17.5" cy="14" r="3.5"/><path d="M10 14h4M3 14l1.5-6h2M21 14l-1.5-6h-2"/></svg>',
    "child": '<svg viewBox="0 0 24 24"><circle cx="12" cy="6" r="3"/><path d="M8 21v-6l-2-3 3-2h6l3 2-2 3v6M10 21v-4h4v4"/></svg>',
}


def svc_card(icon: str, page: str, anchor: str, title: str, text: str, tone: bool = False) -> str:
    cls = "card svc tone" if tone else "card svc"
    return f'<article class="{cls}"><span class="ico" aria-hidden="true">{ICONS[icon]}</span><h3><a href="{page}.html#{anchor}">{title}</a></h3><p>{text}</p></article>'


FAQ_BODY = '''<div class="span-4"><figure class="faq-photo">@@FIG@@
<figcaption>Photo: <a href="https://commons.wikimedia.org/wiki/File:Human_eye_iris_5.jpg" rel="noopener noreferrer">Kamil Saitov</a>, <a href="https://creativecommons.org/licenses/by/4.0/" rel="noopener noreferrer">CC BY 4.0</a>, cropped</figcaption></figure></div>
<div class="faq start-7">
<details><summary>How often should I have an eye exam?</summary><p>Adults with no new symptoms often come every one to two years. People with diabetes, glaucoma, or a changing prescription come on the schedule the doctor writes down. Children are seen before first grade, then as the school or the doctor asks.</p></details>
<details><summary>Do I have to fill out forms before my visit?</summary><p>It helps, because the exam can start on time. Both options are available: fill out the form online, or <a href="forms/new-patient-intake-form.pdf" download>download the PDF form</a> and fill it on your computer, or print it and bring it in. You can find both on the <a href="health-history.html#new-patient-forms">New patient forms</a> page.</p></details>
<details><summary>Do you take walk-ins?</summary><p>Urgent problems start with a phone call so the office can hold time. Routine exams are scheduled.</p></details>
<details><summary>Will my eyes be dilated?</summary><p>Often, yes. The doctor tells you before the drops go in. Your distance vision can stay blurry for a few hours, so you may want someone else to drive.</p></details>
<details><summary>Does insurance cover an eye exam?</summary><p>Many plans do, but coverage varies. The front desk will help check your benefits. More on the <a href="insurance.html#insurance">Insurance</a> page.</p></details>
<details><summary>Do you fit contact lenses?</summary><p>Yes. A contact lens fitting is separate from the glasses exam, and new wearers are shown how to put lenses in and take them out.</p></details>
</div>
'''


def faq_cols() -> str:
    fig = picture("iris", [400, 640, 960], 960, 720, "Close-up of a human eye showing the detail of the iris", sizes="(min-width:1300px) 400px, (min-width:900px) calc(33vw - 2rem), calc(100vw - 2rem)")
    return FAQ_BODY.replace("@@FIG@@", fig)


def faq_section() -> str:
    return '<section class="section"><div class="container grid12 faq-grid">\n<div class="faq-head" id="faq"><p class="kicker">Before your visit</p><h2>FAQ</h2></div>\n' + faq_cols() + '</div></section>'


def faq_body(current: str) -> str:
    return page_h(current, "faq", "FAQ", "") + '<section class="section"><div class="container grid12 faq-grid">\n' + faq_cols() + '</div></section>'


def index_body() -> str:
    hero = picture("hero", [640, 960, 1280, 1600], 1600, 900, "Rows of eyeglass frames on a lit display wall.", priority=True, sizes="100vw")
    gallery = [
        ("framewall", [400, 640, 960, 1200], 1200, 900, "Eyeglass frames in several colors on a display rail.", "Frames on the display rail."),
        ("trays", [400, 640, 960, 1200], 1200, 900, "Eyeglass frames sorted in display trays.", "Trays of frames to try on."),
        ("examroom", [400, 640, 960, 1200], 1200, 900, "An exam room with a slit lamp and two chairs.", "An exam room."),
    ]
    figs = "".join(f'<figure class="photo">{picture(n, ws, w, h, alt, sizes="(min-width:1000px) 400px, (min-width:700px) 50vw, " + ("calc(100vw - 2rem)" if i == 0 else "calc(50vw - 1.5rem)"))}</figure>' for i, (n, ws, w, h, alt, cap) in enumerate(gallery))
    return f'''<section class="hero" data-hero>
<div class="hero__media">{hero}</div>
<div class="container"><div class="hero__text">
<p class="kicker">Family optometry in Hollis Creek</p>
<h1 id="hollis-creek-eye-care">Hollis Creek Eye Care</h1>
<p class="lede">Eye exams, same-day care for urgent eye problems, glasses, and contacts. Evening and Saturday hours, and new patients are welcome.</p>
<div class="acts">
<a class="button" href="appointment.html#request-an-appointment">Request an appointment</a>
<a class="button button--ghost" href="tel:{TEL}">Call {PHONE}</a>
</div>
<div class="hero-meta">{status_badge()}<span>{ADDR}, Hollis Creek</span><span>First visit? Fill out the <a href="health-history.html#new-patient-forms">New patient forms</a></span></div>
</div></div>
</section>
<section class="section"><div class="container">
{split_head("What we do", "services", "Services")}
<div class="card-grid four">
{svc_card("eye", "services", "eye-exams", "Eye exams", "Your prescription and a full eye health check. Plan on about 45 minutes.")}
{svc_card("alert", "services", "emergency-care", "Emergency care", "A painful red eye, new flashes, or something stuck in the eye: call the office the same day.", tone=True)}
{svc_card("glasses", "services", "glasses-and-contacts", "Glasses and contacts", "An optical with frames for every budget, fitted by our optician.")}
{svc_card("child", "services", "childrens-eye-exams", "Children's eye exams", "Exams for kids of any age, including kids who don't know their letters yet.")}
</div>
<p class="more-line">The practice also treats <a href="services.html#eye-conditions">Eye conditions</a> and offers <a href="services.html#myopia-management">Myopia management</a> for kids.</p>
</div></section>
<section class="section section--panel"><div class="container">
{split_head("Inside the office", "gallery", "Gallery", "This is where your own photos go: the frame wall, the exam rooms, the front desk and your team. Real photos of the office help new patients feel at ease before their first visit.")}
<div class="photo-grid three">{figs}</div>
<p class="more-line">More photos in <a href="gallery.html#gallery">Gallery</a>.</p>
</div></section>
<section class="section"><div class="container">
{split_head("The people you'll see", "our-team", "Our team")}
<div class="team-row">
<article class="tm">{portrait("Mara Ellison")}<h3>Dr. Mara Ellison, OD</h3><p class="role">Optometrist</p><p>Comprehensive exams, glaucoma care, and dry eye.</p></article>
<article class="tm">{portrait("Chris Adelman")}<h3>Dr. Chris Adelman, OD</h3><p class="role">Optometrist</p><p>Contact lens fittings and myopia management for kids.</p></article>
<article class="tm">{portrait("Jules Park")}<h3>Jules Park</h3><p class="role">Optician</p><p>Frame fitting, lens orders, and adjustments.</p></article>
<article class="tm">{portrait("Dana Ruiz")}<h3>Dana Ruiz</h3><p class="role">Front desk</p><p>Scheduling, check-in, and insurance questions.</p></article>
</div>
<p class="more-line">Full bios are on <a href="team.html#our-team">Our team</a>.</p>
</div></section>
<section class="section section--tint"><div class="container">
{split_head("Sample reviews", "reviews", "Reviews")}
{review_carousel()}
<p class="more-line">Read them all on <a href="reviews.html#reviews">Reviews</a>.</p>
</div></section>
{faq_section()}
<section class="section section--panel"><div class="container">
{split_head("From the office", "blog", "Blog")}
{post_carousel()}
</div></section>
<section class="section"><div class="container">
{split_head("Find us", "visit", "Visit")}
<div class="visit grid12">
<div class="span-5 visit__info">
<div class="visit-card">{status_badge("visit-status")}
<p class="visit-card__addr">{ADDR}<br>{CITY}</p>
<div class="acts"><a class="button" href="appointment.html#request-an-appointment">Request an appointment</a><a class="button button--ghost" href="tel:{TEL}">Call {PHONE}</a></div>
</div>
<h3 class="visit__hours">Office hours</h3>{hours_table()}
</div>
<figure class="start-7 visit__map-art" aria-label="Illustrated map"><svg viewBox="0 0 480 360" role="img" aria-labelledby="hc-map-t" focusable="false"><title id="hc-map-t">Illustrated map: Hollis Creek Eye Care is on the north side of Lantern Street just east of Mill Avenue, with parking behind the building.</title><rect width="480" height="360" fill="#eef3f7"/><g fill="#e3ecd9"><rect x="24" y="88" width="152" height="84" rx="10"/><rect x="330" y="250" width="128" height="88" rx="10"/></g><path d="M-10 300C70 270 120 330 200 312s130-70 210-60 80 30 90 28" fill="none" stroke="#c9dceb" stroke-width="20" stroke-linecap="round"/><g fill="none" stroke-linecap="square"><g stroke="#cfd8e0" stroke-width="30"><path d="M0 200h480M0 60h480M200 0v360M400 0v360"/></g><g stroke="#fff" stroke-width="24"><path d="M0 200h480M0 60h480M200 0v360M400 0v360"/></g></g><path d="M0 200h480" stroke="#e8edf2" stroke-width="1.5" stroke-dasharray="10 10"/><g fill="#fafbfc" stroke="#c3cdd6"><rect x="236" y="92" width="130" height="34" rx="2"/><rect x="40" y="226" width="120" height="44" rx="3"/><rect x="236" y="226" width="80" height="44" rx="3"/></g><path d="M252 92v34M268 92v34M284 92v34M300 92v34M316 92v34M332 92v34M348 92v34" stroke="#d3dbe2"/><rect x="226" y="134" width="156" height="44" rx="4" fill="#fff" stroke="#1f4e79" stroke-width="2.5"/><path d="M248 172c0 0-13-11-13-20a13 13 0 0 1 26 0c0 9-13 20-13 20z" fill="#1f4e79"/><circle cx="248" cy="152" r="5" fill="#f2b84b"/><g font-family="system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif" font-size="14" fill="#3e4c59"><text x="16" y="195">Lantern St</text><text x="16" y="55">Orchard St</text><text x="195" y="350" transform="rotate(-90 195 350)">Mill Ave</text><text x="395" y="350" transform="rotate(-90 395 350)">Birch Ave</text><text x="374" y="114" font-weight="700">P</text><text x="40" y="326" fill="#3d6a8f" font-style="italic">Hollis Creek</text><text x="64" y="136" fill="#5d7a4c">Town Park</text><text x="268" y="152" font-size="12.5" font-weight="700" fill="#1f4e79">Hollis Creek</text><text x="268" y="168" font-size="12.5" font-weight="700" fill="#1f4e79">Eye Care</text></g></svg></figure>
</div>
</div></section>'''


SERVICE_JUMPS = [
    ("Eye exams", "eye-exams"),
    ("Emergency care", "emergency-care"),
    ("Glasses and contacts", "glasses-and-contacts"),
    ("Eye conditions", "eye-conditions"),
    ("Children's eye exams", "childrens-eye-exams"),
    ("Myopia management", "myopia-management"),
]


def services_body(current: str) -> str:
    chips = '<ul class="chips">' + "".join(f'<li><a href="#{a}">{t}</a></li>' for t, a in SERVICE_JUMPS) + "</ul>"
    sz = "(min-width:900px) 480px, calc(100vw - 2rem)"
    exam = picture("phoropter", [400, 640, 960, 1200], 1200, 900, "A phoropter, the instrument used to measure a glasses prescription.", priority=True, sizes=sz)
    wall = picture("framewall", [400, 640, 960, 1200], 1200, 900, "Eyeglass frames in several colors on a display rail.", sizes=sz)
    kids = picture("trays", [400, 640, 960, 1200], 1200, 900, "Eyeglass frames sorted in display trays.", sizes=sz)
    lens = picture("contacts", [400, 640, 960, 1200], 1200, 900, "A soft contact lens resting on a fingertip.", sizes=sz)
    return page_h(
        current, "services", "Services",
        "Exams, urgent eye problems, glasses, contacts, and children's vision care in one office.",
        chips,
    ) + f'''
<section class="section"><div class="container">
<div class="feature">
<div class="feature__text"><h2 id="eye-exams">Eye exams</h2>
<p>A comprehensive exam checks your prescription, how your eyes move and focus together, the pressure inside the eye, and the health of the front and back of the eye. Many conditions that threaten sight don't cause blur at first, so the exam is more than a glasses check.</p>
<p>Plan on about 45 minutes. Bring the glasses and contacts you wear, and the names of any eye drops you use. Dilation is common. The office tells you before the drops go in, and your distance vision can stay blurry for a few hours.</p></div>
<figure class="photo feature__side">{exam}</figure>
</div>
<div class="feature feature--flip">
<div class="feature__text"><h2 id="emergency-care">Emergency care</h2>
<p>Call {PHONE} the same day for an urgent eye problem. If the office is closed, the recording says where to go.</p>
<p>Chemical burns and penetrating injuries go to the emergency room, not to a routine appointment. The <a href="{href(current, "appointment", "request-an-appointment")}">Request an appointment</a> page is for routine visits only.</p></div>
<aside class="feature__side"><div class="side-card warn"><h3>Call the office the same day for</h3><ul>
<li>A painful red eye</li>
<li>A sudden shower of floaters or flashes</li>
<li>A curtain or shadow across your vision</li>
<li>Something still stuck in the eye</li>
</ul></div></aside>
</div>
<div class="feature">
<div class="feature__text"><h2 id="glasses-and-contacts">Glasses and contacts</h2>
<p>The optical carries designer eyewear, specialty eyewear, and contact lenses. Our optician looks at how your current pair fits before recommending a new one: the bridge, where the lens sits, and whether a strong prescription will be thick at the edge.</p>
<p>Contact lens fittings are separate from the glasses exam. New wearers are shown how to put lenses in, take them out, and how long to wear them. If your eyes get dry or red in your current lenses, you may be moved to a different lens instead of reordering the same box.</p>
<p>See the optical in <a href="{href(current, "gallery", "gallery")}">Gallery</a>.</p></div>
<figure class="photo feature__side">{wall}</figure>
</div>
<div class="feature">
<div class="feature__text"><h2 id="eye-conditions">Eye conditions</h2>
<p>Our optometrists diagnose and manage these conditions. Catching them early helps protect your vision.</p></div>
<ul class="cond">
<li><b>Glaucoma testing</b><span>Finds glaucoma risk early, before it costs vision.</span></li>
<li><b>Cataracts</b><span>Care for blurry, glare-prone vision, with referral when surgery is the right step.</span></li>
<li><b>Macular degeneration</b><span>Early diagnosis and monitoring to protect central vision.</span></li>
<li><b>Dry eye treatment</b><span>Relief from dryness and irritation by treating the cause.</span></li>
<li><b>Pink eye</b><span>Redness, itching, and irritation from infection, allergies, or irritants.</span></li>
<li><b>Low vision</b><span>Tools and strategies that help you stay independent.</span></li>
<li><b>Corneal refractive therapy</b><span>Overnight lenses that correct nearsightedness so you can go without glasses during the day.</span></li>
</ul>
</div>
<div class="feature feature--flip">
<div class="feature__text"><h2 id="childrens-eye-exams">Children's eye exams</h2>
<p>Children can be examined even before they know the alphabet. The exam looks for a prescription that could get in the way at school, an eye that turns, and whether the two eyes work together.</p>
<p>The first exam is recommended before first grade, or sooner if a pediatrician or parent notices an eye turning, a droopy lid, or a lot of squinting.</p></div>
<figure class="photo feature__side">{kids}</figure>
</div>
<div class="feature">
<div class="feature__text"><h2 id="myopia-management">Myopia management</h2>
<p>If a child's nearsightedness gets stronger every year, the doctor can talk through options that aim to slow it down, including special contact lenses and low-dose eye drops. Regular glasses only correct today's blur. They don't slow the change.</p>
<p>The right choice depends on the child's age, prescription, and whether they can keep up with the daily routine.</p></div>
<figure class="photo feature__side">{lens}</figure>
</div>
</div></section>'''


CREDITS = json.loads((ROOT / "img" / "credits.json").read_text(encoding="utf-8"))


def gallery_body(current: str) -> str:
    pics = [
        ("hero", [640, 960, 1280, 1600], 1600, 900, "Rows of eyeglass frames on a lit display wall.", "The frame wall.", True),
        ("framewall", [400, 640, 960, 1200], 1200, 900, "Eyeglass frames in several colors on a display rail.", "Frames on the display rail.", False),
        ("trays", [400, 640, 960, 1200], 1200, 900, "Eyeglass frames sorted in display trays.", "Trays of frames to try on.", False),
        ("examroom", [400, 640, 960, 1200], 1200, 900, "An exam room with a slit lamp and two chairs.", "An exam room.", False),
        ("phoropter", [400, 640, 960, 1200], 1200, 900, "A phoropter mounted in an exam room.", "The phoropter used to measure a prescription.", False),
        ("waiting", [400, 640, 960, 1200], 1200, 900, "A waiting room with black chairs and a wall-mounted TV.", "The waiting room.", False),
        ("contacts", [400, 640, 960, 1200], 1200, 900, "A soft contact lens resting on a fingertip.", "Soft contact lenses.", False),
    ]
    figs = "".join(
        f'<figure class="photo{" wide" if wide else ""}">{picture(n, w, iw, ih, a, priority=wide, sizes="(min-width:1300px) 1240px, (min-width:700px) calc(100vw - 3.5rem), calc(100vw - 2rem)" if wide else "(min-width:1300px) 604px, (min-width:700px) calc(50vw - 2.75rem), calc(100vw - 2rem)")}</figure>'
        for n, w, iw, ih, a, c, wide in pics
    )
    credits = "".join(
        f'<li><b>{cap}</b><span><a href="{page}" rel="noopener noreferrer">{who}</a>, <a href="{lu}" rel="noopener noreferrer">{lic}</a>, cropped and resized</span></li>'
        for cap, page, who, lic, lu in CREDITS
    )
    return page_h(current, "gallery", "Gallery", "") + f'''
<section class="section"><div class="container">
<div class="photo-grid">{figs}</div>
</div></section>
<section class="section section--panel"><div class="container">
{split_head("Real photos, fictional practice", "photo-credits", "Photo credits", "These are real photos from Wikimedia Commons, used under their Creative Commons licenses. They were not taken at this practice, because the practice doesn't exist.")}
<ul class="facts credits">{credits}</ul>
</div></section>'''


STAFF = [
    ("Jules Park", "Optician", [
        "Jules adjusts frames, measures pupillary distance for the frame you're buying, and orders lenses.",
        "Bring the pair you wear every day. Jules will tell you if last year's glasses can be worn a little longer.",
    ]),
    ("Dana Ruiz", "Front desk", [
        "Dana schedules and confirms visits and is usually the first person you see.",
        "Dana checks vision and medical benefits before the visit and explains what each plan is likely to cover.",
    ]),
]


def team_body(current: str) -> str:
    staff = "".join(
        f'<article>{portrait(name)}<h2>{name}</h2><p class="role">{role}</p>' + "".join(f"<p>{p}</p>" for p in paras) + "</article>"
        for name, role, paras in STAFF
    )
    return page_h(
        current, "our-team", "Our team",
        "Two optometrists, an optician, and the front desk.",
    ) + f'''
<section class="section"><div class="container">
<article class="doc">{portrait("Mara Ellison")}<div class="prose">
<h2>Dr. Mara Ellison, OD</h2><p class="role">Optometrist</p>
<p>Dr. Ellison sees patients Monday through Saturday. Her focus is comprehensive exams, glaucoma care, and dry eye. Cataract and retinal surgery are referred to a specialist, and she follows up after.</p></div></article>
<article class="doc">{portrait("Chris Adelman")}<div class="prose">
<h2>Dr. Chris Adelman, OD</h2><p class="role">Optometrist</p>
<p>Dr. Adelman works Tuesday and Thursday, including both evening clinics. He does contact lens fittings, including for first-time wearers, and myopia management for children.</p></div></article>
<div class="staff">{staff}</div>
</div></section>'''


def insurance_body(current: str) -> str:
    return page_h(
        current, "insurance", "Insurance",
        "How vision plans and medical insurance work at this office.",
    ) + f'''
<section class="section"><div class="container grid12">
<div class="span-7 prose">
<p>Vision plans and medical insurance pay for different things. A vision plan often covers the glasses part of the exam and gives a frame allowance. Medical insurance usually applies when the visit is about a health problem, such as diabetes, glaucoma, or an injury.</p>
<p>The front desk can tell you which one they expect to bill, though that can change after the doctor sees you. Coverage varies from plan to plan, so check your benefits with your insurance company. The office will help confirm your coverage before the visit. Call {PHONE} with questions.</p>
</div>
<aside class="start-9"><div class="side-card"><h2 id="payment">Payment</h2>
<p>Ask the front desk about payment options when you call. If your plan has an exam copay, it's collected at the visit.</p></div></aside>
</div></section>'''


def reviews_body(current: str) -> str:
    cards = "".join(review_card(src, name, text, "h2") for src, name, text in REVIEWS)
    return page_h(
        current, "reviews", "Reviews",
        "Sample reviews for a fictional practice.",
    ) + f'''
<section class="section"><div class="container">
<div class="review-grid">{cards}</div>
<p class="note-small">Sample reviews written for this demo. They are not from real patients. A live site would quote real reviews with permission.</p>
</div></section>'''


def blog_body(current: str) -> str:
    cards = "".join(post_card(*p).replace("<h3", "<h2").replace("</h3>", "</h2>") for p in POSTS)
    return page_h(
        current, "blog", "Blog",
        "Short notes from the office. General information, not a diagnosis.",
    ) + f'''
<section class="section"><div class="container">
<div class="card-grid three">{cards}</div>
</div></section>'''


def post(current, heading_id, heading, date, paragraphs, figure=""):
    body = "\n".join(f"<p>{p}</p>" for p in paragraphs)
    others = "".join(f'<li><a href="{pg}.html#{a}">{t}</a></li>' for pg, a, t, *_ in POSTS if pg != current)
    for pg, _a, _t, _m, img, ws, w, h, alt in POSTS:
        if pg == current and not figure:
            figure = picture(img, ws, w, h, alt, sizes="(min-width:1000px) 760px, 100vw", eager=True)
    fig = f'<figure class="article-fig">{figure}</figure>' if figure else ""
    return page_h(current, heading_id, heading, "", f'<p class="post-date">{date}</p>') + f'''
<section class="section"><div class="container grid12">
<article class="span-8 prose">{fig}{body}</article>
<aside class="start-9"><h2 class="kicker">More from the blog</h2><ul class="aside-list">{others}<li><a href="blog.html#blog">Blog</a></li></ul></aside>
</div></section>'''


def contact_body(current: str) -> str:
    return page_h(
        current, "contact", "Contact",
        "Call for anything urgent, or for anything you'd rather talk through.",
    ) + f'''
<section class="section"><div class="container grid12">
<div class="span-5"><h2 id="phone-and-address">Phone and address</h2><ul class="facts">
<li><b>Phone</b><a href="tel:{TEL}">{PHONE}</a></li>
<li><b>Address</b><span>{ADDR}, {CITY}</span></li>
<li><b>Fax</b><span>(463) 555-0149</span></li>
<li><b>Routine visits</b><a href="{href(current, "appointment", "request-an-appointment")}">Request an appointment</a></li>
</ul></div>
<div class="start-7"><h2 id="visit">Visit</h2>{hours_table()}</div>
</div></section>'''



def appointment_body(current: str) -> str:
    return page_h(
        current,
        "request-an-appointment",
        "Request an appointment",
        "Tell the desk what kind of routine visit you want and when works for you.",
    ) + f'''<section class="section"><div class="container grid12">
<div class="span-7">
<p class="demo-note" id="appt-note"><b>Nothing you type is sent or saved.</b> Please leave symptoms out of a scheduling request, and call {PHONE} if the problem is urgent.</p>
<div id="appt-ui">
<div class="fld"><label for="appt-name">Name</label><input id="appt-name" name="name" type="text" autocomplete="name"></div>
<div class="fld"><label for="appt-phone">Phone</label><input id="appt-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" aria-describedby="appt-err"></div>
<fieldset class="fld"><legend>Visit type</legend>
<label class="check"><input type="radio" name="visit" value="Exam"> Comprehensive eye exam</label>
<label class="check"><input type="radio" name="visit" value="Contacts"> Contact lens fitting</label>
<label class="check"><input type="radio" name="visit" value="Glasses"> Glasses adjustment or new frames</label>
</fieldset>
<div class="cols-2">
<div class="fld"><label for="appt-day">Day</label><select id="appt-day"><option>First open</option><option>Monday</option><option>Tuesday</option><option>Wednesday</option><option>Thursday</option><option>Friday</option><option>Saturday</option></select></div>
<div class="fld"><label for="appt-time">Time of day</label><select id="appt-time"><option>Any</option><option>Morning</option><option>Afternoon</option><option>Evening, Tue or Thu</option><option>Saturday morning</option></select></div>
</div>
<button class="button" type="button" id="appt-finish">Finish on this device</button>
<p class="err" id="appt-err" role="alert"></p>
<div class="done" id="appt-done" hidden tabindex="-1"><h2>Nothing was sent</h2><p>The fields were cleared and no copy was kept. Call {PHONE} to book.</p>
<p><a href="index.html">Hollis Creek Eye Care</a></p></div>
</div>
</div>
<aside class="start-9">
<div class="side-card warn"><p><strong>If this is an emergency, call <a href="tel:911">911</a>.</strong> Don't use this page for a chemical burn, a penetrating injury, or sudden vision loss.</p></div>
<div class="side-card"><p>First visit? Fill out the <a href="{href(current, "health-history", "new-patient-forms")}">New patient forms</a> online, or download the PDF, before you come in.</p></div>
</aside>
</div></section>'''


def _t(fid, label, kind="text", autocomplete="off", hint="", extra=""):
    h = f' <span class="hint">{hint}</span>' if hint else ""
    ac = f' autocomplete="{autocomplete}"'
    return f'<div class="fld"><label for="{fid}">{label}{h}</label><input id="{fid}" name="{fid}" type="{kind}"{ac}{extra}></div>'


def _ta(fid, label, rows=3):
    return f'<div class="fld"><label for="{fid}">{label}</label><textarea id="{fid}" name="{fid}" rows="{rows}" autocomplete="off"></textarea></div>'


def _cb(fid, label):
    return f'<label class="check"><input type="checkbox" id="{fid}" name="{fid}"><span>{label}</span></label>'


def _grid(items, prefix=""):
    return '<div class="check-grid">' + "".join(_cb(prefix + k, l) for k, l in items) + "</div>"


def intake_form(current: str) -> str:
    fam = "".join(
        f'<fieldset class="fld fam"><legend>{lab}</legend><div class="check-row">'
        + "".join(_cb(f"fam_{k}_{w}", wl) for w, wl in intake_spec.FAMILY_WHO)
        + "</div></fieldset>"
        for k, lab in intake_spec.FAMILY
    )
    comfort = "".join(
        f'<fieldset class="fld scale-q"><legend>{lab}</legend><div class="scale"><span class="scale-end">Never</span>'
        + "".join(
            f'<label class="scale-opt"><input type="radio" name="{k}" value="{n}" aria-label="{n} of 5, {lab}"><span aria-hidden="true">{n}</span></label>'
            for n in range(1, 6)
        )
        + '<span class="scale-end">Always</span></div></fieldset>'
        for k, lab in intake_spec.COMFORT
    )
    return f"""<form class="intake" id="intake-form" action="javascript:void(0)" novalidate aria-labelledby="fill-out-online">
<div class="form-section">
<h3>Patient information</h3>
<div class="cols-2">{_t("in-name", "Patient full name", autocomplete="name")}{_t("in-dob", "Date of birth", "date", "bday")}</div>
{_t("in-guardian", "Parent or guardian", hint="if the patient is under 18")}
<div class="cols-2">{_t("in-phone", "Mobile phone", "tel", "tel", extra=' inputmode="tel"')}{_t("in-email", "Email", "email", "email")}</div>
{_t("in-street", "Street address", autocomplete="street-address")}
<div class="cols-city">{_t("in-city", "City", autocomplete="address-level2")}{_t("in-state", "State", autocomplete="address-level1")}{_t("in-zip", "ZIP", autocomplete="postal-code", extra=' inputmode="numeric"')}</div>
<fieldset class="fld"><legend>Reminders</legend>
{_cb("consent_text", "OK to text me appointment reminders")}
{_cb("consent_email", "OK to email me reminders and receipts")}
</fieldset>
<div class="cols-3">{_t("in-em-name", "Emergency contact name")}{_t("in-em-rel", "Relationship")}{_t("in-em-phone", "Emergency contact phone", "tel", extra=' inputmode="tel"')}</div>
</div>
<div class="form-section">
<h3>Insurance</h3>
{_cb("no_insurance", "No insurance. I will pay at my visit")}
<p class="sub">Medical insurance</p>
<div class="cols-2">{_t("in-med-carrier", "Carrier")}{_t("in-med-id", "Member ID")}</div>
<div class="cols-2">{_t("in-med-insured", "Insured person's name")}{_t("in-med-insured-dob", "Insured person's date of birth", "date")}</div>
<p class="sub">Vision insurance</p>
<div class="cols-2">{_t("in-vis-carrier", "Carrier")}{_t("in-vis-id", "Member ID")}</div>
<div class="cols-2">{_t("in-vis-insured", "Insured person's name")}{_t("in-vis-insured-dob", "Insured person's date of birth", "date")}</div>
<p class="note-s">We do not ask for a Social Security number.</p>
</div>
<div class="form-section">
<h3>Your visit</h3>
{_ta("in-reason", "What brings you in? Tell us in your own words")}
<div class="cols-2">{_t("in-last-exam", "Last eye exam", hint="month and year")}{_t("in-heard", "How did you hear about us?")}</div>
</div>
<div class="form-section">
<h3>Health history</h3>
<fieldset class="fld"><legend>I currently wear</legend><div class="check-row">{_cb("wear_glasses", "Glasses")}{_cb("wear_contacts", "Contact lenses")}{_cb("wear_neither", "Neither")}</div></fieldset>
{_t("in-contact-brand", "Contact lens brand", hint="if you wear them")}
{_t("in-allergies", "Allergies to medicines", hint='write "none" if none')}
{_ta("in-meds", "Medicines, eye drops, and supplements you take")}
<fieldset class="fld"><legend>Tobacco</legend><div class="check-row">
<label class="check"><input type="radio" name="tobacco" value="never"><span>Never</span></label>
<label class="check"><input type="radio" name="tobacco" value="former"><span>Former</span></label>
<label class="check"><input type="radio" name="tobacco" value="current"><span>Current</span></label></div></fieldset>
<fieldset class="fld"><legend>Do you have, or have you had, any of these?</legend>{_grid(intake_spec.CONDITIONS)}</fieldset>
{_t("in-health-other", "Anything else we should know about your health")}
</div>
<div class="form-section">
<h3>Eye history</h3>
<fieldset class="fld"><legend>Any of these right now?</legend>{_grid(intake_spec.SYMPTOMS)}</fieldset>
<fieldset class="fld"><legend>Any of these in the past? Diagnoses and surgeries</legend>{_grid(intake_spec.DIAGNOSES)}</fieldset>
{_t("in-eye-other", "Other eye problems, injuries, or surgeries", hint="with the approximate year")}
</div>
<div class="form-section">
<h3>Family eye history</h3>
<p class="sub-note">Check each blood relative who has or had the condition.</p>
{fam}
</div>
<div class="form-section">
<h3>Daily comfort</h3>
<p class="sub-note">In the past month, how often do you notice each of these? 1 means never, 5 means always.</p>
{comfort}
</div>
<div class="form-section">
<h3>Signature</h3>
<p class="sub-note">The answers on this form are true and complete to the best of my knowledge. I will tell the office if my health, medicines, or insurance change.</p>
<div class="cols-2">{_t("in-sign", "Type your full name as your signature", autocomplete="name")}{_t("in-sign-date", "Date", "date")}</div>
<div class="fld"><label class="check"><input id="ack" type="checkbox" name="ack"><span>I have read the <a href="{href(current, "privacy", "notice-of-privacy-practices")}">Notice of privacy practices</a>.</span></label></div>
<button class="button" type="submit" id="intake-submit">Submit demo form</button>
<p class="err" id="intake-err" role="alert"></p>
<div class="done" id="intake-done" hidden tabindex="-1"><h3>Demo only</h3>
<p><strong>In a live site this goes securely to the office.</strong> Here, nothing was sent or saved, and the fields were cleared.</p></div>
</div>
</form>"""


def history_body(current: str) -> str:
    return page_h(
        current,
        "new-patient-forms",
        "New patient forms",
        "Fill out your intake form before your first visit, so the exam can start on time.",
    ) + f"""<section class="section"><div class="container">
{split_head("Before your first visit", "choose-an-option", "Two ways to fill it out", "Either one works. Pick whichever is easier for you. The office gets the same questions both ways.")}
<div class="intake-opts">
<div class="opt-card"><p class="kicker">Option 1</p><h3>Fill out online</h3>
<p>Answer on your phone or computer. It takes about ten minutes and works on any screen size.</p>
<a class="button" href="#fill-out-online">Fill out online</a></div>
<div class="opt-card"><p class="kicker">Option 2</p><h3>Download PDF form</h3>
<p>Fill on your computer, or print and bring it. Three pages, Letter size, ready to type in.</p>
<a class="button button--ghost" href="forms/new-patient-intake-form.pdf" download="Hollis-Creek-new-patient-intake-form.pdf">Download PDF form</a></div>
</div>
<p class="fine-print">Prefer to do it at the office? Come ten minutes early and the front desk will hand you a clipboard.</p>
</div></section>
<section class="section section--tint"><div class="container grid12">
<div class="span-8">
<div class="form-head" id="fill-out-online"><p class="kicker">Option 1</p><h2>Fill out online</h2></div>
<p class="demo-note"><b>Demo only. Nothing you type is sent or saved.</b> In a live site this form goes securely to the office. You can try it out with made-up answers.</p>
{intake_form(current)}
<p class="fine-print">Small print: the live online version of this form runs on a HIPAA-compliant form service, under a signed business associate agreement, and links to the practice's Notice of privacy practices. This demo has no service behind it.</p>
</div>
<aside class="start-9 sticky-aside">
<div class="side-card"><h3>Prefer paper?</h3><p>The <a href="forms/new-patient-intake-form.pdf" download="Hollis-Creek-new-patient-intake-form.pdf">PDF form</a> asks the same questions. Fill it on your computer, or print it and bring it in.</p></div>
<div class="side-card"><h3>Bring with you</h3><ul><li>Photo ID</li><li>Insurance cards</li><li>Your current glasses and contacts</li><li>A list of your medicines</li></ul></div>
<div class="side-card warn"><p><strong>If this is an emergency, call <a href="tel:911">911</a>.</strong> Do not use a form for a chemical burn, a penetrating injury, or sudden vision loss.</p></div>
</aside>
</div></section>"""


def privacy_body(current: str) -> str:
    return page_h(
        current,
        "notice-of-privacy-practices",
        "Notice of privacy practices",
        "How Hollis Creek Eye Care may use and share health information about you, and your rights.",
    ) + f''' <section class="section"><div class="container">
<div class="prose">
<p>Effective December 2, 2026.</p>
<p class="npp-required">THIS NOTICE DESCRIBES HOW MEDICAL INFORMATION ABOUT YOU MAY BE USED AND DISCLOSED AND HOW YOU CAN GET ACCESS TO THIS INFORMATION. PLEASE REVIEW IT CAREFULLY.</p>
<h2>Uses without a separate authorization</h2>
<p><b>Treatment.</b> The doctor may share exam findings with another clinician who is treating you, for example the surgeon who will remove a cataract.</p>
<p><b>Payment.</b> The office may send the diagnosis that supports a claim to the plan that is paying for the visit.</p>
<p><b>Health care operations.</b> The office may use a chart in a quality review of whether dilation was offered when the record said it should be.</p>
<p>Other uses and disclosures permitted or required by the Privacy Rule, such as certain public-health reports or disclosures required by law, can be made without an authorization. Uses that need an authorization under 45 CFR 164.508, including most marketing and the sale of protected health information, are not done unless you sign an authorization. You may revoke that authorization in writing, except where the office has already acted on it.</p>
<p>The office does not use health information for fundraising, is not a health plan, and does not create or receive substance-use-disorder records covered by 42 CFR Part 2.</p>
<p>Information that is disclosed as the Privacy Rule allows may be redisclosed by the recipient and, in that recipient's hands, may no longer be protected by the same rule.</p>
<h2>Your rights</h2>
<ul>
<li>Ask the office to restrict some uses and disclosures. The office does not have to agree, except where 45 CFR 164.522(a)(1)(vi) says it must.</li>
<li>Ask for confidential communications, for example a call at a number that is not the home phone.</li>
<li>Look at and get a copy of the record the office keeps.</li>
<li>Ask to amend a record you believe is wrong.</li>
<li>Ask for an accounting of certain disclosures.</li>
<li>Get a paper copy of the notice, even if you saw it on a screen.</li>
</ul>
<h2>The office's duties</h2>
<p>A covered entity is required by law to maintain the privacy of protected health information, to give this kind of notice of its legal duties and privacy practices, and to notify affected people after a breach of unsecured protected health information. It must abide by the notice currently in effect. It may change the notice and make the new terms apply to information it already has. When it does, the revised notice is available on request and posted here on a real site.</p>
<h2>Complaints</h2>
<p>You may complain to the privacy officer below, and to the U.S. Department of Health and Human Services, if you believe your privacy rights were violated. The office will not retaliate for a complaint. The public filing page is <a href="https://www.hhs.gov/hipaa/filing-a-complaint/index.html">How to file a health information privacy or security complaint</a>.</p>
<h2>Contact</h2>
<p>Privacy officer, Hollis Creek Eye Care, {ADDR}, {CITY}, {PHONE}.</p>
</div>
</div></section>'''


def accessibility_body(current: str) -> str:
    return page_h(
        current,
        "accessibility",
        "Accessibility",
        "How the site is built to work for everyone, and who to call if something gets in the way.",
    ) + f'''<section class="section"><div class="container"><div class="prose">
<p>Every page has a skip link, one main region, visible focus outlines, and labels on every form field. White text on the photo at the top of the home page sits on a dark blue shade so it stays readable. Moving parts slow down or stop when your device asks for less motion.</p>
<p>Photos have written descriptions.</p>
<p>This site has not had a full WCAG audit, so it doesn't claim a conformance level. If something gets in your way, call {PHONE}.</p>
<p><a href="{href(current, "contact", "contact")}">Contact</a></p>
</div></div></section>'''


def not_found() -> str:
    return layout(
        "missing",
        "Page not found | Hollis Creek Eye Care",
        "There is no page at that address.",
        page_h("missing", "page-not-found", "Page not found", "That page could not be found.")
        + '<section class="section"><div class="container"><p><a href="index.html">Hollis Creek Eye Care</a></p></div></section>',
    )

def write_site_index(pages: dict) -> None:
    """One entry per heading with an id: heading text, link, and the text under it.
    The chat uses this to point people at the page that mentions a word."""
    import html as H
    entries = []
    for name, page in pages.items():
        fn = "index.html" if name == "index" else f"{name}.html"
        m = re.search(r"<main[^>]*>(.*)</main>", page, re.S)
        body = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", m.group(1), flags=re.S)
        found = []
        for m in re.finditer(
            r'<h([12])[^>]*\bid="([^"]+)"[^>]*>(.*?)</h\1>'
            r'|<div class="(?:split-head|form-head|faq-head)"[^>]*\bid="([^"]+)"[^>]*>.*?<h([12])[^>]*>(.*?)</h\5>',
            body,
            re.S,
        ):
            if m.group(2):
                found.append((m.start(), m.end(), m.group(2), m.group(3)))
            else:
                found.append((m.start(), m.end(), m.group(4), m.group(6)))
        for i, (start, end, hid, title) in enumerate(found):
            stop = found[i + 1][0] if i + 1 < len(found) else len(body)
            text = re.sub(r"<[^>]+>", " ", body[end:stop])
            alts = " ".join(re.findall(r'alt="([^"]+)"', body[end:stop]))
            text = H.unescape(re.sub(r"\s+", " ", text + " " + alts)).strip().lower()
            entries.append({"h": H.unescape(re.sub(r"<[^>]+>", "", title)).strip(), "u": f"{fn}#{hid}", "t": text})
    (ROOT / "site-index.json").write_text(json.dumps(entries, ensure_ascii=False), encoding="utf-8")
    print("site-index.json", len(entries))


def main() -> None:
    pages = {
        "index": layout(
            "index",
            "Hollis Creek Eye Care | Eye exams, glasses, and contacts (demo)",
            "A demo site for Hollis Creek Eye Care, a fictional optometry practice: eye exams, urgent eye care, glasses, and contacts.",
            index_body(),
            extra_head='<meta property="og:title" content="Hollis Creek Eye Care">\n'
            '<meta property="og:description" content="Demo site for a fictional optometry practice by Martial Web Studios.">\n'
            f'<meta property="og:image" content="{ORIGIN}/img/hero-960.webp">\n'
            '<meta property="og:type" content="website">\n',
        ),
        "services": layout(
            "services",
            "Services | Hollis Creek Eye Care",
            "Eye exams, emergency eye care, glasses, contacts, pediatric exams, and more.",
            services_body("services"),
        ),
        "gallery": layout(
            "gallery",
            "Gallery | Hollis Creek Eye Care",
            "Real photos of an optical and exam rooms, with credits.",
            gallery_body("gallery"),
        ),
        "team": layout(
            "team",
            "Our team | Hollis Creek Eye Care",
            "The optometrists and optical team at Hollis Creek Eye Care.",
            team_body("team"),
        ),
        "insurance": layout(
            "insurance",
            "Insurance | Hollis Creek Eye Care",
            "Vision and medical insurance at Hollis Creek Eye Care.",
            insurance_body("insurance"),
        ),
        "reviews": layout(
            "reviews",
            "Reviews | Hollis Creek Eye Care",
            "Sample reviews for a fictional practice. Not from real patients.",
            reviews_body("reviews"),
        ),
        "blog": layout(
            "blog",
            "Blog | Hollis Creek Eye Care",
            "Eye-care notes from Hollis Creek Eye Care.",
            blog_body("blog"),
        ),
        "exam-check": layout(
            "exam-check",
            "What we check in a comprehensive eye exam | Hollis Creek Eye Care",
            "What a comprehensive eye exam checks.",
            post(
                "exam-check",
                "what-we-check-in-a-comprehensive-eye-exam",
                "What we check in a comprehensive eye exam",
                "12 October 2026",
                [
                    "People often expect a comprehensive exam to be a sharper pair of glasses. The glasses are the last step, and some visits do not end in a new pair at all.",
                    "The doctor starts with what you came in for, then measures how each eye sees on its own and how the two eyes work together. Eye alignment and focusing up close matter for reading and for school, even when the distance chart looks fine.",
                    "Pressure inside the eye is one number used to watch for glaucoma. It is not the only one. The doctor also looks at the optic nerve. A single normal pressure does not retire the question.",
                    "The front of the eye is examined for dry spots, old scars, and contact-lens trouble. Drops that open the pupil let the doctor see the lens and the retina. That is when cataracts, retinal holes, and diabetic changes are easier to catch. The drops are the reason distance vision can be blurry on the drive home.",
                    "You should leave knowing three things: whether the prescription changed, whether the eyes look healthy, and when to come back. If the answer to the second one is 'not sure yet,' the next test should be named before you reach the optical.",
                ],
            ),
        ),
        "stale-prescription": layout(
            "stale-prescription",
            "When a glasses prescription goes stale | Hollis Creek Eye Care",
            "Signs a glasses prescription may be out of date.",
            post(
                "stale-prescription",
                "when-a-glasses-prescription-goes-stale",
                "When a glasses prescription goes stale",
                "3 June 2026",
                [
                    "A prescription does not expire because the numbers on the card feel old. It stops being the right correction when the eyes have changed, or when the glasses no longer sit where the lenses were measured to sit.",
                    "Squinting at road signs, taking the glasses off to read a phone, and headaches that show up after desk work are reasons to be seen. So is a child who moves closer to the page. None of these prove the prescription is the cause. They are reasons to measure, rather than to order the same lenses again.",
                    "Adults with quiet eyes are often fine on a one-to-two-year rhythm. Diabetes, glaucoma, or a prescription that has been moving are reasons to come sooner than the date printed on last year's reminder. The date on a lens box is not that rhythm.",
                    "If the frames are crooked, a new prescription will not fix the ache. The optician should see the pair you wear, not the pair in the drawer.",
                ],
            ),
        ),
        "comfortable-frames": layout(
            "comfortable-frames",
            "Frames that stay comfortable | Hollis Creek Eye Care",
            "How we think about frame fit.",
            post(
                "comfortable-frames",
                "frames-that-stay-comfortable",
                "Frames that stay comfortable",
                "18 March 2026",
                [
                    "A frame that feels light in the hand can still hurt at 4 p.m. The usual reasons are a bridge that is too narrow, temples that squeeze, or lenses that are heavier than the frame was built to carry.",
                    "Bring the old pair. The marks on the nose and the bend in the temple tell more than a style photo. Pupillary distance should be measured for the frame you are buying, not copied from a website order that assumed a different width.",
                    "Stronger prescriptions get thick at the edge in a large frame. A smaller eye size, a higher-index lens, or both, keeps the pair wearable. That conversation belongs before the deposit, not at the dispensing visit.",
                    "Kids' frames need to survive a backpack. A spring hinge helps. So does a fit that does not depend on the child pushing the glasses up all day. If they slide, the prescription is not where the doctor measured it.",
                ]
            ),
        ),
        "contact": layout(
            "contact",
            "Contact | Hollis Creek Eye Care",
            "Phone, hours, and directions for Hollis Creek Eye Care.",
            contact_body("contact"),
        ),
        "appointment": layout(
            "appointment",
            "Request an appointment | Hollis Creek Eye Care",
            "Request a routine visit at Hollis Creek Eye Care.",
            appointment_body("appointment"),
        ),
        "health-history": layout(
            "health-history",
            "New patient forms | Hollis Creek Eye Care",
            "Fill out the Hollis Creek Eye Care new-patient intake form online, or download the fillable PDF.",
            history_body("health-history"),
        ),
        "privacy": layout(
            "privacy",
            "Notice of privacy practices | Hollis Creek Eye Care",
            "Notice of privacy practices for Hollis Creek Eye Care.",
            privacy_body("privacy"),
        ),
        "faq": layout(
            "faq",
            "FAQ | Hollis Creek Eye Care",
            "Answers to common questions about eye exams, walk-ins, dilation, insurance, and contact lenses at Hollis Creek Eye Care.",
            faq_body("faq"),
        ),
        "accessibility": layout(
            "accessibility",
            "Accessibility | Hollis Creek Eye Care",
            "Accessibility notes for Hollis Creek Eye Care website.",
            accessibility_body("accessibility"),
        ),
    }
    for name, html in pages.items():
        filename = "index.html" if name == "index" else f"{name}.html"
        (ROOT / filename).write_text(html, encoding="utf-8")
        print(filename, len(html))
    (ROOT / "404.html").write_text(not_found(), encoding="utf-8")
    (ROOT / "sitemap.xml").unlink(missing_ok=True)
    (ROOT / "robots.txt").write_text("User-agent: *\nDisallow: /\n", encoding="utf-8")
    (ROOT / "_headers").write_text("/*\n  X-Robots-Tag: noindex, nofollow, noarchive\n  Referrer-Policy: no-referrer\n", encoding="utf-8")
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")
    write_site_index(pages)


if __name__ == "__main__":
    main()
