#!/usr/bin/env python3
# Copyright (c) 2026 Martial Systems LLC. All rights reserved.
"""Write the static Hollis Creek Eye Care demo."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent
ORIGIN = "https://martialsystems.github.io/optometrist-demo"
PHONE = "(463) 555-0148"
TEL = "+14635550148"

HOURS = [
    ("1", "Monday", "8:30 AM – 5:30 PM"),
    ("2", "Tuesday", "8:30 AM – 7:00 PM"),
    ("3", "Wednesday", "8:30 AM – 5:30 PM"),
    ("4", "Thursday", "8:30 AM – 7:00 PM"),
    ("5", "Friday", "8:30 AM – 3:00 PM"),
    ("6", "Saturday", "8:30 AM – noon"),
    ("0", "Sunday", "Closed"),
]


def href(current: str, page: str, anchor: str) -> str:
    if current == page:
        return f"#{anchor}"
    filename = "index.html" if page == "index" else f"{page}.html"
    return f"{filename}#{anchor}"


def hours_table() -> str:
    rows = "\n".join(
        f'<tr data-day="{n}"><th scope="row">{day}</th><td>{span}</td></tr>'
        for n, day, span in HOURS
    )
    return f'<table class="hours"><caption class="hint">Office hours</caption>{rows}</table>'


def status_block() -> str:
    return (
        '<p class="status" id="open-status" data-tz="America/Indiana/Indianapolis" '
        'data-hours="0:closed,1:0830-1730,2:0830-1900,3:0830-1730,4:0830-1900,5:0830-1500,6:0830-1200">'
        '<span class="dot" aria-hidden="true"></span><b>See the hours below</b></p>'
        + hours_table()
    )


def picture(name: str, widths: list[int], w: int, h: int, alt: str, priority: bool = False, sizes: str | None = None, eager: bool = False) -> str:
    avif = ", ".join(f"img/{name}-{x}.avif {x}w" for x in widths)
    webp = ", ".join(f"img/{name}-{x}.webp {x}w" for x in widths)
    extra = ' fetchpriority="high"' if priority else (' loading="eager" decoding="async"' if eager else ' loading="lazy" decoding="async"')
    sizes = sizes or "(min-width:960px) 720px, calc(100vw - 40px)"
    return (
        f'<picture><source type="image/avif" srcset="{avif}" sizes="{sizes}">'
        f'<source type="image/webp" srcset="{webp}" sizes="{sizes}">'
        f'<img src="img/{name}-{widths[-1]}.webp" width="{w}" height="{h}" alt="{alt}"{extra}></picture>'
    )


def nav(current: str) -> str:
    items = [
        ("Services", "services", "services"),
        ("Our team", "team", "our-team"),
        ("Gallery", "gallery", "gallery"),
        ("Insurance", "insurance", "insurance"),
        ("Blog", "blog", "blog"),
        ("Google reviews", "reviews", "google-reviews"),
    ]
    more = items + [
        ("Eye exams", "services", "eye-exams"),
        ("Emergency care", "services", "emergency-care"),
        ("Glasses and contacts", "services", "glasses-and-contacts"),
        ("Children's eye exams", "services", "childrens-eye-exams"),
        ("FAQ", "index", "faq"),
        ("New patient form", "health-history", "new-patient-form"),
        ("Contact", "contact", "contact"),
        ("Request an appointment", "appointment", "request-an-appointment"),
    ]
    desk = "\n".join(f'<a href="{href(current, p, a)}">{label}</a>' for label, p, a in items)
    mob = "\n".join(f'<a href="{href(current, p, a)}">{label}</a>' for label, p, a in more)
    brand = href(current, "index", "hollis-creek-eye-care")
    return f'''<header class="site"><div class="wrap">
<a class="brand" href="{brand}"><svg width="36" height="36" viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="7" fill="#1b4f45"/><circle cx="16" cy="16" r="7" fill="none" stroke="#fff" stroke-width="2"/><circle cx="16" cy="16" r="2" fill="#fff"/></svg>
<b>Hollis Creek Eye Care</b></a>
<nav class="main" aria-label="Main">{desk}</nav>
<a class="hcall" href="tel:{TEL}">{PHONE}</a>
<a class="btn sm hreq" href="{href(current, "appointment", "request-an-appointment")}">Request an appointment</a>
<details class="menu"><summary class="nav-menu-btn" data-menu>Menu</summary><nav class="drop nav-menu-panel" aria-label="Menu">{mob}</nav></details>
</div></header>'''


def footer(current: str) -> str:
    def a(label, page, anchor):
        return f'<li><a href="{href(current, page, anchor)}">{label}</a></li>'

    return f'''<footer class="site"><div class="wrap"><div class="grid">
<div><h2>Hollis Creek Eye Care</h2>
<p>18 Lantern Street<br>Hollis Creek, IN 46000</p>
<p>Phone <a href="tel:{TEL}">{PHONE}</a><br>Fax (463) 555-0149</p>
<p><a href="https://www.instagram.com/holliscreekeyecare.demo/" rel="noopener noreferrer">Instagram</a>
<span class="sample">Sample</span></p></div>
<div><h2>Office hours</h2>
<p>Mon, Wed 8:30 AM – 5:30 PM<br>Tue, Thu 8:30 AM – 7:00 PM<br>Fri 8:30 AM – 3:00 PM<br>Sat 8:30 AM – noon<br>Sun closed</p></div>
<div><h2>Patients</h2><ul>
{a("Request an appointment", "appointment", "request-an-appointment")}
{a("New patient form", "health-history", "new-patient-form")}
{a("Insurance", "insurance", "insurance")}
{a("Google reviews", "reviews", "google-reviews")}
{a("Blog", "blog", "blog")}
{a("Gallery", "gallery", "gallery")}
{a("Contact", "contact", "contact")}
{a("Visit", "contact", "visit")}
{a("Accessibility", "accessibility", "accessibility")}
{a("Notice of privacy practices", "privacy", "notice-of-privacy-practices")}
</ul></div>
</div>
<div class="fine"><p>This is a demo website for a fictional practice. Hollis Creek Eye Care, its doctors, address, phone numbers, insurance notes, and reviews are made up. Nothing on this site is medical advice or a real Notice of Privacy Practices.</p>
<p>Concept site by <a href="https://martialwebstudios.com/">Martial Web Studios</a>.</p></div>
</div></footer>
<div class="dock"><a class="btn ghost" href="tel:{TEL}">Call</a>
<a class="btn" href="{href(current, "appointment", "request-an-appointment")}">Request an appointment</a></div>'''



def mws_dock(current: str) -> str:
    """Same contact dock as the other Martial Web Studios demos. Call and Request
    are marked dup because the mobile bar already has them. Chat is filled in by
    chat-widget.js. Demo mode never calls /api/chat."""
    visit = "#visit" if current == "index" else href(current, "contact", "visit")
    appt = href(current, "appointment", "request-an-appointment")
    phone_svg = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg>'
    cal_svg = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/></svg>'
    pin_svg = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 21s-6-5.2-6-10a6 6 0 1 1 12 0c0 4.8-6 10-6 10z"/><circle cx="12" cy="11" r="2.2"/></svg>'
    chat_svg = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 5h14a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2h-8l-5 4v-4H5a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2z"/></svg>'
    return f"""<nav class="mws-dock" aria-label="Contact options"><a class="mws-dock-i mws-dock-dup" href="tel:{TEL}">{phone_svg}<span>Call</span></a>
