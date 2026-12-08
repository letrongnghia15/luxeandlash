#!/usr/bin/env python3
"""Generates the static Luxe and Lash site into ../luxeandlash."""
import json, os, pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://letrongnghia15.github.io/luxeandlash/"   # change to https://theluxeandlash.com/ once the domain points here
NAME = "The Luxe and Lash"
PHONE_DISPLAY = "(425) 555-1234"   # TODO: real phone
PHONE_TEL = "+14255551234"
ADDR1, CITY, STATE, ZIP = "4629 168th St SW, Suite B", "Lynnwood", "WA", "98037"
ADDR = f"{ADDR1}, {CITY}, {STATE} {ZIP}"
MAPS = "https://maps.google.com/?q=4629%20168th%20St%20SW%2C%20Suite%20B%2C%20Lynnwood%2C%20WA%2098037"
BOOKSY = "https://booksy.com"      # TODO: the studio's own Booksy page
IG, FB, TT = "https://instagram.com/theluxeandlash", "https://facebook.com/theluxeandlash", "https://tiktok.com/@theluxeandlash"
FORM = "https://formspree.io/f/YOUR_FORM_ID"   # TODO: Formspree form id
HOURS = [("Tuesday – Friday", "10:00 am – 7:00 pm"), ("Saturday", "10:00 am – 6:00 pm"),
         ("Sunday", "11:00 am – 5:00 pm"), ("Monday", "Closed")]

ARROW = '<span aria-hidden="true">→</span>'
ICON = {
 "ig": '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".8" fill="currentColor"/></svg>',
 "fb": '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M15 3h-2.5A3.5 3.5 0 0 0 9 6.5V10H6v4h3v7h4v-7h3l1-4h-4V7a1 1 0 0 1 1-1h2z"/></svg>',
 "tt": '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M14 3v11.5a3.5 3.5 0 1 1-3.5-3.5M14 3c.5 2.5 2.5 4.5 5 4.5"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
 "clock": '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 "phone": '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>',
}

NAV = [("index.html", "Home"), ("services.html", "Services"), ("about.html", "About"), ("book.html", "Book"), ("contact.html", "Contact")]

LOGO = '<span class="logo-mark" aria-hidden="true">✦</span><span class="logo-text"><span>The Luxe</span><span>and Lash</span></span>'


