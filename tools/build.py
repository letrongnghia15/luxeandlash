#!/usr/bin/env python3
"""Generates the static Luxe and Lash site into ../luxeandlash."""
import json, os, pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://theluxeandlash.com/"
NAME = "The Luxe and Lash"
PHONE_DISPLAY = "(425) 728-4277"
PHONE_TEL = "+14257284277"
ADDR1, CITY, STATE, ZIP = "4629 168th St SW, Suite B", "Lynnwood", "WA", "98037"
ADDR = f"{ADDR1}, {CITY}, {STATE} {ZIP}"
MAPS = "https://maps.google.com/?q=4629%20168th%20St%20SW%2C%20Suite%20B%2C%20Lynnwood%2C%20WA%2098037"
VAGARO = "https://www.vagaro.com/luxeandlash"
VAGARO_SERVICES = VAGARO + "/services"
EMAIL = "luxenlash2026@gmail.com"
EXT = 'target="_blank" rel="noopener"'
IG, FB, TT = "https://instagram.com/theluxeandlash", "https://facebook.com/theluxeandlash", "https://tiktok.com/@theluxeandlash"
FORM = "https://formsubmit.co/ajax/" + EMAIL
HOURS = [("Tuesday – Friday", "10:00 am – 7:00 pm"), ("Saturday", "10:00 am – 6:00 pm"),
         ("Sunday", "11:00 am – 5:00 pm"), ("Monday", "Closed")]

ARROW = '<span aria-hidden="true">→</span>'
ICON = {
 "ig": '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".8" fill="currentColor"/></svg>',
 "fb": '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M15 3h-2.5A3.5 3.5 0 0 0 9 6.5V10H6v4h3v7h4v-7h3l1-4h-4V7a1 1 0 0 1 1-1h2z"/></svg>',
 "tt": '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M14 3v11.5a3.5 3.5 0 1 1-3.5-3.5M14 3c.5 2.5 2.5 4.5 5 4.5"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
 "clock": '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 "mail": '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>',
 "phone": '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>',
}

NAV = [("index.html", "Home"), ("services.html", "Services"), ("about.html", "About"), ("book.html", "Book"), ("contact.html", "Contact")]

LOGO = '<img class="logo-mark" src="images/logo-mark.webp" alt="" width="240" height="199"><img class="logo-name" src="images/logo-name.webp?v=2" alt="" width="580" height="123">'
LOGO_FULL = '<img class="logo-full" src="images/logo-full.webp?v=2" alt="The Luxe &amp; Lash logo" width="560" height="600" loading="lazy">'