<a class="mws-dock-i mws-dock-dup" href="{appt}">{cal_svg}<span>Request an appointment</span></a>
<a class="mws-dock-i" href="{visit}">{pin_svg}<span>Visit</span></a>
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
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canonical}">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="style.css">
{extra_head}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="demo-bar" role="note"><div class="wrap"><span class="demo-tag">Demo</span> Concept site for a fictional practice. The doctors, hours, address, phone numbers, and reviews on this site are made up.</div></div>
<div class="alert" role="note"><div class="wrap"><strong>If this is an eye emergency, call <a href="tel:911">911</a>.</strong> Sudden vision loss, chemical exposure, or a penetrating injury should not wait on a web form.</div></div>
{nav(current)}
<main id="main">
{body}
</main>
{footer(current)}
{mws_dock(current)}
<script src="site.js" defer></script>
<script src="chat-widget.js" defer data-business="Hollis Creek Eye Care" data-accent="#1b4f45" data-config="chat-config.json" data-demo="true" data-narrow="959px" data-bottom-narrow="calc(80px + env(safe-area-inset-bottom))"></script>
</body>
</html>
'''


def page_h(current: str, heading_id: str, heading: str, lede: str) -> str:
    return f'''<section class="page-h"><div class="wrap">
<p class="crumb"><a href="{href(current, "index", "hollis-creek-eye-care")}">Hollis Creek Eye Care</a></p>
<h1 id="{heading_id}">{heading}</h1>
<p class="lede prose">{lede}</p>
</div></section>'''


FRAMES = [
    ("metal", "#5c6b73", "Willow", "Thin round metal"),
    ("acetate", "#a15c2a", "Lantern", "Warm acetate, slight lift at the brow"),
    ("sun", "#1c1c1c", "Creek", "Dark round sun lenses"),
    ("kids", "#2f6f4e", "Pine", "Flexible kids' frame"),
    ("metal", "#8a8478", "Birch", "Light rectangular metal"),
    ("acetate", "#6b3f55", "Amber", "Smaller acetate for narrow faces"),
    ("sun", "#3d4a55", "Slate", "Navigator sun frame"),
    ("kids", "#c47b3a", "Moss", "Kids' frame with a spring hinge"),
]


def glasses(color: str) -> str:
    return (
        f'<svg viewBox="0 0 200 88" aria-hidden="true"><rect x="10" y="22" width="68" height="42" rx="14" fill="none" stroke="{color}" stroke-width="6"/>'
        f'<rect x="122" y="22" width="68" height="42" rx="14" fill="none" stroke="{color}" stroke-width="6"/>'
        f'<path d="M78 43h44M10 36H4M190 36h6" stroke="{color}" stroke-width="6" fill="none"/></svg>'
    )


def services_body(current: str) -> str:
    return page_h(
        current,
        "services",
        "Services",
        "Exams, urgent eye problems, glasses, and contacts. This fictional office does not take walk-in surgery and does not sell its patient list.",
    ) + f'''