def header(active):
    cur = ' aria-current="page"'
    links = "".join(f'<li><a href="{h}"{cur if h == active else ""}>{t}</a></li>' for h, t in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="container nav-wrap">
    <a class="logo" href="index.html" aria-label="{NAME} home">{LOGO}</a>
    <nav aria-label="Main"><ul class="nav-links" id="nav-links">{links}</ul></nav>
    <a class="btn btn-outline btn-sm nav-cta" href="book.html">Book Now</a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="nav-links" aria-label="Open menu"><span></span><span></span></button>
  </div>
</header>'''


def footer():
    hours = "<br>".join(["Tue – Fri: 10am – 7pm", "Sat: 10am – 6pm", "Sun: 11am – 5pm", "Mon: Closed"])
    return f'''<footer class="site-footer">
  <div class="container footer-grid">
    <div>
      <a class="logo" href="index.html">{LOGO}</a>
      <p class="muted footer-tag">Elevate Your Beauty.<br>Define Your Confidence.</p>
      <div class="socials">
        <a href="{IG}" aria-label="Instagram" target="_blank" rel="noopener">{ICON["ig"]}</a>
        <a href="{FB}" aria-label="Facebook" target="_blank" rel="noopener">{ICON["fb"]}</a>
        <a href="{TT}" aria-label="TikTok" target="_blank" rel="noopener">{ICON["tt"]}</a>
      </div>
    </div>
    <div><h3 class="eyebrow">Navigate</h3><ul class="footer-links"><li><a href="index.html">Home</a></li><li><a href="services.html">Services</a></li><li><a href="about.html">About</a></li><li><a href="contact.html">Contact</a></li></ul></div>
    <div><h3 class="eyebrow">Services</h3><ul class="footer-links"><li><a href="services.html#full-sets">Classic Extensions</a></li><li><a href="services.html#full-sets">Hybrid Extensions</a></li><li><a href="services.html#full-sets">Volume Extensions</a></li><li><a href="services.html#full-sets">Mega Volume</a></li><li><a href="services.html#lift-tint">Lash Lift</a></li><li><a href="services.html#lift-tint">Lash Tint</a></li></ul></div>
    <div><h3 class="eyebrow">Visit Us</h3>
      <ul class="footer-contact">
        <li>{ICON["pin"]}<a href="{MAPS}" target="_blank" rel="noopener">{ADDR1}<br>{CITY}, {STATE} {ZIP}</a></li>
        <li>{ICON["clock"]}<span>{hours}</span></li>
        <li>{ICON["phone"]}<a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
      </ul>
    </div>
  </div>
  <div class="container footer-bottom">
    <p>© <span data-year>2026</span> {NAME}. All rights reserved.</p>
    <p><a href="privacy.html">Privacy Policy</a> <a href="terms.html">Terms of Service</a></p>
  </div>
</footer>'''


def business_schema():
    return {
        "@context": "https://schema.org", "@type": "BeautySalon", "@id": SITE + "#business",
        "name": NAME, "url": SITE, "image": SITE + "images/hero.webp", "logo": SITE + "images/logo.png",
        "telephone": PHONE_TEL, "priceRange": "$$",
        "description": "Luxury lash studio in Lynnwood, WA offering classic, hybrid, volume and mega volume lash extensions, fills, lash lifts and tints.",
        "address": {"@type": "PostalAddress", "streetAddress": ADDR1, "addressLocality": CITY, "addressRegion": STATE, "postalCode": ZIP, "addressCountry": "US"},
        "areaServed": ["Lynnwood", "Edmonds", "Mountlake Terrace", "Bothell", "Mill Creek", "Everett"],
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "10:00", "closes": "19:00"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "10:00", "closes": "18:00"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": "Sunday", "opens": "11:00", "closes": "17:00"}],
        "sameAs": [IG, FB, TT],
    }


def page(fname, title, desc, body, active=None, schema=None, noindex=False):
    url = SITE + ("" if fname == "index.html" else fname)
    schemas = [business_schema()] if fname == "index.html" else []
    if schema: schemas += schema
    ld = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas)
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}images/hero.webp">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0d0d0d">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;1,300;1,400&family=Jost:wght@300;400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css">
{ld}
</head>
<body>
{header(active)}
<main id="main">
{body}
</main>
{footer()}
<script src="js/main.js" defer></script>
</body>
</html>
'''
    (OUT / fname).write_text(html, encoding="utf-8")


def img(src, alt, cls="", eager=False):
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<div class="media {cls}"><img src="images/{src}" alt="{alt}" {load} decoding="async" onerror="this.remove()"></div>'


def cta(title, text, eyebrow="Lynnwood, Washington", secondary=None):
    sec = f'<a class="btn btn-outline" href="{secondary[0]}">{secondary[1]} {ARROW}</a>' if secondary else ""
    return f'''<section class="cta-band">
  <div class="container narrow center reveal">
    <p class="eyebrow">{eyebrow}</p>
    <h2 class="display">{title}</h2>
    <p class="lead">{text}</p>
    <div class="btn-row center"><a class="btn btn-gold" href="book.html">Book Your Appointment {ARROW}</a>{sec}</div>
    <p class="muted small cta-addr">{ADDR1} · {CITY}, {STATE} {ZIP}</p>
  </div>
</section>'''


def faq_block(items):
    qs = "".join(f'<details class="faq"><summary>{q}</summary><p>{a}</p></details>' for q, a in items)
    schema = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}
    return qs, schema


# ---------------------------------------------------------------- data
FEATURED = [
    ("Classic Lash Extensions", "One extension per natural lash for a clean, polished look that enhances your eyes without looking overdone. Perfect for a natural, everyday elegance.", "From $85", "90 min", "services-lash.webp", "Close-up of a client with classic lash extensions"),
    ("Hybrid Lash Extensions", "A blend of classic and volume techniques for a textured, wispy finish. The ideal middle ground between natural and dramatic.", "From $110", "100 min", "services-brows.webp", "Close-up of an eye with hybrid lash extensions"),
    ("Volume Lash Extensions", "Handcrafted fans of ultra-fine extensions for a full, glamorous look. Lightweight yet luxuriously dramatic.", "From $130", "120 min", "services-skincare.webp", "Client with full volume lash extensions"),
    ("Lash Lift &amp; Tint", "A semi-permanent curl that lifts your natural lashes from the root, paired with a tint for definition. No extensions required.", "From $75", "60 min", "about.webp", "Natural lashes after a lash lift and tint"),
]