def header(active):
    cur = ' aria-current="page"'
    links = "".join(f'<li><a href="{h}"{cur if h == active else ""}>{t}</a></li>' for h, t in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="container nav-wrap">
    <a class="logo" href="index.html" aria-label="{NAME} home">{LOGO}</a>
    <nav aria-label="Main"><ul class="nav-links" id="nav-links">{links}</ul></nav>
    <a class="btn btn-outline btn-sm nav-cta" href="{VAGARO}" {EXT}>Book Now</a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="nav-links" aria-label="Open menu"><span></span><span></span></button>
  </div>
</header>'''


def footer():
    hours = "<br>".join(["Tue – Fri: 10am – 7pm", "Sat: 10am – 6pm", "Sun: 11am – 5pm", "Mon: Closed"])
    return f'''<footer class="site-footer">
  <div class="container footer-grid">
    <div>
      <a class="logo" href="index.html">{LOGO_FULL}</a>
      <p class="muted footer-tag">Elevate Your Beauty.<br>Define Your Confidence.</p>
      <div class="socials">
        <a href="{IG}" aria-label="Instagram" target="_blank" rel="noopener">{ICON["ig"]}</a>
        <a href="{FB}" aria-label="Facebook" target="_blank" rel="noopener">{ICON["fb"]}</a>
        <a href="{TT}" aria-label="TikTok" target="_blank" rel="noopener">{ICON["tt"]}</a>
      </div>
    </div>
    <div><h3 class="eyebrow">Navigate</h3><ul class="footer-links"><li><a href="index.html">Home</a></li><li><a href="services.html">Services</a></li><li><a href="about.html">About</a></li><li><a href="contact.html">Contact</a></li></ul></div>
    <div><h3 class="eyebrow">Services</h3><ul class="footer-links"><li><a href="services.html#lashes">Lash Extensions</a></li><li><a href="services.html#tint-lamination">Lash Lift &amp; Tint</a></li><li><a href="services.html#facials">Facials</a></li><li><a href="services.html#massage">Massage</a></li><li><a href="services.html#waxing">Waxing</a></li><li><a href="services.html#training">Lash Training</a></li></ul></div>
    <div><h3 class="eyebrow">Visit Us</h3>
      <ul class="footer-contact">
        <li>{ICON["pin"]}<a href="{MAPS}" target="_blank" rel="noopener">{ADDR1}<br>{CITY}, {STATE} {ZIP}</a></li>
        <li>{ICON["clock"]}<span>{hours}</span></li>
        <li>{ICON["phone"]}<a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
        <li>{ICON["mail"]}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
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
        "name": NAME, "url": SITE, "image": SITE + "images/hero.jpg", "logo": SITE + "images/logo.png",
        "telephone": PHONE_TEL, "email": EMAIL, "priceRange": "$$",
        "description": "Lash studio and spa in Lynnwood, WA offering classic, hybrid, volume and mega volume lash extensions, lash lifts and tints, facials, massage, and waxing.",
        "address": {"@type": "PostalAddress", "streetAddress": ADDR1, "addressLocality": CITY, "addressRegion": STATE, "postalCode": ZIP, "addressCountry": "US"},
        "areaServed": ["Lynnwood", "Edmonds", "Mountlake Terrace", "Bothell", "Mill Creek", "Everett"],
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "10:00", "closes": "19:00"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "10:00", "closes": "18:00"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": "Sunday", "opens": "11:00", "closes": "17:00"}],
        "sameAs": [IG, FB, TT, VAGARO],
        "potentialAction": {"@type": "ReserveAction", "target": {"@type": "EntryPoint", "urlTemplate": VAGARO, "actionPlatform": ["http://schema.org/DesktopWebPlatform", "http://schema.org/MobileWebPlatform"]}, "result": {"@type": "Reservation", "name": "Book an appointment"}},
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
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}images/hero.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f8ced2">
<link rel="icon" href="images/favicon.png" type="image/png"><link rel="apple-touch-icon" href="images/apple-touch-icon.png?v=2">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;1,300;1,400&family=Jost:wght@300;400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css?v=pink5">
{'<link rel="preload" as="image" href="images/hero-lash.jpg?v=2" fetchpriority="high">' if fname == "index.html" else ""}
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
    <div class="btn-row center"><a class="btn btn-gold" href="{VAGARO}" {EXT}>Book Your Appointment {ARROW}</a>{sec}</div>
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
    ("Classic Lash Extensions", "Natural, individual lashes — one extension per natural lash for a clean, polished look that enhances your eyes without looking overdone.", "$200", "75 min", "lash-classic.jpg", "Close-up of a closed eye with natural-looking lash extensions"),
    ("Hybrid Lash Extensions", "A mix of volume and classic lashes for a textured, wispy finish. Also available as Hybrid Wispy for extra texture.", "From $230", "75 min", "lash-hybrid.jpg", "Close-up of an eye with wispy lash extensions"),
    ("Volume &amp; Mega Volume", "Handcrafted fans for a fuller, fluffy look — or go Mega Volume for the most dramatic, dense set.", "From $250", "90 min", "lash-volume.jpg", "Close-up of a gray eye with full, dense lash extensions"),
    ("Lash Lift &amp; Tint", "Lift and tint your natural lashes for a curled, defined, mascara-free look. No extensions required.", "$80", "60 min", "lash-lift.jpg", "Natural lashes after a lash lift and tint"),
]