<div class="wrap" data-section style="padding-bottom:48px">
<section class="blk" style="padding-top:12px">
<h2 id="eye-exams">Eye exams</h2>
<div class="prose"><p>A comprehensive exam here checks the prescription, how the eyes move and focus together, the pressure inside the eye, and the health of the front and back of the eye. Many conditions that threaten sight do not announce themselves with blur, so the exam is not only a glasses check.</p>
<p>Plan on about 45 minutes. Bring the glasses and contacts you actually wear, and the names of any eye drops. Dilation is common; the office will say so before the drops go in, and distance vision can stay blurry for a few hours.</p></div>
</section>
<section class="blk">
<h2 id="emergency-care">Emergency care</h2>
<div class="prose"><p>Call {PHONE} the same day for a painful red eye, a sudden shower of floaters or flashes, a curtain across the vision, or something that is still in the eye. If the office is closed, the recording says where to go. Chemical burns and penetrating injuries go to the emergency department, not to a routine slot.</p>
<p><a href="{href(current, "appointment", "request-an-appointment")}">Request an appointment</a> is for routine visits. It is the wrong tool when minutes matter.</p></div>
</section>
<section class="blk">
<h2 id="glasses-and-contacts">Glasses and contacts</h2>
<div class="prose"><p>The optical has a short wall of frames, not a warehouse. Jules Park, the optician, measures the current pair before recommending a new one: bridge fit, where the lens sits, and whether the prescription will be thick at the edge.</p>
<p>Contact lens fittings are separate from the glasses exam. A new wearer leaves with teaching on insertion, removal, and how long a lens may stay in. An old wearer whose eyes are dry or red may be asked to change the lens type rather than reorder the same box.</p>
<p>See the <a href="{href(current, "gallery", "gallery")}">Gallery</a> for the sample frames drawn for this demo.</p></div>
</section>
<section class="blk">
<h2 id="eye-conditions">Eye conditions</h2>
<div class="prose"><p>The doctors monitor dry eye, glaucoma suspicion, cataracts, and macular changes, and they refer out when a condition needs a surgeon or a retinal specialist. Monitoring means repeating the same measurements over time. It is not a promise to treat every disease inside this office.</p></div>
</section>
<section class="blk">
<h2 id="childrens-eye-exams">Children's eye exams</h2>
<div class="prose"><p>Children can be examined even when they do not know the alphabet. The visit looks for a prescription that could interfere with school, an eye that turns, and whether the two eyes are working as a pair. The first exam is recommended before first grade unless a pediatrician or a parent sees a turn, a droop, or a lot of squinting sooner.</p></div>
</section>
<section class="blk">
<h2 id="myopia-management">Myopia management</h2>
<div class="prose"><p>For a child whose nearsightedness is getting stronger each year, the doctors discuss options that aim to slow that change, including special contact lenses and eyedrops used at a low dose. Glasses that only correct today's blur do not do that job. The choice depends on the child's age, prescription, and whether they can handle the daily routine.</p></div>
</section>
</div>'''


def index_body() -> str:
    hero = picture(
        "hero",
        [640, 960, 1280],
        1280,
        720,
        "Empty exam room with a phoropter and slit lamp. Generated for this fictional office. No people.",
        priority=True,
        sizes="100vw",
        eager=True,
    )
    frames = picture(
        "frames",
        [640, 960],
        960,
        720,
        "Three unbranded pairs of glasses on a wood table. Generated for this demo. No people and no logos.",
        eager=True,
    )
    shop = picture(
        "shop",
        [640, 1120],
        1120,
        630,
        "Brick storefront with a plain green awning and glasses in the window. Generated for this demo. No readable sign and no people.",
        eager=True,
    )
    waiting = picture("waiting", [640, 960, 1280], 1280, 960, "Empty waiting room with mustard and teal chairs and a terracotta wall. Generated for this fictional office. No people.", eager=True)
    framewall = picture("framewall", [640, 960, 1280], 1280, 960, "Unbranded eyeglasses on a lit sage wall, plus three pairs on a wood table. Generated for this demo. No people and no logos.", eager=True)
    kids = picture("kids", [640, 960, 1280], 1280, 960, "Empty children\'s exam room with coral and blue walls, a teal chair, and a basket of blocks. Generated for this demo. No people.", eager=True)
    contacts = picture("contacts", [640, 960, 1280], 1280, 960, "Unmarked contact lens cases, a small mirror, and a blank bottle on a white counter. Generated for this demo. No people and no brand names.", eager=True)
    return f'''<section class="hero" data-hero>