MENU = [
    ("full-sets", "Full Sets", "Start fresh with a complete new set of lash extensions, custom-mapped to your eye shape and desired look.", [
        ("Classic Full Set", "One premium extension applied per natural lash for a clean, polished look. Ideal for a natural, everyday elegance that enhances without overdoing.", "$85", "90 min", False),
        ("Hybrid Full Set", "A blend of classic and volume techniques for a textured, wispy finish. The perfect middle ground between natural and dramatic.", "$110", "100 min", True),
        ("Volume Full Set", "Handcrafted fans of ultra-fine extensions for a full, glamorous look. Lightweight yet luxuriously dramatic.", "$130", "120 min", False),
        ("Mega Volume Full Set", "The most dramatic, densely-filled look available. Maximum volume and intensity for those who want to make a statement.", "$155", "150 min", False)]),
    ("fills", "Fills &amp; Maintenance", "Keep your lashes looking fresh and full between full sets. Regular fills extend the life of your extensions.", [
        ("Classic Fill", "Refresh your classic set by replacing shed extensions and filling in any gaps. Recommended every 2–3 weeks.", "$55", "60 min", False),
        ("Hybrid Fill", "Maintain your hybrid set with a blend of classic and volume fill techniques. Keeps your lashes looking wispy and full.", "$65", "70 min", False),
        ("Volume Fill", "Restore the fullness and drama of your volume set. Handcrafted fans are added to replace natural shedding.", "$75", "80 min", False),
        ("Mega Volume Fill", "Maintain the intensity of your mega volume set. Recommended every 2 weeks for best results.", "$90", "90 min", False)]),
    ("lift-tint", "Lash Lift &amp; Tint", "Enhance your natural lashes without extensions. A semi-permanent treatment that lifts, curls, and defines.", [
        ("Lash Lift", "A semi-permanent curl that lifts your natural lashes from the root, creating the illusion of longer, more defined lashes. Results last 6–8 weeks.", "$65", "60 min", False),
        ("Lash Tint", "A semi-permanent dye that darkens your natural lashes for a mascara-free look. Perfect for fair-lashed clients.", "$30", "30 min", False),
        ("Lash Lift &amp; Tint Combo", "The ultimate natural lash treatment — lift and curl combined with a deep tint for maximum definition without extensions.", "$85", "75 min", True)]),
    ("removal", "Removal", "Safe, professional removal of lash extensions using gentle, bond-dissolving solutions that protect your natural lashes.", [
        ("Lash Extension Removal", "Professional removal of all lash extensions using a gentle, professional-grade remover. Safe for your natural lashes.", "$25", "30 min", False),
        ("Removal + New Full Set", "Remove your existing set and start fresh with a brand new full set in the same appointment.", "From $100", "120 min", False)]),
]

ALL_SERVICES = [s[0].replace("&amp;", "&") for g in MENU for s in g[3]]

POLICIES = ["A deposit may be required to secure your appointment.",
            "Please arrive with clean, makeup-free lashes for all extension services.",
            "Cancellations require 24-hour notice to avoid a cancellation fee.",
            "Prices are starting prices and may vary based on lash condition and desired look."]

FAQ = [
    ("How long do lash extensions last?", "Extensions shed naturally with your lash cycle. Most clients book a fill every 2–3 weeks to keep their set full; mega volume sets are best refreshed every 2 weeks."),
    ("Which lash style is right for me?", "Classic gives a natural, mascara-like look, hybrid adds wispy texture, and volume or mega volume create a fuller, dramatic finish. During your appointment we map the set to your eye shape and lifestyle."),
    ("How should I prepare for my appointment?", "Arrive with clean, makeup-free lashes and avoid caffeine right before so you can relax during the service. Let us know about any allergies or sensitivities when you book."),
    ("Do lash extensions damage natural lashes?", "When applied by a trained artist with proper isolation and weight, extensions should not harm your natural lashes. We choose length and thickness to suit the health of your lashes, and we offer professional removal."),
    ("What is your cancellation policy?", "We ask for 24-hour notice to cancel or reschedule. Late cancellations may be charged a fee, and a deposit may be required to secure your appointment."),
]