# Each category: (id, title, intro, rows, bookable). Row: (name, description, duration, price)
MENU = [
    ("lashes", "Lash Extensions", "Lash extensions are perfect for anyone who wants longer, thicker, more defined eyelashes — and they're great if you just want to save a few minutes every morning.", [
        ("Classic Full Set", "Natural, individual lashes", "75 min", "$200"),
        ("Classic Fill", "Within 2 weeks", "60 min", "$80"),
        ("Hybrid Extensions", "Mixed volume and classic", "75 min", "$230"),
        ("Hybrid Fill", "", "60 min", "$90"),
        ("Hybrid Wispy Extensions", "Mixed volume wispy and classic", "75 min", "$240"),
        ("Hybrid Wispy Fill", "", "60 min", "$95"),
        ("Volume Full Set", "Fuller, fluffy look", "90 min", "$250"),
        ("Volume Fill", "Within 2 weeks", "75 min", "$100"),
        ("Mega Volume Full Set", "Dramatic, dense look", "90 min", "$300"),
        ("Mega Volume Fill", "Within 2 weeks", "75 min", "$120"),
        ("1-Week Fill", "Classic to volume", "30 min", "$50–$70"),
        ("Fill for New Customers", "Classic", "60 min", "$90"),
        ("Fill After 3 Weeks", "Volume", "75 min", "$140"),
        ("Lash Removal", "", "20 min", "$35"),
        ("Lash Shampoo", "", "5 min", "$10"),
    ], True),
    ("tint-lamination", "Tinting &amp; Lamination", "Define your natural lashes and brows without extensions.", [
        ("Eyelash Lift with Tint", "", "60 min", "$80"),
        ("Eyelash Tint &amp; Eyebrow Wax", "", "60 min", "$90"),
        ("Eyebrow Wax &amp; Tint", "", "30 min", "$50"),
        ("Eyebrow Lamination", "", "30 min", "$45"),
        ("Eyelash Tint", "", "15 min", "$35"),
        ("Eyebrow or Eyelash Tinting", "", "30 min", "$30"),
    ], True),
    ("facials", "Facials", "Results-driven facials to cleanse, renew, and restore your glow.", [
        ("Hydrating Facial", "Cleanse, exfoliate, mask and moisturize", "60 min", "$125"),
        ("Brightening Facial", "Vitamin C for glowing skin", "60 min", "$135"),
        ("Acne Facial", "Deep-pore cleansing for congested skin", "60 min", "$135"),
        ("Anti-Aging Facial", "Cleanse, exfoliate, RF and MFIP/UP", "75 min", "$125"),
        ("Dermaplane Facial", "", "60 min", "$150"),
        ("Express Facial", "", "30 min", "$80"),
        ("Custom Hydrodermabrasion Facial", "Modules selected to suit your skin type", "75 min", "$135"),
    ], True),
    ("facial-add-ons", "Facial Add-Ons", "Enhance any facial with one of these add-ons.", [
        ("LED Light Therapy", "Skin-renewing light treatment", "15 min", "$15"),
        ("Eye Revive Mask", "Cooling gel mask to refresh tired eyes", "10 min", "$15"),
        ("Lip Revive Mask", "Hydrating gel mask for the lips", "10 min", "$15"),
        ("Radio Frequency (RF)", "Gently heats deeper skin layers to stimulate collagen and elastin and firm the skin", "10 min", "$20"),
        ("Electrical Muscle Stimulation (EMS)", "Gentle impulses tone facial muscles and help serums penetrate deeper", "10 min", "$20"),
        ("High Frequency (HF)", "Calms inflammation and puffiness, boosts circulation and product absorption", "10 min", "$20"),
        ("MFIP / Ultra Pulse", "Intermittent pulses mimic acupressure and tapping to tone, lift and soften lines", "10 min", "$20"),
        ("Nano Needling", "Serum infusion for absorption, hydration and glow with no downtime", "10 min", "$35"),
        ("Oxygen Infusion", "Pulsed air pressure pushes serum into the skin", "10 min", "$20"),
    ], False),
    ("massage", "Massage Therapies", "Treatments designed to ease tension and calm the mind. Please arrive 15 minutes early to enjoy our dry sauna capsule.", [
        ("Swedish Massage", "Gentle, flowing strokes for deep relaxation", "60 / 90 min", "$130 / $180"),
        ("Deep Tissue Massage", "Focused pressure for chronic tension", "60 / 90 min", "$150 / $200"),
        ("Hot Stone Massage", "Heated stones to melt away stress", "75 min", "$170"),
    ], True),
    ("wellness-add-ons", "Wellness Add-Ons", "Personalize any treatment with one of these enhancements.", [
        ("Aromatherapy Boost", "Custom organic essential oil blend", "Add-on", "$10"),
        ("Scalp Massage", "Deeply soothing massage with warm oil", "15 min", "$30"),
        ("LED Light Therapy", "", "15 min", "$15"),
        ("Hot Stone Treatment", "Heated stones", "10 min", "$15"),
        ("Eye Revive Mask", "Cooling gel mask to refresh tired eyes", "10 min", "$15"),
        ("Detox Foot Soak", "Detox herbal foot bath", "20 min", "$35"),
    ], False),
    ("packages", "Spa Packages", "Combine our favorite treatments into one relaxing visit.", [
        ("Tranquil Escape", "60-min Swedish massage and Classic Hydrating Facial", "", "$185"),
        ("Total Renewal", "90-min Deep Tissue massage, Sea Salt Scrub, and Radiance Facial", "", "$285"),
        ("Couples Retreat", "Two 60-min massages with detox foot soak", "", "$240"),
    ], True),
    ("waxing", "Waxing", "Smooth, clean results with gentle, professional waxing.", [
        ("Eyebrow Wax", "", "15 min", "$25"),
        ("Lip, Chin, Nose or Ear", "Each", "10 min", "$12"),
        ("Full Face with Eyebrow", "", "30 min", "$60"),
        ("Full Face without Eyebrow", "", "20 min", "$45"),
        ("Underarm", "", "10 min", "$30"),
        ("Half Arm", "", "15 min", "$30"),
        ("Full Arm", "", "30 min", "$50"),
        ("Half Leg", "", "30 min", "$40+"),
        ("Full Leg", "", "25 min", "$80+"),
        ("Stomach, Chest or Back", "Each", "30 min", "$60"),
        ("Butt Wax", "", "15 min", "$40"),
        ("Extended Bikini Wax", "", "30 min", "$65"),
        ("Brazilian for Her", "", "60 min", "$120"),
    ], True),
]