<div class="hero__media">{hero}</div>
<div class="wrap split hero-grid">
<div>
<p class="eyebrow">Fictional practice · Hollis Creek, Indiana</p>
<h1 id="hollis-creek-eye-care">Hollis Creek Eye Care</h1>
<p class="lede">Eye exams, glasses, and contacts a few minutes from Lantern Street. Call, or ask for a routine visit. This is a concept site, not a real clinic.</p>
<div class="acts">
<a class="btn" href="#request-an-appointment">Request an appointment</a>
<a class="btn ghost" href="tel:{TEL}">Call {PHONE}</a>
</div>
</div>
<div class="today"><div>{status_block()}
<p class="hours-short">Mon and Wed 8:30 AM to 5:30 PM. Tue and Thu 8:30 AM to 7:00 PM. Fri 8:30 AM to 3:00 PM. Sat 8:30 AM to noon. Closed Sunday.</p>
<p style="margin:12px 0 0">18 Lantern Street, Hollis Creek, IN 46000</p>
<p style="margin:8px 0 0"><a href="#visit">Visit</a></p>
</div></div>
</div></section>
<div class="quick"><div class="wrap"><ul>
<li><a href="services.html#eye-exams">Eye exams</a><span>Prescription and eye health</span></li>
<li><a href="services.html#emergency-care">Emergency care</a><span>Call the same day</span></li>
<li><a href="services.html#glasses-and-contacts">Glasses and contacts</a><span>A short frame wall</span></li>
<li><a href="services.html#childrens-eye-exams">Children's eye exams</a><span>Before the alphabet</span></li>
</ul></div></div>
<section class="blk"><div class="wrap">
<div class="split intro"><h2 id="services">Services</h2>
<p class="prose">Most weeks are routine exams and eyewear. Urgent problems are seen by phone first, so the schedule can actually fit them. <a href="services.html#eye-conditions">Eye conditions</a> and <a href="services.html#myopia-management">Myopia management</a> are part of the same practice.</p></div>
<div class="svc-cards">
<article><div class="pic">{waiting}</div><div class="body"><h3><a href="services.html#eye-exams">Eye exams</a></h3><p>Prescription and eye health, in a room with no one else in the photo. The picture is the waiting room generated for this demo.</p></div></article>
<article class="tone"><div class="body"><h3><a href="services.html#emergency-care">Emergency care</a></h3><p>Sudden vision loss, a chemical in the eye, or a penetrating injury: call <a href="tel:911">911</a>. Other urgent problems start with a phone call to the office.</p></div></article>
<article><div class="pic">{framewall}</div><div class="body"><h3><a href="services.html#glasses-and-contacts">Glasses and contacts</a></h3><p>A short frame wall and contact lens fittings. No brand logos on the wall or in the photo.</p></div></article>
<article><div class="pic">{kids}</div><div class="body"><h3><a href="services.html#childrens-eye-exams">Children's eye exams</a></h3><p>Before the alphabet, and on the school's schedule after that. No child is pictured.</p></div></article>
</div>
</div></section>
<section class="blk alt"><div class="wrap">
<div class="split intro"><h2 id="gallery">Gallery</h2>
<p>Generated rooms and a frame wall, plus drawings of sample frames. There are no patient photos.</p></div>
<p><a href="gallery.html#gallery">Gallery</a></p>
<div class="photo-grid">
<figure class="photo">{framewall}<figcaption>Frame wall generated for this demo. Unbranded glasses only.</figcaption></figure>
<figure class="photo">{frames}<figcaption>Still life of three unbranded pairs. Generated for this demo.</figcaption></figure>
<figure class="photo">{waiting}<figcaption>Waiting room generated for this demo. No people.</figcaption></figure>
<figure class="photo">{contacts}<figcaption>Contact lens still life. Blank bottle, no brand names.</figcaption></figure>
</div>
</div></section>
<section class="blk"><div class="wrap">
<div class="split intro"><h2 id="our-team">Our team</h2>
<p>Two optometrists and one optician. Portraits are initials, not photographs of real people. <a href="team.html#our-team">Our team</a></p></div>
<div class="person"><div class="mono" aria-hidden="true">ME</div><div><h3>Mara Ellison, OD</h3><p class="role">Optometrist</p><p>Sees patients Monday through Friday. Refers cataract and retinal surgery out.</p></div></div>
<div class="person"><div class="mono" aria-hidden="true">CA</div><div><h3>Chris Adelman, OD</h3><p class="role">Optometrist</p><p>Tuesday and Thursday, including the evening clinics.</p></div></div>
</div></section>
<section class="blk alt"><div class="wrap">
<div class="split intro"><h2 id="google-reviews">Google reviews</h2>
<p>Four fictional samples, marked as samples. This page does not load a Google widget and does not use anyone's real review. <a href="reviews.html#google-reviews">Google reviews</a></p></div>
<div class="reviews">
<article class="review"><span class="sample">Sample</span><h3>Priya N.</h3><p>They told me which part of the visit was the vision plan and which part was medical insurance before I ordered contacts.</p></article>
<article class="review"><span class="sample">Sample</span><h3>Owen H.</h3><p>I was seen the same week for a red eye. They also said, plainly, when a red eye should go to the emergency department instead.</p></article>
</div>
</div></section>
<section class="blk"><div class="wrap">
<h2 id="faq">FAQ</h2>
<div class="faq prose">
<details><summary>How often should I have an eye exam?</summary><p>Adults with no new symptoms often come every one to two years. People with diabetes, glaucoma, or a changing prescription come on the schedule the doctor writes down. Children are seen before first grade, then as the school or the doctor asks.</p></details>
<details><summary>Do you take walk-ins?</summary><p>Urgent problems start with a phone call so the office can hold time. Routine exams are scheduled. Saturday is a short morning clinic, not an open house.</p></details>
<details><summary>Will my eyes be dilated?</summary><p>Often, yes. The doctor says so before the drops, and you may want a driver if your distance vision is your only pair of eyes for the highway.</p></details>
<details><summary>Is the new patient form a PDF?</summary><p>No. The questions are on a page in the browser. On this demo they stay on your device and are cleared when you finish. A real office would complete them inside a patient portal. <a href="health-history.html#new-patient-form">New patient form</a></p></details>
</div>
</div></section>
<section class="blk alt"><div class="wrap">
<h2 id="blog">Blog</h2>
<ul class="posts">
<li><a href="exam-check.html#what-we-check-in-a-comprehensive-eye-exam">What we check in a comprehensive eye exam</a><span>12 Oct 2026</span></li>
<li><a href="stale-prescription.html#when-a-glasses-prescription-goes-stale">When a glasses prescription goes stale</a><span>3 Jun 2026</span></li>
<li><a href="comfortable-frames.html#frames-that-stay-comfortable">Frames that stay comfortable</a><span>18 Mar 2026</span></li>
</ul>
</div></section>
<section class="blk" id="request-an-appointment"><div class="wrap split intro">
<div><h2>Request an appointment</h2>
<p>Routine requests only. The form on the next page does not send what you type. For a same-day problem, call.</p>
<p><a class="btn" href="appointment.html#request-an-appointment">Request an appointment</a></p></div>
<div class="er"><p style="margin:0"><strong>911</strong> for chemical burns, a penetrating injury, or sudden vision loss. Do not wait on a form.</p></div>
</div></section>
<section class="blk alt"><div class="wrap split intro">
<div><h2 id="visit">Visit</h2>
<p>18 Lantern Street, Hollis Creek, IN 46000. Street parking is along Lantern Street. The door is at grade. <a href="contact.html#contact">Contact</a></p>
{status_block()}
</div>
<figure class="photo">{shop}<figcaption>Generated storefront. The awning has no name on it because this practice is fictional.</figcaption></figure>
</div></section>'''


# The home page has two status blocks with the same id. That's invalid.
# I'll only put the script target on the hero and a plain table on visit.
# Fix index_body: second status_block should not duplicate id.
# I'll change status_block to accept an argument.


def index_body_fixed() -> str:
    html = index_body()
    # Second occurrence should not repeat the id used by site.js.
    first, second = html.split('id="open-status"', 1)
    second = second.replace('id="open-status"', 'data-hours-copy="1"', 1)
    return first + 'id="open-status"' + second


def gallery_body(current: str) -> str:
    cards = []
    for kind, color, name, blurb in FRAMES:
        cards.append(
            f'<article class="frame" data-kind="{kind}">{glasses(color)}<p><b>{name}</b><br>{blurb}</p></article>'
        )
    photo = picture(
        "frames",
        [640, 960],
        960,
        720,
        "Three unbranded pairs of glasses on a wood table. Generated for this demo.",
    )
    wall = picture(
        "framewall",
        [640, 960, 1280],
        1280,
        960,
        "Unbranded eyeglasses on a lit sage wall. Generated for this demo. No people and no logos.",
    )
    waiting = picture(
        "waiting",
        [640, 960, 1280],
        1280,
        960,
        "Empty waiting room with mustard and teal chairs. Generated for this demo. No people.",
    )
    kids = picture(
        "kids",
        [640, 960, 1280],
        1280,
        960,
        "Empty children's exam room. Generated for this demo. No people.",
    )
    contacts = picture(
        "contacts",
        [640, 960, 1280],
        1280,
        960,
        "Unmarked contact lens still life. Generated for this demo.",
    )
    return page_h(
        current,
        "gallery",
        "Gallery",
        "A short frame board for the fictional optical. The drawings are original. The photographs were generated for this demo. No patient is pictured.",
    ) + f'''<div class="wrap" data-section style="padding-bottom:48px">