def build():
    OUT.mkdir(exist_ok=True)
    for d in ("css", "js", "images"): (OUT / d).mkdir(exist_ok=True)

    # ------------------------------------------------ home
    feat = ""
    for i, (t, d, p, dur, im, alt) in enumerate(FEATURED, 1):
        feat += f'''<article class="feature-row{' flip' if i % 2 == 0 else ''} reveal">
  {img(im, alt)}
  <div class="feature-body">
    <span class="num">0{i}</span>
    <h3 class="title">{t}</h3>
    <p class="muted">{d}</p>
    <dl class="meta"><div><dt>Price</dt><dd class="gold">{p}</dd></div><div><dt>Duration</dt><dd>{dur}</dd></div></dl>
    <a class="btn btn-outline btn-sm" href="book.html">Book Now {ARROW}</a>
  </div>
</article>'''
    why = [("Personalized Designs", "Every set is custom-mapped to your eye shape, lifestyle, and desired look."),
           ("Expert Application", "Certified lash artists with years of experience and ongoing education."),
           ("Premium Products", "We use only the highest-quality lashes, adhesives, and tools available."),
           ("Comfortable Studio", "A calm, private, and beautifully designed space for your relaxation."),
           ("Meticulous Detail", "We take our time because your lashes deserve nothing less than perfection."),
           ("All Budgets Welcome", "Luxury doesn't have to be out of reach. We have options for every budget.")]
    why_html = "".join(f'<div class="why-card reveal"><span class="num">0{i}</span><h3 class="title-sm">{t}</h3><p class="muted">{d}</p></div>' for i, (t, d) in enumerate(why, 1))

    home = f'''<section class="hero">
  {img("hero.webp", "Close-up portrait of a client with luxury lash extensions", "hero-media", eager=True)}
  <div class="hero-shade"></div>
  <div class="container hero-content">
    <p class="eyebrow">Lynnwood, Washington</p>
    <h1 class="hero-title">Beautiful Lashes.<br><em>Unforgettable Confidence.</em></h1>
    <p class="lead">Discover your perfect lash look at The Luxe and Lash. From effortlessly natural to beautifully dramatic, enjoy personalized lash extensions, lifts, and tints designed to enhance your unique beauty.</p>
    <div class="btn-row"><a class="btn btn-gold" href="book.html">Book Your Appointment {ARROW}</a><a class="btn btn-outline" href="services.html">Explore Our Services</a></div>
  </div>
  <a class="scroll-cue" href="#welcome">Scroll</a>
</section>

<section id="welcome" class="section">
  <div class="container two-col">
    <div class="reveal">
      <p class="eyebrow">Welcome to The Luxe and Lash</p>
      <h2 class="display">Your Beauty, Our Passion.</h2>
    </div>
    <div class="reveal">
      <p class="lead">We are a professional lash studio in Lynnwood, WA dedicated to enhancing your natural beauty through personalized lash services, expert techniques, and meticulous attention to detail. Every appointment is a bespoke experience crafted just for you.</p>
      <div class="stats"><div><strong>500+</strong><span>Happy Clients</span></div><div><strong>8+</strong><span>Lash Styles</span></div><div><strong>100%</strong><span>Premium Products</span></div></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head reveal"><p class="eyebrow">What We Offer</p><h2 class="display">Signature Services</h2></div>
    <div class="features">{feat}</div>
    <div class="center mt"><a class="btn btn-outline" href="services.html">View All Services {ARROW}</a></div>
  </div>
</section>

<section class="section alt">
  <div class="container two-col align-center">
    {img("about.webp", "Inside The Luxe and Lash studio in Lynnwood", "story-media reveal")}
    <div class="reveal">
      <p class="eyebrow">Our Story</p>
      <h2 class="display">Luxury You Can Feel. Results You Can See.</h2>
      <p class="muted">The Luxe and Lash was born from a passion for the art of lash design and a belief that every person deserves to feel extraordinary. Located in the heart of Lynnwood, WA, our studio is a sanctuary of beauty — where premium products, expert technique, and genuine care come together.</p>
      <p class="muted">We believe luxury should be accessible. Our services are designed to deliver a high-end experience at a price point that welcomes everyone, from first-timers to devoted regulars.</p>
      <a class="btn btn-outline" href="about.html">Meet Our Team {ARROW}</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head reveal"><p class="eyebrow">Why Choose Us</p><h2 class="display">The Luxe Difference</h2></div>
    <div class="why-grid">{why_html}</div>
  </div>
</section>

<section class="section alt" id="reviews">
  <div class="container narrow center reveal">
    <p class="eyebrow">Client Love</p>
    <h2 class="display">What Our Clients Say</h2>
    <p class="lead">See real reviews from our clients on Google and Booksy, and tag <a class="gold" href="{IG}" target="_blank" rel="noopener">@theluxeandlash</a> to share your look.</p>
    <!-- Paste real client reviews here, one per block:
    <blockquote class="review"><p>"Review text"</p><footer>First name + last initial · Service</footer></blockquote>
    -->
    <div class="btn-row center"><a class="btn btn-outline" href="{BOOKSY}" target="_blank" rel="noopener">Read Reviews on Booksy {ARROW}</a></div>
  </div>
</section>

{cta("Ready for Your Perfect Lash Look?", "Book your appointment today and experience the luxury of The Luxe and Lash.")}'''
    page("index.html", "Lash Extensions in Lynnwood, WA | The Luxe and Lash",
         "Premium lash extensions, lifts, and tints in Lynnwood, WA. Classic, hybrid, volume, and mega volume sets by certified artists. Book your appointment today.",
         home, "index.html")

    # ------------------------------------------------ services
    groups = ""
    offers = []
    for i, (gid, gt, gd, items) in enumerate(MENU, 1):
        cards = ""
        for t, d, p, dur, pop in items:
            badge = '<span class="badge">Popular</span>' if pop else ""
            cards += f'''<article class="svc-card reveal">{badge}
  <h3 class="title-sm">{t}</h3><p class="muted">{d}</p>
  <div class="svc-foot"><dl class="meta"><div><dt>Price</dt><dd class="gold">{p}</dd></div><div><dt>Time</dt><dd>{dur}</dd></div></dl>
  <a class="btn btn-outline btn-sm" href="book.html?service={t.replace('&amp;', 'and').replace(' ', '+')}">Book {ARROW}</a></div>
</article>'''
            price = p.replace("From ", "").replace("$", "")
            offers.append({"@type": "Offer", "price": price, "priceCurrency": "USD",
                           "itemOffered": {"@type": "Service", "name": t.replace("&amp;", "&"), "description": d}})
        groups += f'''<div class="svc-group" id="{gid}">
  <div class="svc-group-head reveal"><span class="num">0{i}</span><h2 class="title">{gt}</h2><p class="muted">{gd}</p></div>
  <div class="svc-grid">{cards}</div>
</div>'''
    pol = "".join(f"<li>{p}</li>" for p in POLICIES)
    faq_html, faq_schema = faq_block(FAQ)
    services = f'''<section class="page-hero"><div class="container narrow center">
  <p class="eyebrow">What We Offer</p><h1 class="display-lg">Lash Services &amp; Pricing</h1>
  <p class="lead">Every service is performed by certified lash artists using premium products, tailored to your eye shape and lifestyle.</p>
</div></section>
<section class="section"><div class="container">{groups}</div></section>
<section class="section alt"><div class="container two-col">
  <div class="reveal"><p class="eyebrow">Good to Know</p><h2 class="display">Booking &amp; Policies</h2><ul class="check-list">{pol}</ul></div>
  <div class="reveal"><p class="eyebrow">FAQ</p><h2 class="display">Lash Questions</h2>{faq_html}</div>
</div></section>
{cta("Ready to Book?", "Choose your service and secure your appointment online.", "Appointments", ("contact.html", "Contact Us"))}'''
    svc_schema = {"@context": "https://schema.org", "@type": "OfferCatalog", "name": "Lash Services", "url": SITE + "services.html",
                  "itemListElement": offers}
    page("services.html", "Lash Services &amp; Pricing — Lynnwood, WA | The Luxe and Lash",
         "Lash extension prices in Lynnwood, WA: classic full set $85, hybrid $110, volume $130, mega volume $155, fills from $55, lash lift & tint $85.",
         services, "services.html", [svc_schema, faq_schema])

    # ------------------------------------------------ about
    values = [("Artistry First", "We treat every set as a work of art. Lash design is a craft, and we approach it with the same care and intention as any creative discipline."),
              ("Genuine Care", "We take the time to understand your lifestyle, your eye shape, and your vision. Your comfort and satisfaction are always our priority."),
              ("Premium Standards", "We use only the highest-quality products — from adhesives to lash fibers — because your natural lashes deserve nothing less."),
              ("Continuous Growth", "Beauty is always evolving. We invest in ongoing education and training to stay at the forefront of lash artistry.")]
    val_html = "".join(f'<div class="why-card reveal"><span class="num">0{i}</span><h3 class="title-sm">{t}</h3><p class="muted">{d}</p></div>' for i, (t, d) in enumerate(values, 1))
    team = [("Mia Nguyen", "Lead Lash Artist &amp; Founder", "With over 6 years of experience in lash artistry, Mia founded The Luxe and Lash to create a space where luxury and accessibility meet. She specializes in volume and mega volume sets and is known for her meticulous attention to symmetry and detail.", ["Volume Sets", "Mega Volume", "Lash Design"]),
            ("Sofia Reyes", "Senior Lash Artist", "Sofia brings a background in fine arts to her lash work, approaching every set with a designer's eye. She excels at hybrid and classic sets and has a gift for creating natural-looking results that enhance each client's unique features.", ["Classic Sets", "Hybrid Sets", "Lash Lifts"])]
    team_html = ""
    for n, r, b, tags in team:
        initials = "".join(w[0] for w in n.split())
        t = "".join(f"<li>{x}</li>" for x in tags)
        team_html += f'<article class="team-card reveal"><div class="avatar" aria-hidden="true">{initials}</div><h3 class="title">{n}</h3><p class="eyebrow">{r}</p><p class="muted">{b}</p><ul class="tags">{t}</ul></article>'
    about = f'''<section class="page-hero"><div class="container narrow center">
  <p class="eyebrow">Our Story</p><h1 class="display-lg">Born from a Passion for Beauty.</h1>
  <p class="lead">The Luxe and Lash is more than a studio — it's a sanctuary in Lynnwood, WA where artistry, precision, and genuine care come together to make you feel extraordinary.</p>
</div></section>
<section class="section"><div class="container two-col align-center">
  {img("about.webp", "The Luxe and Lash studio interior", "story-media reveal")}
  <div class="reveal"><p class="eyebrow">How It Started</p><h2 class="display">A Studio Built on Craft.</h2>
  <p class="muted">The Luxe and Lash was founded with a single belief: that every person deserves to feel confident, beautiful, and cared for. What began as a passion for the art of lash design grew into a full-service studio dedicated to delivering a truly elevated experience.</p>
  <p class="muted">Located in Lynnwood, Washington, our studio is a calm, private space designed for your comfort. From the moment you walk in, every detail — the lighting, the products, the conversation — is intentional. We want you to leave not just looking your best, but feeling it.</p>
  <p class="muted">We stay current with the latest techniques and invest in ongoing education so that every set we create reflects the highest standard of the craft. Our artists are not just technicians — they are designers who take pride in their work.</p></div>
</div></section>
<section class="section alt"><div class="container">
  <div class="section-head reveal"><p class="eyebrow">What We Stand For</p><h2 class="display">Our Values</h2></div>
  <div class="why-grid four">{val_html}</div>
</div></section>
<section class="section"><div class="container">
  <div class="section-head center reveal"><p class="eyebrow">Meet the Artists</p><h2 class="display">The Hands Behind Your Lashes</h2>
  <p class="lead">Our certified lash artists bring years of experience, a passion for detail, and a genuine love for their craft to every appointment.</p></div>
  <div class="team-grid">{team_html}</div>
</div></section>
{cta("Come Experience the Difference.", "Book your appointment and discover what it feels like to be in the hands of artists who truly care.", "Lynnwood, Washington", ("services.html", "View Services"))}'''
    page("about.html", "About Us — Our Story &amp; Lash Artists | The Luxe and Lash Lynnwood",
         "Meet the certified lash artists behind The Luxe and Lash, a private luxury lash studio in Lynnwood, WA built on artistry, genuine care, and premium products.",
         about, "about.html")

    # ------------------------------------------------ book
    opts = "".join(f"<option>{s}</option>" for s in ALL_SERVICES)
    hours_short = "Tue–Fri 10am–7pm · Sat 10am–6pm · Sun 11am–5pm · Mon Closed"
    book = f'''<section class="page-hero"><div class="container narrow center">
  <p class="eyebrow">Appointments</p><h1 class="display-lg">Book Your Visit.</h1>
  <p class="lead">Ready to elevate your lashes? Book directly through Booksy for instant confirmation, or send us a request below and we'll reach out to schedule your appointment.</p>
</div></section>
<section class="section"><div class="container two-col">
  <div class="card reveal"><h2 class="title">Book Instantly on Booksy</h2>
    <p class="muted">The fastest way to secure your appointment. Browse real-time availability, choose your service and artist, and confirm your booking in minutes.</p>
    <a class="btn btn-gold" href="{BOOKSY}" target="_blank" rel="noopener">Open Booksy {ARROW}</a></div>
  <div class="card reveal"><p class="eyebrow">Good to Know</p>
    <dl class="info-list"><div><dt>Location</dt><dd><a href="{MAPS}" target="_blank" rel="noopener">{ADDR}</a></dd></div><div><dt>Hours</dt><dd>{hours_short}</dd></div>
    <div><dt>Arrival</dt><dd>Please arrive with clean, makeup-free lashes for all extension services.</dd></div>
    <div><dt>Cancellations</dt><dd>24-hour notice required to avoid a cancellation fee.</dd></div></dl></div>
</div></section>
<section class="section alt"><div class="container narrow">
  <div class="section-head center reveal"><p class="eyebrow">Prefer to Request?</p><h2 class="display">Send a Booking Request</h2>
  <p class="lead">Fill out the form below and we'll get back to you within 24 hours to confirm your appointment details.</p></div>
  <form class="form reveal" action="{FORM}" method="POST" data-ajax>
    <input type="hidden" name="_subject" value="New booking request — The Luxe and Lash">
    <input type="text" name="_gotcha" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
    <div class="grid-2">
      <label>Full Name *<input name="name" required autocomplete="name" placeholder="Jane Smith"></label>
      <label>Email Address *<input name="email" type="email" required autocomplete="email" placeholder="jane@example.com"></label>
      <label>Phone Number<input name="phone" type="tel" autocomplete="tel" placeholder="(425) 555-0100"></label>
      <label>Service *<select name="service" required><option value="">Select a service…</option>{opts}</select></label>
      <label>Preferred Artist<select name="artist"><option>No preference</option><option>Mia Nguyen</option><option>Sofia Reyes</option></select></label>
      <label>Preferred Date<input name="preferred_date" type="date"></label>
      <label>Preferred Time<select name="preferred_time"><option>No preference</option><option>Morning (10am – 12pm)</option><option>Afternoon (12pm – 4pm)</option><option>Evening (4pm – 7pm)</option></select></label>
    </div>
    <label>Notes<textarea name="notes" rows="4" placeholder="Any questions, allergies, or special requests…"></textarea></label>
    <button class="btn btn-gold full" type="submit">Send Request {ARROW}</button>
    <p class="form-status" role="status" aria-live="polite"></p>
  </form>
</div></section>'''
    page("book.html", "Book a Lash Appointment in Lynnwood, WA | The Luxe and Lash",
         "Book lash extensions, fills, or a lash lift in Lynnwood, WA. Reserve instantly on Booksy or send a booking request and we'll confirm within 24 hours.",
         book, "book.html")

    # ------------------------------------------------ contact
    hrs = "".join(f"<div><dt>{d}</dt><dd>{h}</dd></div>" for d, h in HOURS)
    contact = f'''<section class="page-hero"><div class="container narrow center">
  <p class="eyebrow">Get in Touch</p><h1 class="display-lg">Contact Us.</h1>
  <p class="lead">Have a question about a service, want to know what's right for you, or just want to say hello? We'd love to hear from you.</p>
</div></section>
<section class="section"><div class="container contact-grid">
  <div class="stack">
    <div class="card reveal"><p class="eyebrow">{ICON["pin"]} Studio Location</p><p>{ADDR1}<br>{CITY}, {STATE} {ZIP}</p><a class="link-gold" href="{MAPS}" target="_blank" rel="noopener">Get Directions {ARROW}</a></div>
    <div class="card reveal"><p class="eyebrow">{ICON["clock"]} Studio Hours</p><dl class="hours">{hrs}</dl></div>
    <div class="card reveal"><p class="eyebrow">Follow Along</p><ul class="follow"><li><a href="{IG}" target="_blank" rel="noopener">{ICON["ig"]} @theluxeandlash</a></li><li><a href="{FB}" target="_blank" rel="noopener">{ICON["fb"]} The Luxe and Lash</a></li><li><a href="tel:{PHONE_TEL}">{ICON["phone"]} {PHONE_DISPLAY}</a></li></ul></div>
    <a class="btn btn-gold full" href="book.html">Book an Appointment {ARROW}</a>
  </div>
  <div class="reveal">
    <p class="eyebrow">Send a Message</p><h2 class="display">We'll Get Back to You</h2><p class="muted">Fill out the form and we'll respond within 24 hours.</p>
    <form class="form" action="{FORM}" method="POST" data-ajax>
      <input type="hidden" name="_subject" value="New message — The Luxe and Lash website">
      <input type="text" name="_gotcha" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
      <div class="grid-2">
        <label>Full Name *<input name="name" required autocomplete="name" placeholder="Jane Smith"></label>
        <label>Email Address *<input name="email" type="email" required autocomplete="email" placeholder="jane@example.com"></label>
      </div>
      <label>Subject<select name="subject"><option value="">Select a topic...</option><option>Question about a service</option><option>Help choosing the right lash style</option><option>Pricing and availability</option><option>Aftercare advice</option><option>Something else</option></select></label>
      <label>Message *<textarea name="message" rows="5" required placeholder="Tell us how we can help..."></textarea></label>
      <button class="btn btn-gold full" type="submit">Send Message {ARROW}</button>
      <p class="form-status" role="status" aria-live="polite"></p>
    </form>
  </div>
</div>
<div class="container map-wrap reveal"><iframe title="Map to The Luxe and Lash" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=4629+168th+St+SW+Suite+B,+Lynnwood,+WA+98037&amp;output=embed"></iframe></div>
</section>'''
    page("contact.html", "Contact The Luxe and Lash — Lash Studio in Lynnwood, WA",
         "Visit The Luxe and Lash at 4629 168th St SW, Suite B, Lynnwood, WA 98037. Studio hours, directions, and a contact form for lash questions.",
         contact, "contact.html")

    # ------------------------------------------------ legal + 404
    privacy = f'''<section class="page-hero"><div class="container narrow"><p class="eyebrow">Legal</p><h1 class="display-lg">Privacy Policy</h1></div></section>
<section class="section"><div class="container narrow prose">
<p>{NAME} respects your privacy. This page explains what we collect through this website and how we use it.</p>
<h2>Information we collect</h2><p>When you submit a booking request or contact form, we receive the details you enter, such as your name, email address, phone number, the service you are interested in, and your message. Our hosting and form providers may also record basic technical data such as your IP address and browser type.</p>
<h2>How we use it</h2><p>We use your information only to respond to you, schedule and manage appointments, and provide our services. We do not sell your personal information.</p>
<h2>Third-party services</h2><p>This site uses Booksy for online booking, Formspree to deliver form submissions, Google Fonts, and an embedded Google Map. These providers process data under their own privacy policies.</p>
<h2>Your choices</h2><p>To ask us to update or delete information you have sent us, contact us at <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> or visit the studio at {ADDR}.</p>
<p class="muted small">Last updated: December 2026</p></div></section>'''
    page("privacy.html", "Privacy Policy | The Luxe and Lash", "How The Luxe and Lash collects and uses information submitted through its website.", privacy)
    terms = f'''<section class="page-hero"><div class="container narrow"><p class="eyebrow">Legal</p><h1 class="display-lg">Terms of Service</h1></div></section>
<section class="section"><div class="container narrow prose">
<h2>Appointments</h2><p>A deposit may be required to secure your appointment. Booking requests sent through this website are not confirmed until we contact you.</p>
<h2>Cancellations</h2><p>Please give at least 24 hours' notice to cancel or reschedule. Late cancellations and no-shows may be charged a fee.</p>
<h2>Pricing</h2><p>Prices listed on this website are starting prices and may vary based on lash condition and desired look. Prices may change without notice.</p>
<h2>Health and safety</h2><p>Please tell us about any allergies, eye conditions, or sensitivities before your service. We may decline a service if we believe it is not safe for you.</p>
<h2>Website content</h2><p>All content on this website belongs to {NAME} and may not be reused without permission.</p>
<p class="muted small">Last updated: December 2026</p></div></section>'''
    page("terms.html", "Terms of Service | The Luxe and Lash", "Appointment, cancellation, and pricing terms for The Luxe and Lash in Lynnwood, WA.", terms)
    nf = f'''<section class="page-hero tall"><div class="container narrow center"><p class="eyebrow">404</p><h1 class="display-lg">Page Not Found.</h1>
<p class="lead">The page you're looking for doesn't exist or has moved.</p><div class="btn-row center"><a class="btn btn-gold" href="{SITE}">Back to Home {ARROW}</a></div></div></section>'''
    page("404.html", "Page Not Found | The Luxe and Lash", "This page could not be found.", nf, noindex=True)

    # ------------------------------------------------ seo files
    pages = ["", "services.html", "about.html", "book.html", "contact.html", "privacy.html", "terms.html"]
    urls = "".join(f"<url><loc>{SITE}{p}</loc><lastmod>2026-12-08</lastmod><priority>{'1.0' if p == '' else '0.8' if p in pages[1:5] else '0.3'}</priority></url>\n" for p in pages)
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n")
    (OUT / "favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#0d0d0d"/><text x="32" y="44" font-family="Georgia,serif" font-size="34" text-anchor="middle" fill="#C9A66B">L</text></svg>\n')
    (OUT / ".nojekyll").write_text("")


if __name__ == "__main__":
    build()
    print("built", OUT)