TRAINING = [
    ("Classic Eyelash Extension Course", "1-day training", "$500"),
    ("Volume Eyelash Extension Course", "1-day training", "$500"),
    ("Classic and Light Volume Course", "2-day training", "$900"),
    ("Ultimate Eyelash Extension Training Course", "8-day one-on-one training", "$3,000"),
    ("Eyelash Lift and Tint Training Course", "", "$250"),
    ("Eyebrow Lamination Training Course", "", "$250"),
]
TRAINING_TEXT_DISPLAY, TRAINING_TEXT_TEL = "(425) 426-7024", "+14254267024"

ALL_SERVICES = {gt.replace("&amp;", "&"): [r[0].replace("&amp;", "&") for r in rows] for gid, gt, gd, rows, book in MENU if book}

POLICIES = ["Reservations are recommended; 24 hours' notice is required for cancellations.",
            "Late arrivals may receive a shortened treatment.",
            "Please share any allergies, injuries, or health conditions when booking.",
            "Regular lash fills every 2–3 weeks keep lashes looking full; fill prices vary by how long you wait between appointments.",
            "For massage, arrive 15 minutes early to enjoy our dry sauna capsule.",
            "Gratuity is not included in listed prices. Prices are subject to change."]

FAQ = [
    ("How much are lash extensions at The Luxe and Lash?", "A classic full set is $200, hybrid is $230 (hybrid wispy $240), volume is $250, and mega volume is $300. Fills start at $80 for classic within 2 weeks."),
    ("How often do I need a lash fill?", "Regular fills every 2–3 weeks keep your lashes looking full. Fill prices depend on how long it has been since your last appointment."),
    ("Which lash style is right for me?", "Classic gives a natural look, hybrid adds wispy texture, and volume or mega volume create a fuller, dramatic finish. Your artist will help map the set to your eye shape and lifestyle."),
    ("How should I prepare for my appointment?", "Arrive with clean, makeup-free lashes for extension services, and tell us about any allergies, injuries, or health conditions when you book. For massage, arrive 15 minutes early to enjoy the dry sauna capsule."),
    ("What is your cancellation policy?", "We ask for 24 hours' notice to cancel or reschedule. Late arrivals may receive a shortened treatment."),
    ("Do you offer lash training?", "Yes. Queen Lash Training offers one-on-one eyelash extension courses, from a 1-day classic course ($500) to the 8-day Ultimate course ($3,000). Text (425) 426-7024 for details."),
]