<div class="filters" role="group" aria-label="Frame types">
<button type="button" data-filter="all" aria-pressed="true">All frames</button>
<button type="button" data-filter="metal" aria-pressed="false">Metal</button>
<button type="button" data-filter="acetate" aria-pressed="false">Acetate</button>
<button type="button" data-filter="sun" aria-pressed="false">Sun</button>
<button type="button" data-filter="kids" aria-pressed="false">Kids</button>
</div>
<div class="frames">{"".join(cards)}</div>
<div class="photo-grid" style="margin-top:22px">
<figure class="photo">{wall}<figcaption>Frame wall generated for this demo. Unbranded glasses only.</figcaption></figure>
<figure class="photo">{photo}<figcaption>Generated still life of unbranded frames.</figcaption></figure>
<figure class="photo">{waiting}<figcaption>Waiting room generated for this demo. No people.</figcaption></figure>
<figure class="photo">{kids}<figcaption>Children's exam room generated for this demo. No people.</figcaption></figure>
<figure class="photo">{contacts}<figcaption>Contact lens still life. Blank bottle, no brand names.</figcaption></figure>
<figure class="photo">{picture("shop", [640, 1120], 1120, 630, "Brick storefront with a plain green awning. Generated for this demo.")}<figcaption>Generated storefront. The awning has no name on it.</figcaption></figure>
</div>
</div>'''


def team_body(current: str) -> str:
    return page_h(
        current,
        "our-team",
        "Our team",
        "Fictional clinicians. Initials stand in for portraits so this demo never uses a real person's face.",
    ) + '''<div class="wrap" data-section style="padding-bottom:56px">
<article class="person"><div class="mono" aria-hidden="true">ME</div><div>
<h2>Mara Ellison, OD</h2><p class="role">Optometrist</p>
<p>Finished optometry training in 2014 and has seen patients in Hollis Creek since 2016. Member of the American Optometric Association. Exams, glaucoma suspicion, and dry eye. Cataract and retinal surgery are referred.</p></div></article>
<article class="person"><div class="mono" aria-hidden="true">CA</div><div>
<h2>Chris Adelman, OD</h2><p class="role">Optometrist</p>
<p>Tuesday and Thursday, including both evening clinics. Contact lens fittings and myopia management for children.</p></div></article>
<article class="person"><div class="mono" aria-hidden="true">JP</div><div>
<h2>Jules Park</h2><p class="role">Optician</p>
<p>Adjusts frames, measures pupillary distance, and orders lenses. Will tell you when last year's pair can be worn a little longer.</p></div></article>
</div>'''


def insurance_body(current: str) -> str:
    return page_h(
        current,
        "insurance",
        "Insurance",
        "A sample list for this fictional office. A real desk would check the plan in front of you. Names of well-known plans are examples, not a copied roster from any one practice.",
    ) + f'''<div class="wrap" data-section style="padding-bottom:56px">
<div class="prose">
<p>Vision plans and medical insurance pay for different things. A vision plan often helps with the refraction and a frame allowance. Medical insurance is what usually applies when the visit is about disease, such as diabetes, glaucoma, or an injury. The person at the desk can say which one they expect to bill. That answer can change after the doctor sees you.</p>
<ul>
<li>VSP</li>
<li>EyeMed</li>
<li>Medicare, for medical eye care that Medicare covers</li>
<li>Indiana Medicaid vision benefits, when the patient is enrolled</li>
</ul>
<p>If your plan is not on this list, call {PHONE} before you come. Out-of-network benefits are the plan's rules, not a promise from this page.</p>
<h2 id="payment">Payment</h2>
<p>Cards, HSA and FSA cards, and checks. The optical takes payment when the glasses are ordered. An exam copay, if there is one, is collected at the visit. This demo does not run a payment form and does not store card numbers.</p>
</div>
</div>'''


def reviews_body(current: str) -> str:
    quotes = [
        ("Priya N.", "They told me which part of the visit was the vision plan and which part was medical insurance before I ordered contacts."),
        ("Owen H.", "I was seen the same week for a red eye. They also said, plainly, when a red eye should go to the emergency department instead."),
        ("Helen Cho", "The optician measured the glasses I walked in with before suggesting a different frame size."),
        ("Marcus Hale", "Saturday morning was the only time I could bring my son. The visit started on time."),
    ]
    blocks = "\n".join(
        f'<article class="review"><span class="sample">Sample</span><h2>{name}</h2><p>{text}</p></article>'
        for name, text in quotes
    )
    return page_h(
        current,
        "google-reviews",
        "Google reviews",
        "These four reviews were written for the demo. They are not from Google, not from a review widget, and not from any real patient. The link in the navigation is this page.",
    ) + f'<div class="wrap" data-section style="padding-top:8px;padding-bottom:56px"><p class="demo-note">Sample Google-style reviews for a fictional practice. Nothing here was scraped from a live listing.</p>{blocks}</div>'


def blog_body(current: str) -> str:
    return page_h(
        current,
        "blog",
        "Blog",
        "Three short notes from the fictional office. They are general education, not a diagnosis.",
    ) + '''<div class="wrap" data-section style="padding-bottom:56px"><ul class="posts">
<li><a href="exam-check.html#what-we-check-in-a-comprehensive-eye-exam">What we check in a comprehensive eye exam</a><span>12 Oct 2026 · About a 4 minute read</span></li>
<li><a href="stale-prescription.html#when-a-glasses-prescription-goes-stale">When a glasses prescription goes stale</a><span>3 Jun 2026 · About a 3 minute read</span></li>
<li><a href="comfortable-frames.html#frames-that-stay-comfortable">Frames that stay comfortable</a><span>18 Mar 2026 · About a 3 minute read</span></li>
</ul></div>'''


def post(current, heading_id, heading, date, paragraphs, figure=""):
    body = "\n".join(f"<p>{p}</p>" for p in paragraphs)
    return page_h(current, heading_id, heading, date) + f'<div class="wrap" data-section style="padding-bottom:56px"><div class="prose">{figure}{body}<p><a href="blog.html#blog">Blog</a></p></div></div>'


def contact_body(current: str) -> str:
    shop = picture(
        "shop",
        [640, 1120],
        1120,
        630,
        "Brick storefront with a plain green awning. Generated for this demo. No people.",
    )
    return page_h(
        current,
        "contact",
        "Contact",
        "Call for urgent problems and for anything you would rather not type. This page has no message form, so a symptom never lands in an inbox from here.",
    ) + f'''<div class="wrap" data-section style="padding-bottom:56px">