GALLERY = ['Wispy lash extensions on a brown eye',
           'Full, dense lash extensions on a gray eye',
           'Wispy lash extensions with freckles',
           'Curled lash extensions with the eye closed',
           'Spiky wispy lash extensions',
           'Soft full lash extensions with a shaped brow',
           'Lash extensions with pink accent lashes at the outer corner',
           'Fluffy lash extensions seen from above',
           'Dramatic dark lash extensions',
           'Full fluffy lash extensions, close-up',
           'Curled lash extensions and a shaded brow',
           'Curled lash extensions on a closed eye',
           'Glam lash extensions, soft-focus look',
           'Long wispy lash extensions on a brown eye',
           'Natural-looking lash extensions during an appointment',
           'Lash extensions paired with a defined brow']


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
    <a class="btn btn-outline btn-sm" href="{VAGARO_SERVICES}" {EXT}>Book Now {ARROW}</a>
  </div>
</article>'''
    why = [("Personalized Designs", "Every set is custom-mapped to your eye shape, lifestyle, and desired look."),
           ("Expert Application", "Certified lash artists with years of experience and ongoing education."),
           ("Premium Products", "We use only the highest-quality lashes, adhesives, and tools available."),
           ("Comfortable Studio", "A calm, private, and beautifully designed space for your relaxation."),
           ("Meticulous Detail", "We take our time because your lashes deserve nothing less than perfection."),
           ("All Budgets Welcome", "Luxury doesn't have to be out of reach. We have options for every budget.")]
    why_html = "".join(f'<div class="why-card reveal"><span class="num">0{i}</span><h3 class="title-sm">{t}</h3><p class="muted">{d}</p></div>' for i, (t, d) in enumerate(why, 1))

    gallery = "".join(f'<li>{img(f"gallery/lash-{i:02d}.jpg", a)}</li>' for i, a in enumerate(GALLERY, 1))

    home = f'''<section class="hero">
  {img("hero-lash.jpg?v=2", "Close-up portrait of a client with luxury lash extensions", "hero-media", eager=True)}
  <div class="hero-shade"></div>
  <div class="container hero-content">
    <p class="eyebrow">Lynnwood, Washington</p>
    <h1 class="hero-title">Beautiful Lashes.<br><em>Unforgettable Confidence.</em></h1>
    <p class="lead">Discover your perfect lash look at The Luxe and Lash. From effortlessly natural to beautifully dramatic, enjoy personalized lash extensions, lifts, and tints — plus facials, massage, and waxing — designed to enhance your unique beauty.</p>
    <div class="btn-row"><a class="btn btn-gold" href="{VAGARO}" {EXT}>Book Your Appointment {ARROW}</a><a class="btn btn-outline" href="services.html">Explore Our Services</a></div>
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
    <p class="center muted mt">Also on our menu: facials, massage therapies, spa packages, waxing, brow lamination, and Queen Lash Training.</p>
    <div class="center"><a class="btn btn-outline" href="services.html">View Full Menu &amp; Prices {ARROW}</a></div>
  </div>
</section>

<section class="section alt" id="gallery">
  <div class="container">
    <div class="section-head reveal"><p class="eyebrow">Our Work</p><h2 class="display">Lash Gallery</h2></div>
    <ul class="gallery-grid reveal">{gallery}</ul>
  </div>
</section>

<section class="section">
  <div class="container two-col align-center">
    {img("studio.jpg", "Inside The Luxe and Lash studio in Lynnwood", "story-media reveal")}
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
    <p class="lead">See real reviews from our clients on Google and Vagaro, and tag <a class="gold" href="{IG}" target="_blank" rel="noopener">@theluxeandlash</a> to share your look.</p>
    <!-- Paste real client reviews here, one per block:
    <blockquote class="review"><p>"Review text"</p><footer>First name + last initial · Service</footer></blockquote>
    -->
    <div class="btn-row center"><a class="btn btn-outline" href="{VAGARO}" {EXT}>Read Reviews on Vagaro {ARROW}</a></div>
  </div>
</section>

{cta("Ready for Your Perfect Lash Look?", "Book your appointment today and experience the luxury of The Luxe and Lash.")}'''
    page("index.html", "Lash Extensions in Lynnwood, WA | The Luxe and Lash",
         "Lash extensions, lash lifts, facials, massage and waxing in Lynnwood, WA. Classic, hybrid, volume and mega volume sets. Call (425) 728-4277 or book online.",
         home, "index.html")

    # ------------------------------------------------ services
    jump = "".join(f'<li><a href="#{gid}">{gt}</a></li>' for gid, gt, *_ in MENU) + '<li><a href="#training">Lash Training</a></li>'
    groups = ""
    offers = []
    for i, (gid, gt, gd, rows, bookable) in enumerate(MENU, 1):
        trs = ""
        for name, desc, dur, price in rows:
            d = f'<span class="muted">{desc}</span>' if desc else ""
            trs += f'<li class="menu-row"><div class="menu-name"><strong>{name}</strong>{d}</div><span class="menu-dur">{dur}</span><span class="menu-price gold">{price}</span></li>'
            if bookable:
                num = price.split("/")[0].replace("$", "").replace("+", "").replace(",", "").strip().split("–")[0]
                offers.append({"@type": "Offer", "price": num, "priceCurrency": "USD",
                               "itemOffered": {"@type": "Service", "name": name.replace("&amp;", "&"), "category": gt.replace("&amp;", "&")}})
        book = f'<a class="btn btn-outline btn-sm" href="{VAGARO_SERVICES}" {EXT}>Book {gt} {ARROW}</a>' if bookable else ""
        groups += f'''<div class="svc-group reveal" id="{gid}">
  <div class="svc-group-head"><span class="num">{i:02d}</span><h2 class="title">{gt}</h2><p class="muted">{gd}</p></div>
  <ul class="menu-list">{trs}</ul>
  {book}
</div>'''
    tr_rows = "".join(f'<li class="menu-row"><div class="menu-name"><strong>{n}</strong></div><span class="menu-dur">{d}</span><span class="menu-price gold">{p}</span></li>' for n, d, p in TRAINING)
    pol = "".join(f"<li>{p}</li>" for p in POLICIES)
    faq_html, faq_schema = faq_block(FAQ)
    services = f'''<section class="page-hero"><div class="container narrow center">
  <p class="eyebrow">Services &amp; Pricing</p><h1 class="display-lg">Our Menu</h1>
  <p class="lead">Lash extensions, lifts and tints, facials, massage, and waxing in Lynnwood, WA — treatments designed to ease tension, nourish the skin, and calm the mind.</p>
  <ul class="jump-links">{jump}</ul>
</div></section>
<section class="section"><div class="container narrow-wide">{groups}
<div class="svc-group reveal" id="training">
  <div class="svc-group-head"><span class="num">{len(MENU)+1:02d}</span><h2 class="title">Queen Lash Training</h2>
  <p class="muted">New to the beauty industry or looking to expand your services? One-on-one eyelash extension training is the perfect choice — lash extensions are in high demand and a great way to grow your career.</p></div>
  <ul class="menu-list">{tr_rows}</ul>
  <a class="btn btn-outline btn-sm" href="sms:{TRAINING_TEXT_TEL}">Text {TRAINING_TEXT_DISPLAY} to Enroll {ARROW}</a>
</div>
</div></section>
<section class="section alt"><div class="container two-col">
  <div class="reveal"><p class="eyebrow">Good to Know</p><h2 class="display">Spa Etiquette &amp; Policies</h2><ul class="check-list">{pol}</ul></div>
  <div class="reveal"><p class="eyebrow">FAQ</p><h2 class="display">Common Questions</h2>{faq_html}</div>
</div></section>
{cta("Ready to Book?", "Choose your service and secure your appointment online.", "Appointments", ("contact.html", "Contact Us"))}'''
    svc_schema = {"@context": "https://schema.org", "@type": "OfferCatalog", "name": "The Luxe and Lash Services", "url": SITE + "services.html",
                  "itemListElement": offers}
    page("services.html", "Lash Extensions, Facials, Massage &amp; Waxing Prices | The Luxe and Lash Lynnwood",
         "Full menu and prices in Lynnwood, WA: lash extensions from $200, fills from $80, lash lift & tint $80, facials from $80, massage from $130, waxing from $12.",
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
  {img("studio.jpg", "The Luxe and Lash studio interior", "story-media reveal")}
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
    opts = "".join(f'<optgroup label="{g}">' + "".join(f"<option>{s}</option>" for s in items) + "</optgroup>" for g, items in ALL_SERVICES.items())
    hours_short = "Tue–Fri 10am–7pm · Sat 10am–6pm · Sun 11am–5pm · Mon Closed"
    book = f'''<section class="page-hero"><div class="container narrow center">
  <p class="eyebrow">Appointments</p><h1 class="display-lg">Book Your Visit.</h1>
  <p class="lead">Ready to elevate your lashes? Book online through Vagaro for instant confirmation, or send us a request below and we'll reach out to schedule your appointment.</p>