<div class="split intro">
<div class="prose">
<p>Phone <a href="tel:{TEL}">{PHONE}</a><br>Fax (463) 555-0149</p>
<p>18 Lantern Street<br>Hollis Creek, IN 46000</p>
{hours_table()}
<p>A real practice that wants a contact form for non-clinical questions can host one. Medical details belong in the record, not in a public email form. Use the <a href="{href(current, "appointment", "request-an-appointment")}">Request an appointment</a> page for routine scheduling, and the phone for everything clinical.</p>
</div>
<div><h2 id="visit">Visit</h2>
<figure class="photo">{shop}<figcaption>Generated storefront for the fictional office.</figcaption></figure>
<p>The door is at grade. Street parking is on Lantern Street. There is no public garage in this made-up town.</p></div>
</div></div>'''


def appointment_body(current: str) -> str:
    return page_h(
        current,
        "request-an-appointment",
        "Request an appointment",
        "Tell the fictional desk what kind of routine visit you want. This control does not submit. A real office would hand the request to a scheduling system covered by a business associate agreement.",
    ) + f'''<div class="wrap" data-section style="padding-top:12px;padding-bottom:56px"><div class="split intro">
<div>
<p class="demo-note" id="appt-note"><b>Nothing you type is sent or saved.</b> There is no form action, no email, and no account. Closing the page drops the text. Please do not put symptoms or a medical history in a scheduling box. Call {PHONE} if the problem is urgent.</p>
<div id="appt-ui" style="margin-top:18px">
<div class="fld"><label for="appt-name">Name</label><input id="appt-name" name="name" type="text" autocomplete="name"></div>
<div class="fld"><label for="appt-phone">Phone</label><input id="appt-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" aria-describedby="appt-err"></div>
<fieldset class="fld"><legend>Visit type</legend>
<label class="check"><input type="radio" name="visit" value="Exam"> Comprehensive eye exam</label>
<label class="check"><input type="radio" name="visit" value="Contacts"> Contact lens fitting</label>
<label class="check"><input type="radio" name="visit" value="Glasses"> Glasses adjustment or new frames</label>
</fieldset>
<div class="cols-2">
<div class="fld"><label for="appt-day">Day</label><select id="appt-day"><option>First open</option><option>Monday</option><option>Tuesday</option><option>Wednesday</option><option>Thursday</option><option>Friday</option><option>Saturday morning</option></select></div>
<div class="fld"><label for="appt-time">Time of day</label><select id="appt-time"><option>Any</option><option>Morning</option><option>Afternoon</option><option>Tue or Thu evening</option></select></div>
</div>
<button class="btn" type="button" id="appt-finish">Finish on this device</button>
<p class="err" id="appt-err" role="alert"></p>
<div class="done" id="appt-done" hidden tabindex="-1"><h2>Nothing was sent</h2><p>On a real site the front desk would get this request inside a system that has an agreement to protect scheduling details. This demo cleared the fields and kept no copy.</p>
<p><a href="{href(current, "index", "hollis-creek-eye-care")}">Hollis Creek Eye Care</a></p></div>
</div>
</div>
<aside>
<div class="er"><p style="margin:0"><strong>If this is an emergency, call <a href="tel:911">911</a>.</strong> Do not use this page for a chemical burn, a penetrating injury, or sudden vision loss.</p></div>
<p style="margin-top:16px">Already been seen? The <a href="{href(current, "health-history", "new-patient-form")}">New patient form</a> is the history questionnaire, and it also stays on this device.</p>
</aside>
</div></div>'''


def history_body(current: str) -> str:
    return page_h(
        current,
        "new-patient-form",
        "New patient form",
        "A digital history, shown as a layout. It is not a file you can mail in, and this public demo is not the place a real answer should be stored.",
    ) + f'''<div class="wrap" data-section style="padding-top:8px;padding-bottom:56px">
<div class="prose">
<div class="demo-note"><b>Nothing you type is sent or saved.</b> The fields are not inside a form that can submit. This page does not email, does not call a server, and does not write the answers to storage. When you finish, the script clears the fields. With JavaScript off, the button does nothing and the text still never leaves the browser.</div>
<h2 id="how-a-real-office-collects-this">How a real office collects this</h2>
<p>A covered health care provider that conducts standard electronic transactions, such as claims, has to protect protected health information. History answers tied to a name are that kind of information. The pattern this demo is illustrating:</p>
<ul>
<li>The patient completes the history inside a patient portal or EHR, not in a public page that posts to ordinary web mail.</li>
<li>The portal vendor that creates, receives, or stores those answers has a business associate agreement. See 45 CFR 164.502(e) and 164.504(e).</li>
<li>The connection uses transmission security. Encryption in transit is the usual way to meet the addressable encryption specification in 45 CFR 164.312(e) when answers cross the internet. HHS has said the Security Rule allows e-PHI on an open network only when it is adequately protected (access control, integrity, and transmission security).</li>
<li>The site posts its Notice of Privacy Practices. A direct-treatment provider gives the notice no later than the first visit and, except in an emergency, makes a good-faith effort to get a written acknowledgment. See 45 CFR 164.520(c).</li>
<li>The questions stay within what treatment needs. The minimum-necessary standard in 45 CFR 164.502(b) has exceptions for treatment, but a marketing page still should not collect a history it has no reason to hold.</li>
</ul>
<p>This GitHub Pages host is not that portal. Treating it as one would be a design failure, not a legal finding that the host is a covered entity. The sample notice is on <a href="{href(current, "privacy", "notice-of-privacy-practices")}">Notice of privacy practices</a>. It is a demonstration of the topics a notice has to cover. It is not a notice in effect for a real practice.</p>
<div id="history-ui">
<h2>About you</h2>
<div class="cols-2">
<div class="fld"><label for="hx-name">Patient name</label><input id="hx-name" type="text" autocomplete="off"></div>
<div class="fld"><label for="hx-dob">Date of birth</label><input id="hx-dob" type="date" autocomplete="off"></div>
</div>
<div class="cols-2">
<div class="fld"><label for="hx-phone">Phone</label><input id="hx-phone" type="tel" autocomplete="off"></div>
<div class="fld"><label for="hx-email">Email <span class="hint">optional, and not a place to send records from this demo</span></label><input id="hx-email" type="email" autocomplete="off"></div>
</div>
<h2>Eyes</h2>
<fieldset class="fld"><legend>Check any that apply</legend>
<label class="check"><input type="checkbox" autocomplete="off"> Dry eye</label>
<label class="check"><input type="checkbox" autocomplete="off"> Glaucoma or high eye pressure</label>
<label class="check"><input type="checkbox" autocomplete="off"> Cataract</label>
<label class="check"><input type="checkbox" autocomplete="off"> Eye surgery</label>
<label class="check"><input type="checkbox" autocomplete="off"> Eye injury</label>
<label class="check"><input type="checkbox" autocomplete="off"> An eye that turns</label>
</fieldset>
<h2>Other health</h2>
<fieldset class="fld"><legend>The doctor asks because these change the exam</legend>
<label class="check"><input type="checkbox" autocomplete="off"> Diabetes</label>
<label class="check"><input type="checkbox" autocomplete="off"> High blood pressure</label>
<label class="check"><input type="checkbox" autocomplete="off"> Thyroid disease</label>
<label class="check"><input type="checkbox" autocomplete="off"> Pregnant or nursing</label>
</fieldset>
<div class="fld"><label for="hx-meds">Medicines and drops</label><textarea id="hx-meds" autocomplete="off"></textarea></div>
<div class="fld"><label for="hx-allergy">Allergies</label><textarea id="hx-allergy" autocomplete="off"></textarea></div>
<h2>Family eyes</h2>
<fieldset class="fld"><legend>Parents or siblings</legend>
<label class="check"><input type="checkbox" autocomplete="off"> Glaucoma</label>
<label class="check"><input type="checkbox" autocomplete="off"> Macular degeneration</label>
</fieldset>
<div class="fld"><label for="hx-work">Work and screen time</label>
<select id="hx-work" autocomplete="off"><option value="">Choose one</option><option>Mostly outdoors</option><option>Desk, under 4 hours on a screen</option><option>Desk, 4 hours or more on a screen</option><option>Driving</option><option>School</option></select></div>
<fieldset class="fld"><legend>Notice acknowledgment</legend>
<label class="check"><input id="ack" type="checkbox" autocomplete="off"> I have read the sample notice on this demo. A real office would ask for this acknowledgment and keep the record of it. This page does not.</label>
<p class="hint">The box starts unchecked. That is deliberate. A buried sentence does not count as asking.</p>
</fieldset>
<button class="btn" type="button" id="history-finish">Finish on this device</button>
<p class="err" id="history-err" role="alert"></p>
<div class="done" id="history-done" hidden tabindex="-1"><h2>Nothing was sent</h2>
<p>The fields were cleared in the browser. No server received them, and this page has nowhere to store them. In a real practice you would be inside the portal, the acknowledgment would be kept with the record, and the history would be available to the doctor at the visit.</p></div>
</div>
</div>
</div>'''


def privacy_body(current: str) -> str:
    return page_h(
        current,
        "notice-of-privacy-practices",
        "Notice of privacy practices",
        "A demonstration of the topics 45 CFR 164.520 requires a real notice to cover. This is not a notice in effect for a real covered entity, and it is not legal advice.",
    ) + f'''<div class="wrap" data-section style="padding-bottom:64px">