</div></section>
<section class="section"><div class="container two-col">
  <div class="card reveal"><h2 class="title">Book Instantly on Vagaro</h2>
    <p class="muted">The fastest way to secure your appointment. Browse real-time availability, choose your service and artist, and confirm your booking in minutes.</p>
    <a class="btn btn-gold" href="{VAGARO}" {EXT}>Book on Vagaro {ARROW}</a></div>
  <div class="card reveal"><p class="eyebrow">Good to Know</p>
    <dl class="info-list"><div><dt>Location</dt><dd><a href="{MAPS}" target="_blank" rel="noopener">{ADDR}</a></dd></div><div><dt>Hours</dt><dd>{hours_short}</dd></div>
    <div><dt>Arrival</dt><dd>Please arrive with clean, makeup-free lashes for all extension services.</dd></div>
    <div><dt>Cancellations</dt><dd>24-hour notice required to avoid a cancellation fee.</dd></div></dl></div>
</div></section>
<section class="section alt"><div class="container narrow">
  <div class="section-head center reveal"><p class="eyebrow">Prefer to Request?</p><h2 class="display">Send a Booking Request</h2>
  <p class="lead">Fill out the form below and we'll get back to you within 24 hours to confirm your appointment details.</p></div>
  <form class="form reveal" action="{FORM}" method="POST" data-ajax>
    <input type="hidden" name="_subject" value="New booking request — The Luxe and Lash"><input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="false">
    <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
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
         "Book lash extensions, facials, massage or waxing in Lynnwood, WA. Book online on Vagaro, call (425) 728-4277, or send a request and we'll confirm within 24 hours.",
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
    <div class="card reveal"><p class="eyebrow">Follow Along</p><ul class="follow"><li><a href="{IG}" target="_blank" rel="noopener">{ICON["ig"]} @theluxeandlash</a></li><li><a href="{FB}" target="_blank" rel="noopener">{ICON["fb"]} The Luxe and Lash</a></li><li><a href="tel:{PHONE_TEL}">{ICON["phone"]} {PHONE_DISPLAY}</a></li><li><a href="mailto:{EMAIL}">{ICON["mail"]} {EMAIL}</a></li><li><a href="{VAGARO}" {EXT}>{ICON["clock"]} Book on Vagaro</a></li></ul></div>
    <a class="btn btn-gold full" href="{VAGARO}" {EXT}>Book an Appointment {ARROW}</a>
  </div>
  <div class="reveal">
    <p class="eyebrow">Send a Message</p><h2 class="display">We'll Get Back to You</h2><p class="muted">Fill out the form and we'll respond within 24 hours.</p>
    <form class="form" action="{FORM}" method="POST" data-ajax>
      <input type="hidden" name="_subject" value="New message — The Luxe and Lash website"><input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="false">
      <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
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
<h2>Third-party services</h2><p>This site uses Vagaro for online booking, FormSubmit to deliver form submissions by email, Google Fonts, and an embedded Google Map. These providers process data under their own privacy policies.</p>
<h2>Your choices</h2><p>To ask us to update or delete information you have sent us, contact us at <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> or <a href="mailto:{EMAIL}">{EMAIL}</a>, or visit the studio at {ADDR}.</p>
<p class="muted small">Last updated: December 2026</p></div></section>'''
    page("privacy.html", "Privacy Policy | The Luxe and Lash", "How The Luxe and Lash collects and uses information submitted through its website.", privacy)
    terms = f'''<section class="page-hero"><div class="container narrow"><p class="eyebrow">Legal</p><h1 class="display-lg">Terms of Service</h1></div></section>
<section class="section"><div class="container narrow prose">
<h2>Appointments</h2><p>Reservations are recommended. Late arrivals may receive a shortened treatment. Booking requests sent through this website are not confirmed until we contact you.</p>
<h2>Cancellations</h2><p>Please give at least 24 hours' notice to cancel or reschedule. Late cancellations and no-shows may be charged a fee.</p>
<h2>Pricing</h2><p>Gratuity is not included in listed prices. Prices are subject to change without notice.</p>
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
    (OUT / ".nojekyll").write_text("")


if __name__ == "__main__":
    build()
    print("built", OUT)