<div class="prose">
<p class="demo-note">Sample notice for the fictional practice Hollis Creek Eye Care. Effective date of this sample text: December 2, 2026, the day it was published in this demo. A real notice's effective date cannot be earlier than the day that notice is published.</p>
<p class="npp-required">THIS NOTICE DESCRIBES HOW MEDICAL INFORMATION ABOUT YOU MAY BE USED AND DISCLOSED AND HOW YOU CAN GET ACCESS TO THIS INFORMATION. PLEASE REVIEW IT CAREFULLY.</p>
<p>That header is required text for a real notice under 45 CFR 164.520(b)(1)(i). It is printed here so the demo shows the real sentence. It does not turn this page into a notice you can rely on for care.</p>
<h2>Uses without a separate authorization</h2>
<p><b>Treatment.</b> The doctor may share exam findings with another clinician who is treating you, for example the surgeon who will remove a cataract.</p>
<p><b>Payment.</b> The office may send the diagnosis that supports a claim to the plan that is paying for the visit.</p>
<p><b>Health care operations.</b> The office may use a chart in a quality review of whether dilation was offered when the record said it should be.</p>
<p>Other uses and disclosures permitted or required by the Privacy Rule, such as certain public-health reports or disclosures required by law, can be made without an authorization. Uses that need an authorization under 45 CFR 164.508, including most marketing and the sale of protected health information, are not done from this sample practice unless you sign an authorization. You may revoke that authorization in writing, except where the office has already acted on it.</p>
<p>This fictional office does not use health information for fundraising, is not a health plan, and does not create or receive substance-use-disorder records covered by 42 CFR Part 2. A real practice that does any of those things has extra sentences the rule requires. Leaving them off here is because the fiction does not do those things, not because the sentences are optional for someone who does.</p>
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
<p>You may complain to the privacy officer below, and to the U.S. Department of Health and Human Services, if you believe your privacy rights were violated. A real office may not retaliate for a complaint. The public filing page is <a href="https://www.hhs.gov/hipaa/filing-a-complaint/index.html">How to file a health information privacy or security complaint</a>.</p>
<h2>Contact</h2>
<p>Privacy officer, Hollis Creek Eye Care, 18 Lantern Street, Hollis Creek, IN 46000, {PHONE}. This person is fictional, like the practice.</p>
<h2>What this demo itself does</h2>
<p>The public pages do not collect protected health information. The new-patient questions cannot be posted. There is no analytics script and no advertising pixel that could receive what you type. That is how this demo stays out of the business of holding medical records. It is not a claim that a static website is "HIPAA certified." Certification of that kind is not what the rule provides.</p>
<p>A final rule published at 91 FR 74848 on November 19, 2026, revises parts of the Privacy Rule, including the notice. It is effective January 19, 2027, with a compliance date of July 19, 2027. This sample follows the notice requirements in effect on December 2, 2026. A real office would read that rule before the compliance date rather than treat this page as the update.</p>
</div>
</div>'''


def accessibility_body(current: str) -> str:
    return page_h(
        current,
        "accessibility",
        "Accessibility",
        "What this demo actually does, and where to call if a page gets in the way. There is no trouble-report form, so a health detail is not the price of reporting a barrier.",
    ) + f'''<div class="wrap" data-section style="padding-bottom:56px">
<div class="prose">
<p>Pages use one main region, a skip link, visible focus, and labels on the fields. Text on the photo hero is white over a dark green scrim, checked at 4.5:1. The frame gallery filters with buttons, so choosing Metal does not load a new page. Motion is limited when the browser asks for less motion.</p>
<p>Photographs have a stated width and height. Frame drawings are labeled in text under the picture, and the drawing itself is hidden from assistive technology so the name is not read twice.</p>
<p>This page does not claim a finished WCAG audit, and it does not claim conformance at a level. If something blocks you, call {PHONE}. That is a phone call, not a form.</p>
<p><a href="{href(current, "contact", "contact")}">Contact</a></p>
</div>
</div>'''


def not_found() -> str:
    return layout(
        "missing",
        "Page not found | Hollis Creek Eye Care",
        "This fictional eye-care demo has no page at that address.",
        '''<div class="page-h"><div class="wrap"><h1 id="page-not-found">Page not found</h1>
<p class="lede">That address is not on this demo.</p>
<p><a href="index.html#hollis-creek-eye-care">Hollis Creek Eye Care</a></p></div></div>''',
    )


PAGES = {
    "index": (
        "Hollis Creek Eye Care | Fictional optometry demo",
        "Fictional Hollis Creek Eye Care demo: exams, glasses, contacts, a blog, sample reviews, and a patient history that is not submitted.",
        None,
    ),
}


def main() -> None:
    pages = {
        "index": layout(
            "index",
            "Hollis Creek Eye Care | Fictional optometry demo",
            "Fictional Hollis Creek Eye Care demo: exams, glasses, contacts, a blog, sample reviews, and a patient history that is not submitted.",
            index_body_fixed(),
            extra_head='<meta property="og:title" content="Hollis Creek Eye Care">\n'
            '<meta property="og:description" content="Fictional optometry demo. Exams, glasses, and a history form that is not submitted.">\n'
            f'<meta property="og:image" content="{ORIGIN}/img/hero-960.webp">\n'
            '<meta property="og:type" content="website">\n',
        ),
        "services": layout(
            "services",
            "Services | Hollis Creek Eye Care",
            "Eye exams, emergency eye care, glasses, contacts, and children's visits at a fictional Hollis Creek practice.",
            services_body("services"),
        ),
        "gallery": layout(
            "gallery",
            "Gallery | Hollis Creek Eye Care",
            "Sample frames for a fictional optical. Drawings and one generated still life. No patient photos.",
            gallery_body("gallery"),
        ),
        "team": layout(
            "team",
            "Our team | Hollis Creek Eye Care",
            "Fictional optometrists and an optician at Hollis Creek Eye Care.",
            team_body("team"),
        ),
        "insurance": layout(
            "insurance",
            "Insurance | Hollis Creek Eye Care",
            "Sample vision and medical coverage notes for a fictional eye-care office.",
            insurance_body("insurance"),
        ),
        "reviews": layout(
            "reviews",
            "Google reviews | Hollis Creek Eye Care",
            "Fictional sample reviews for Hollis Creek Eye Care. Not from Google and not from real patients.",
            reviews_body("reviews"),
        ),
        "blog": layout(
            "blog",
            "Blog | Hollis Creek Eye Care",
            "Short eye-care notes from a fictional Hollis Creek practice.",
            blog_body("blog"),
        ),
        "exam-check": layout(
            "exam-check",
            "What we check in a comprehensive eye exam | Hollis Creek Eye Care",
            "What a comprehensive exam at the fictional Hollis Creek office is built to look at.",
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
            "Signs a glasses prescription may be out of date, from a fictional eye-care office.",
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
            "How the fictional Hollis Creek optical thinks about frame fit.",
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
                ],
                figure=picture(
                    "frames",
                    [640, 960],
                    960,
                    720,
                    "Unbranded glasses on a wood table, generated for this demo.",
                ),
            ),
        ),
        "contact": layout(
            "contact",
            "Contact | Hollis Creek Eye Care",
            "Phone, hours, and location for fictional Hollis Creek Eye Care. No message form.",
            contact_body("contact"),
        ),
        "appointment": layout(
            "appointment",
            "Request an appointment | Hollis Creek Eye Care",
            "Request a routine visit at fictional Hollis Creek Eye Care. The page does not send what you type.",
            appointment_body("appointment"),
        ),
        "health-history": layout(
            "health-history",
            "New patient form | Hollis Creek Eye Care",
            "Digital new-patient history for a fictional eye-care office. Answers are not submitted or stored.",
            history_body("health-history"),
        ),
        "privacy": layout(
            "privacy",
            "Notice of privacy practices | Hollis Creek Eye Care",
            "Sample Notice of Privacy Practices for a fictional optometry practice. Not a notice you can rely on for real care.",
            privacy_body("privacy"),
        ),
        "accessibility": layout(
            "accessibility",
            "Accessibility | Hollis Creek Eye Care",
            "Accessibility notes for the fictional Hollis Creek Eye Care demo.",
            accessibility_body("accessibility"),
        ),
    }
    # Home has a heading "Request an appointment" but the id is on the section.
    # The link label must land on a heading with that exact text. Move the id.
    pages["index"] = pages["index"].replace(
        '<section class="blk" id="request-an-appointment"><div class="wrap split intro">\n<div><h2>Request an appointment</h2>',
        '<section class="blk"><div class="wrap split intro">\n<div><h2 id="request-an-appointment">Request an appointment</h2>',
    )
    # Home also links #request-an-appointment from the hero button. Good once id is on the h2.
    # But hero button uses #request-an-appointment and the heading text matches. Good.
    # Duplicate status: index_body_fixed handles it.
    # Visit on the home page: footer "Visit" uses href to contact#visit when current is index,
    # because footer() always points Visit at contact. Home also has h2 Visit.
    # The in-page "Visit" link in the hours card uses #visit and matches the home h2. Good.
    # Footer Visit from home goes to contact.html#visit. Also good.

    for name, html in pages.items():
        filename = "index.html" if name == "index" else f"{name}.html"
        (ROOT / filename).write_text(html, encoding="utf-8")
        print(filename, len(html))
    (ROOT / "404.html").write_text(not_found(), encoding="utf-8")
    urls = [ORIGIN + "/"] + [f"{ORIGIN}/{name}.html" for name in pages if name != "index"]
    body = "\n".join(f"  <url><loc>{u}</loc></url>" for u in urls)
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{body}\n</urlset>\n",
        encoding="utf-8",
    )
    (ROOT / "robots.txt").write_text(
        "User-agent: *\nAllow: /\n\nSitemap: "
        + ORIGIN
        + "/sitemap.xml\n",
        encoding="utf-8",
    )
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")


if __name__ == "__main__":
    main()
