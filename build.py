# -*- coding: utf-8 -*-
"""
Build script for Becky Glam Studio static site.
Generates each HTML page from shared head/nav/footer templates plus
page-specific content defined in this file. Run with: python3 build.py
"""
import os
import json

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = ROOT

NAV_ITEMS = [
    ("index.html", "Home"),
    ("about.html", "About"),
    ("services.html", "Services"),
    ("gallery.html", "Gallery"),
    ("pricing.html", "Pricing"),
    ("booking.html", "Book Appointment"),
    ("testimonials.html", "Testimonials"),
    ("faq.html", "FAQ"),
    ("blog.html", "Blog"),
    ("contact.html", "Contact"),
]

SITE_NAME = "Becky Glam Studio"
PHONE_1 = "0777993434"
PHONE_2 = "0880072912"
WHATSAPP_LINK = "https://wa.me/231777993434"
ADDRESS = "Monrovia, Liberia"

def head(title, description, canonical, og_image="assets/img/hero-banner.jpg"):
    nav_items_json_ld = ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{description}">
<meta name="keywords" content="Beauty Salon Liberia, Beauty Salon Monrovia, Professional Makeup Liberia, Hair Styling Liberia, Bridal Makeup Liberia, Nail Salon Liberia, Beauty Studio Monrovia">
<meta name="robots" content="index, follow">
<link rel="canonical" href="https://beckyglamstudio.com/{canonical}">
<meta name="theme-color" content="#0D0D0D">

<!-- Open Graph -->
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="{og_image}">
<meta property="og:url" content="https://beckyglamstudio.com/{canonical}">
<meta property="og:site_name" content="{SITE_NAME}">

<!-- Twitter -->
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{description}">
<meta name="twitter:image" content="{og_image}">

<link rel="icon" type="image/jpeg" href="assets/img/logo.jpg">
<link rel="apple-touch-icon" href="assets/img/logo.jpg">

<!-- Fonts -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;0,700;0,800;1,600&family=Poppins:wght@300;400;500;600;700&family=Great+Vibes&display=swap" rel="stylesheet">

<!-- Tailwind (CDN, config extended for brand tokens) -->
<script src="https://cdn.tailwindcss.com"></script>
<script>
  tailwind.config = {{
    theme: {{
      extend: {{
        colors: {{
          pink: {{ DEFAULT: '#FF4FA3', deep: '#D6237E' }},
          gold: {{ DEFAULT: '#D4AF37', soft: '#E9CE7A' }},
          ink: '#0D0D0D',
          card: '#1B1517',
        }},
        fontFamily: {{
          display: ['Playfair Display', 'serif'],
          body: ['Poppins', 'sans-serif'],
          script: ['Great Vibes', 'cursive'],
        }}
      }}
    }}
  }}
</script>

<!-- Font Awesome -->
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">

<!-- AOS -->
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/aos/2.3.4/aos.css">

<link rel="stylesheet" href="assets/css/style.css">

<!-- Schema.org -->
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "BeautySalon",
  "name": "{SITE_NAME}",
  "image": "https://beckyglamstudio.com/assets/img/hero-banner.jpg",
  "telephone": ["+231{PHONE_1}", "+231{PHONE_2}"],
  "address": {{
    "@type": "PostalAddress",
    "addressLocality": "Monrovia",
    "addressCountry": "LR"
  }},
  "priceRange": "$$",
  "url": "https://beckyglamstudio.com",
  "sameAs": []
}}
</script>
</head>
"""

PRIMARY_NAV = [item for item in NAV_ITEMS if item[0] in
    ("index.html", "about.html", "services.html", "gallery.html", "pricing.html", "contact.html")]
MORE_NAV = [item for item in NAV_ITEMS if item[0] in
    ("testimonials.html", "faq.html", "blog.html")]

def nav(active):
    links = []
    for href, label in PRIMARY_NAV:
        cls = "nav-link" + (" active" if href == active else "")
        links.append(f'<a href="{href}" class="{cls}">{label}</a>')

    more_active = any(href == active for href, _ in MORE_NAV)
    more_links = "\n          ".join(
        f'<a href="{href}" role="menuitem" class="block px-4 py-2.5 text-sm text-white/85 hover:text-ink hover:bg-gradient-to-r hover:from-pink hover:to-gold rounded-lg transition-colors{" text-gold-soft" if href == active else ""}">{label}</a>'
        for href, label in MORE_NAV
    )
    links.insert(4, f'''<div class="relative" id="more-dropdown">
          <button id="more-toggle" aria-haspopup="true" aria-expanded="false" class="nav-link flex items-center gap-1.5{" active" if more_active else ""}">
            More <i class="fa-solid fa-chevron-down text-[10px] transition-transform"></i>
          </button>
          <div id="more-panel" role="menu" class="hidden absolute top-full left-1/2 -translate-x-1/2 mt-3 w-48 glass-card !bg-[#161213]/95 p-2 soft-shadow">
          {more_links}
          </div>
        </div>''')
    desktop_links = "\n        ".join(links)

    mobile_links = []
    for href, label in NAV_ITEMS:
        if href == "booking.html":
            continue
        cls = "nav-link block py-3.5 text-base border-b border-gold/10" + (" active" if href == active else "")
        mobile_links.append(f'<a href="{href}" class="{cls}">{label}</a>')
    mobile = "\n        ".join(mobile_links)

    return f"""
<a href="#main-content" class="skip-link">Skip to main content</a>
<header id="site-nav" class="glass-nav fixed top-0 left-0 right-0 z-40">
  <div class="max-w-7xl mx-auto px-5 md:px-8 flex items-center justify-between h-20">
    <a href="index.html" class="flex items-center gap-3 shrink-0" aria-label="{SITE_NAME} home">
      <img src="assets/img/logo.jpg" alt="{SITE_NAME} logo" class="w-14 h-14 rounded-full object-cover ring-1 ring-gold/60">
      <span class="font-display text-lg tracking-wide text-white hidden sm:block">Becky <span class="text-gold-soft">Glam Studio</span></span>
    </a>
    <nav class="hidden lg:flex items-center gap-6 text-[15px]" aria-label="Primary">
        {desktop_links}
    </nav>
    <div class="hidden lg:flex items-center gap-4">
      <a href="tel:+231{PHONE_1}" data-cms-tel="phone_1" class="text-sm text-white/80 hover:text-gold-soft transition-colors font-medium"><i class="fa-solid fa-phone mr-1.5"></i><span data-cms="phone_1">{PHONE_1}</span></a>
      <a href="booking.html" class="btn-primary text-sm !py-2.5 !px-5">Book Now</a>
    </div>
    <button id="nav-toggle" aria-expanded="false" aria-controls="mobile-menu" aria-label="Toggle navigation menu" class="lg:hidden text-2xl text-gold-soft">
      <i class="fa-solid fa-bars"></i>
    </button>
  </div>
  <div id="mobile-menu" class="hidden lg:hidden flex-col bg-ink/98 px-6 pb-6 border-t border-gold/10">
        {mobile}
    <a href="booking.html" class="btn-primary text-sm text-center mt-4">Book Appointment</a>
  </div>
</header>
"""

def footer():
    services_links = "\n          ".join([
        f'<li><a href="services.html#{slug}" class="hover:text-gold-soft transition-colors">{name}</a></li>'
        for slug, name in [
            ("makeup", "Professional Makeup"),
            ("bridal", "Bridal Makeup"),
            ("hair", "Hair Styling &amp; Braiding"),
            ("nails", "Nails &amp; Nail Art"),
            ("pedicure", "Manicure &amp; Pedicure"),
        ]
    ])
    quick_links = "\n          ".join([
        f'<li><a href="{href}" class="hover:text-gold-soft transition-colors">{label}</a></li>'
        for href, label in NAV_ITEMS
    ])
    return f"""
<footer class="bg-[#0A0A0A] border-t border-gold/10 pt-16 pb-8 mt-24">
  <div class="max-w-7xl mx-auto px-5 md:px-8 grid grid-cols-1 md:grid-cols-4 gap-10">
    <div>
      <a href="index.html" class="flex items-center gap-3 mb-4">
        <img src="assets/img/logo.jpg" alt="{SITE_NAME} logo" class="w-12 h-12 rounded-full object-cover ring-1 ring-gold/60">
        <span class="font-display text-lg text-white">Becky <span class="text-gold-soft">Glam Studio</span></span>
      </a>
      <p class="text-sm text-ink-muted leading-relaxed">Enhancing your beauty with style &amp; care. Liberia's home for makeup artistry, hair, nails and complete beauty solutions.</p>
      <div class="flex gap-3 mt-5">
        <a href="#" aria-label="Facebook" class="w-9 h-9 rounded-full border border-gold/25 flex items-center justify-center hover:bg-pink hover:border-pink transition-colors"><i class="fa-brands fa-facebook-f text-sm"></i></a>
        <a href="#" aria-label="Instagram" class="w-9 h-9 rounded-full border border-gold/25 flex items-center justify-center hover:bg-pink hover:border-pink transition-colors"><i class="fa-brands fa-instagram text-sm"></i></a>
        <a href="#" aria-label="TikTok" class="w-9 h-9 rounded-full border border-gold/25 flex items-center justify-center hover:bg-pink hover:border-pink transition-colors"><i class="fa-brands fa-tiktok text-sm"></i></a>
        <a href="{WHATSAPP_LINK}" data-cms-whatsapp="whatsapp_link" aria-label="WhatsApp" class="w-9 h-9 rounded-full border border-gold/25 flex items-center justify-center hover:bg-pink hover:border-pink transition-colors"><i class="fa-brands fa-whatsapp text-sm"></i></a>
      </div>
    </div>
    <div>
      <h3 class="font-display text-base text-gold-soft mb-4">Quick Links</h3>
      <ul class="space-y-2.5 text-sm text-ink-muted">
          {quick_links}
      </ul>
    </div>
    <div>
      <h3 class="font-display text-base text-gold-soft mb-4">Services</h3>
      <ul class="space-y-2.5 text-sm text-ink-muted">
          {services_links}
      </ul>
    </div>
    <div>
      <h3 class="font-display text-base text-gold-soft mb-4">Contact &amp; Hours</h3>
      <ul class="space-y-2.5 text-sm text-ink-muted">
        <li><i class="fa-solid fa-location-dot text-pink mr-2"></i><span data-cms="address">{ADDRESS}</span></li>
        <li><i class="fa-solid fa-phone text-pink mr-2"></i><a href="tel:+231{PHONE_1}" data-cms-tel="phone_1" class="hover:text-gold-soft"><span data-cms="phone_1">{PHONE_1}</span></a></li>
        <li><i class="fa-solid fa-phone text-pink mr-2"></i><a href="tel:+231{PHONE_2}" data-cms-tel="phone_2" class="hover:text-gold-soft"><span data-cms="phone_2">{PHONE_2}</span></a></li>
        <li><i class="fa-brands fa-whatsapp text-pink mr-2"></i><a href="{WHATSAPP_LINK}" data-cms-whatsapp="whatsapp_link" class="hover:text-gold-soft">Chat on WhatsApp</a></li>
        <li class="pt-2 border-t border-gold/10 mt-2">Mon–Sat: <span data-cms="hours_weekday">9:00 AM – 7:00 PM</span></li>
        <li>Sunday: <span data-cms="hours_sunday">12:00 PM – 5:00 PM</span></li>
      </ul>
    </div>
  </div>

  <div class="max-w-7xl mx-auto px-5 md:px-8 mt-12">
    <div class="glass-card p-6 md:p-8 flex flex-col md:flex-row items-center justify-between gap-5">
      <div>
        <h4 class="font-display text-xl text-white">Join our beauty circle</h4>
        <p class="text-sm text-ink-muted mt-1">Tips, seasonal offers and new looks — straight to your inbox.</p>
      </div>
      <form name="newsletter" method="POST" data-netlify="true" class="flex w-full md:w-auto gap-2" data-confirm="newsletter-confirm" data-demo-only>
        <input type="hidden" name="form-name" value="newsletter">
        <label for="newsletter-email" class="sr-only">Email address</label>
        <input id="newsletter-email" name="email" type="email" required placeholder="Your email address" class="field-input md:w-72">
        <button type="submit" class="btn-primary !px-6 whitespace-nowrap">Subscribe</button>
      </form>
      <p id="newsletter-confirm" class="hidden text-gold-soft text-sm font-medium"><i class="fa-solid fa-circle-check mr-1"></i> You're on the list — welcome to the glam circle!</p>
    </div>
  </div>

  <div class="max-w-7xl mx-auto px-5 md:px-8 mt-10 pt-6 border-t border-gold/10 flex flex-col md:flex-row items-center justify-between gap-3 text-xs text-ink-muted">
    <p>&copy; <span data-year></span> {SITE_NAME}. All rights reserved.</p>
    <div class="flex gap-5">
      <a href="privacy.html" class="hover:text-gold-soft">Privacy Policy</a>
      <a href="terms.html" class="hover:text-gold-soft">Terms of Service</a>
      <a href="admin/" class="hover:text-gold-soft"><i class="fa-solid fa-lock text-[10px] mr-1"></i>Staff Login</a>
    </div>
  </div>
</footer>
"""

def floats():
    return f"""
<div class="particle-field fixed inset-0 pointer-events-none z-0 overflow-hidden"></div>

<!-- AI Concierge: Amara -->
<div id="ai-tooltip">Hi! I'm Amara ✨ Ask me about services, pricing, or booking.</div>
<button id="ai-launcher" aria-label="Chat with Amara, our AI beauty concierge">
  <span class="pulse-ring" aria-hidden="true"></span>
  <i class="fa-solid fa-wand-magic-sparkles"></i>
</button>
<div id="ai-panel" role="dialog" aria-modal="false" aria-label="Chat with Amara, beauty concierge">
  <div id="ai-panel-header">
    <div class="ai-avatar">A</div>
    <div>
      <h3>Amara</h3>
      <p>Beauty Concierge · AI-powered</p>
    </div>
    <button id="ai-close" aria-label="Close chat"><i class="fa-solid fa-xmark"></i></button>
  </div>
  <div id="ai-messages">
    <div class="ai-bubble assistant">Hi there! I'm Amara, {SITE_NAME}'s virtual beauty concierge. Ask me about our services, pricing, hours, or how to book — I'm happy to help. ✨</div>
  </div>
  <div id="ai-quick-replies"></div>
  <p id="ai-disclaimer">AI-powered — for time-sensitive bookings, please confirm by phone.</p>
  <form id="ai-input-row">
    <label for="ai-input" class="sr-only">Message Amara</label>
    <input id="ai-input" type="text" autocomplete="off" placeholder="Ask about services, pricing, hours…" maxlength="500">
    <button id="ai-send" type="submit" aria-label="Send message"><i class="fa-solid fa-paper-plane"></i></button>
  </form>
</div>

<a id="whatsapp-float" href="{WHATSAPP_LINK}" data-cms-whatsapp="whatsapp_link" class="float-btn" aria-label="Chat with us on WhatsApp" target="_blank" rel="noopener">
  <i class="fa-brands fa-whatsapp"></i>
</a>
<button id="back-to-top" class="float-btn" aria-label="Back to top">
  <i class="fa-solid fa-arrow-up"></i>
</button>

<div id="cookie-notice" class="glass-card p-5 flex flex-col sm:flex-row items-center gap-4 soft-shadow">
  <p class="text-xs text-ink-muted flex-1">We use cookies to enhance your experience on our site. By continuing to browse, you agree to our <a href="privacy.html" class="text-gold-soft underline">Privacy Policy</a>.</p>
  <button id="cookie-accept" class="btn-primary !py-2 !px-5 text-xs whitespace-nowrap">Accept</button>
</div>

<div id="lightbox" role="dialog" aria-modal="true" aria-label="Image preview">
  <button class="lightbox-close absolute top-6 right-6 text-white text-3xl" aria-label="Close preview"><i class="fa-solid fa-xmark"></i></button>
  <img src="" alt="">
</div>
"""

SCRIPTS = """
<script src="https://cdnjs.cloudflare.com/ajax/libs/aos/2.3.4/aos.js"></script>
<script src="assets/js/main.js"></script>
<script src="assets/js/content-loader.js"></script>
<script src="assets/js/ai-assistant.js"></script>
<script>
  AOS.init({ once: true, duration: 800, easing: 'ease-out-cubic', offset: 60 });
</script>
"""

def render(filename, title, description, active, body, extra_head=""):
    html = head(title, description, filename) + extra_head + f"""
<body class="page-fade">
<div id="loader"><div class="loader-ring"></div></div>
{nav(active)}
<main id="main-content">
{body}
</main>
{footer()}
{floats()}
{SCRIPTS}
</body>
</html>"""
    path = os.path.join(OUT, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", filename)

PAGES = {}

# =====================================================================
# HOME PAGE
# =====================================================================
INDEX_BODY = """
<!-- HERO -->
<section class="relative min-h-screen flex items-center pt-32 pb-20 overflow-hidden">
  <div class="absolute inset-0 -z-10">
    <div class="absolute inset-0 bg-gradient-to-b from-ink via-ink to-[#150b10]"></div>
    <div class="absolute -top-32 -left-32 w-[520px] h-[520px] rounded-full bg-pink/10 blur-[120px]"></div>
    <div class="absolute -bottom-32 -right-20 w-[480px] h-[480px] rounded-full bg-gold/10 blur-[130px]"></div>
  </div>

  <div class="max-w-7xl mx-auto px-5 md:px-8 grid lg:grid-cols-2 gap-14 items-center w-full">
    <div data-aos="fade-right">
      <p class="eyebrow mb-5"><i class="fa-solid fa-heart text-pink mr-2"></i>Monrovia's Premium Beauty Destination</p>
      <h1 class="font-display text-4xl sm:text-5xl lg:text-6xl leading-[1.1] text-white">
        Beauty That <span class="grad-text italic">Inspires</span> Confidence
      </h1>
      <p class="mt-6 text-lg text-ink-muted max-w-xl leading-relaxed" data-cms="hero_subheadline">
        Professional Makeup, Hair Styling, Braiding, Nails, Manicure and Pedicure services in Monrovia, Liberia — crafted with precision, delivered with care.
      </p>
      <div class="mt-9 flex flex-wrap gap-4">
        <a href="booking.html" class="btn-primary">Book Appointment <i class="fa-solid fa-arrow-right"></i></a>
        <a href="services.html" class="btn-outline">Explore Services</a>
      </div>
      <div class="mt-10 flex items-center gap-6 text-sm text-ink-muted">
        <div class="flex -space-x-3">
          <span class="w-9 h-9 rounded-full bg-gradient-to-br from-pink to-gold border-2 border-ink"></span>
          <span class="w-9 h-9 rounded-full bg-gradient-to-br from-gold to-pink border-2 border-ink"></span>
          <span class="w-9 h-9 rounded-full bg-gradient-to-br from-pink-deep to-gold-soft border-2 border-ink"></span>
        </div>
        <p>Trusted by clients across Monrovia for every occasion</p>
      </div>
    </div>

    <div class="relative flex justify-center" data-aos="fade-left">
      <div class="brand-ring w-[320px] h-[320px] sm:w-[400px] sm:h-[400px]"></div>
      <div class="relative w-[280px] h-[280px] sm:w-[360px] sm:h-[360px] rounded-full overflow-hidden ring-4 ring-ink soft-shadow">
        <img src="assets/img/hero-banner.jpg" alt="Becky Glam Studio client with finished glam makeup look" class="w-full h-full object-cover object-[center_20%]">
      </div>
      <div class="absolute -bottom-4 -left-4 sm:left-0 glass-card px-5 py-4 flex items-center gap-3 soft-shadow">
        <i class="fa-solid fa-award text-gold text-xl"></i>
        <div class="text-left">
          <p class="text-sm font-semibold text-white leading-none">Est. Trust</p>
          <p class="text-xs text-ink-muted mt-1">Liberia's beauty circle</p>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- WELCOME -->
<section class="py-24 relative">
  <div class="max-w-5xl mx-auto px-5 text-center reveal" data-aos="fade-up">
    <p class="eyebrow mb-4">Welcome</p>
    <h2 class="font-display text-3xl sm:text-4xl text-white stroke-underline">Your Beauty Is Our <span class="font-script text-pink text-5xl align-middle">Priority</span></h2>
    <p class="mt-8 text-ink-muted text-lg leading-relaxed max-w-3xl mx-auto" data-cms="welcome_text">
      At Becky Glam Studio, every appointment is treated as a personal transformation. From bridal mornings to birthday glow-ups, our artists bring skill, hygiene and heart to every chair — enhancing your natural beauty with style and care, in a space built to feel as luxurious as the results.
    </p>
  </div>
</section>

<!-- FEATURED SERVICES -->
<section class="py-16">
  <div class="max-w-7xl mx-auto px-5 md:px-8">
    <div class="flex flex-col sm:flex-row sm:items-end justify-between gap-4 mb-12" data-aos="fade-up">
      <div>
        <p class="eyebrow mb-3">What We Do</p>
        <h2 class="font-display text-3xl sm:text-4xl text-white">Featured Services</h2>
      </div>
      <a href="services.html" class="text-gold-soft text-sm font-medium hover:text-pink transition-colors">View all services <i class="fa-solid fa-arrow-right ml-1"></i></a>
    </div>
    <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-6">
      <div class="glass-card p-7" data-aos="fade-up" data-aos-delay="0">
        <div class="w-14 h-14 rounded-2xl bg-pink/10 flex items-center justify-center text-pink text-2xl mb-5"><i class="fa-solid fa-wand-magic-sparkles"></i></div>
        <h3 class="font-display text-xl text-white mb-2">Professional Makeup</h3>
        <p class="text-sm text-ink-muted leading-relaxed">Flawless, camera-ready looks tailored to your skin and occasion.</p>
      </div>
      <div class="glass-card p-7" data-aos="fade-up" data-aos-delay="100">
        <div class="w-14 h-14 rounded-2xl bg-gold/10 flex items-center justify-center text-gold text-2xl mb-5"><i class="fa-solid fa-ring"></i></div>
        <h3 class="font-display text-xl text-white mb-2">Bridal Makeup</h3>
        <p class="text-sm text-ink-muted leading-relaxed">Long-wear, radiant bridal artistry for your most important day.</p>
      </div>
      <div class="glass-card p-7" data-aos="fade-up" data-aos-delay="200">
        <div class="w-14 h-14 rounded-2xl bg-pink/10 flex items-center justify-center text-pink text-2xl mb-5"><i class="fa-solid fa-scissors"></i></div>
        <h3 class="font-display text-xl text-white mb-2">Hair &amp; Braiding</h3>
        <p class="text-sm text-ink-muted leading-relaxed">Styling, braiding, wig installation and nourishing hair treatments.</p>
      </div>
      <div class="glass-card p-7" data-aos="fade-up" data-aos-delay="300">
        <div class="w-14 h-14 rounded-2xl bg-gold/10 flex items-center justify-center text-gold text-2xl mb-5"><i class="fa-solid fa-hand-sparkles"></i></div>
        <h3 class="font-display text-xl text-white mb-2">Nails &amp; Pedicure</h3>
        <p class="text-sm text-ink-muted leading-relaxed">Acrylics, gel polish, nail art, manicures and pampering pedicures.</p>
      </div>
    </div>
  </div>
</section>

<!-- WHY CHOOSE US -->
<section class="py-24 bg-gradient-to-b from-transparent via-[#150b10] to-transparent">
  <div class="max-w-7xl mx-auto px-5 md:px-8 grid lg:grid-cols-2 gap-14 items-center">
    <div data-aos="fade-right">
      <img src="assets/img/hero-banner.jpg" alt="Becky Glam Studio makeup artistry detail" class="rounded-3xl soft-shadow w-full object-cover h-[420px] object-top">
    </div>
    <div data-aos="fade-left">
      <p class="eyebrow mb-4">Why Choose Us</p>
      <h2 class="font-display text-3xl sm:text-4xl text-white mb-8 stroke-underline">The Becky Glam Difference</h2>
      <div class="space-y-6">
        <div class="flex gap-4">
          <div class="w-11 h-11 rounded-full bg-pink/15 flex items-center justify-center text-pink shrink-0"><i class="fa-solid fa-spa"></i></div>
          <div>
            <h3 class="font-display text-lg text-white mb-1">Hygiene-First Studio</h3>
            <p class="text-sm text-ink-muted">Sterilized tools and clean stations for every single client.</p>
          </div>
        </div>
        <div class="flex gap-4">
          <div class="w-11 h-11 rounded-full bg-gold/15 flex items-center justify-center text-gold shrink-0"><i class="fa-solid fa-star"></i></div>
          <div>
            <h3 class="font-display text-lg text-white mb-1">Skilled Artistry</h3>
            <p class="text-sm text-ink-muted">Trained specialists across makeup, hair, and nail categories.</p>
          </div>
        </div>
        <div class="flex gap-4">
          <div class="w-11 h-11 rounded-full bg-pink/15 flex items-center justify-center text-pink shrink-0"><i class="fa-solid fa-calendar-check"></i></div>
          <div>
            <h3 class="font-display text-lg text-white mb-1">Easy Booking</h3>
            <p class="text-sm text-ink-muted">Reserve your appointment online or instantly via WhatsApp.</p>
          </div>
        </div>
        <div class="flex gap-4">
          <div class="w-11 h-11 rounded-full bg-gold/15 flex items-center justify-center text-gold shrink-0"><i class="fa-solid fa-face-smile"></i></div>
          <div>
            <h3 class="font-display text-lg text-white mb-1">Client-First Care</h3>
            <p class="text-sm text-ink-muted">Consultations that listen before we ever pick up a brush.</p>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- STATS -->
<section class="py-20">
  <div class="max-w-6xl mx-auto px-5">
    <div class="glass-card grid grid-cols-2 md:grid-cols-4 gap-8 p-10 md:p-14 text-center" data-aos="zoom-in">
      <div>
        <p class="counter-num grad-text" data-target="1200" data-suffix="+" data-cms-target="stat_clients">0</p>
        <p class="text-xs text-ink-muted uppercase tracking-widest mt-2">Clients Glammed</p>
      </div>
      <div>
        <p class="counter-num grad-text" data-target="17" data-suffix="" data-cms-target="stat_services">0</p>
        <p class="text-xs text-ink-muted uppercase tracking-widest mt-2">Services Offered</p>
      </div>
      <div>
        <p class="counter-num grad-text" data-target="5" data-suffix=".0" data-cms-target="stat_rating">0</p>
        <p class="text-xs text-ink-muted uppercase tracking-widest mt-2">Average Rating</p>
      </div>
      <div>
        <p class="counter-num grad-text" data-target="98" data-suffix="%" data-cms-target="stat_satisfaction">0</p>
        <p class="text-xs text-ink-muted uppercase tracking-widest mt-2">Client Satisfaction</p>
      </div>
    </div>
  </div>
</section>

<!-- PROCESS -->
<section class="py-20">
  <div class="max-w-7xl mx-auto px-5 md:px-8">
    <div class="text-center mb-14" data-aos="fade-up">
      <p class="eyebrow mb-3">Our Process</p>
      <h2 class="font-display text-3xl sm:text-4xl text-white">From Consultation To Glam</h2>
    </div>
    <div class="grid md:grid-cols-4 gap-8">
      <div class="text-center" data-aos="fade-up" data-aos-delay="0">
        <div class="w-16 h-16 mx-auto rounded-full glass-card flex items-center justify-center text-pink text-xl mb-5"><i class="fa-solid fa-comments"></i></div>
        <h3 class="font-display text-lg text-white mb-2">Consultation</h3>
        <p class="text-sm text-ink-muted">We discuss your vision, skin, and occasion.</p>
      </div>
      <div class="text-center" data-aos="fade-up" data-aos-delay="100">
        <div class="w-16 h-16 mx-auto rounded-full glass-card flex items-center justify-center text-gold text-xl mb-5"><i class="fa-solid fa-calendar-days"></i></div>
        <h3 class="font-display text-lg text-white mb-2">Booking</h3>
        <p class="text-sm text-ink-muted">Choose your service, date and preferred time.</p>
      </div>
      <div class="text-center" data-aos="fade-up" data-aos-delay="200">
        <div class="w-16 h-16 mx-auto rounded-full glass-card flex items-center justify-center text-pink text-xl mb-5"><i class="fa-solid fa-brush"></i></div>
        <h3 class="font-display text-lg text-white mb-2">Transformation</h3>
        <p class="text-sm text-ink-muted">Our artists bring your look to life with care.</p>
      </div>
      <div class="text-center" data-aos="fade-up" data-aos-delay="300">
        <div class="w-16 h-16 mx-auto rounded-full glass-card flex items-center justify-center text-gold text-xl mb-5"><i class="fa-solid fa-camera"></i></div>
        <h3 class="font-display text-lg text-white mb-2">Reveal</h3>
        <p class="text-sm text-ink-muted">Step out glowing, confident, and camera-ready.</p>
      </div>
    </div>
  </div>
</section>

<!-- GALLERY PREVIEW -->
<section class="py-20">
  <div class="max-w-7xl mx-auto px-5 md:px-8">
    <div class="flex flex-col sm:flex-row sm:items-end justify-between gap-4 mb-12" data-aos="fade-up">
      <div>
        <p class="eyebrow mb-3">Our Work</p>
        <h2 class="font-display text-3xl sm:text-4xl text-white">Gallery Preview</h2>
      </div>
      <a href="gallery.html" class="text-gold-soft text-sm font-medium hover:text-pink transition-colors">View full gallery <i class="fa-solid fa-arrow-right ml-1"></i></a>
    </div>
    <div class="grid grid-cols-2 md:grid-cols-4 gap-5">
      <div class="rounded-2xl overflow-hidden soft-shadow" data-aos="fade-up"><img src="assets/img/hero-banner.jpg" alt="Glam makeup look by Becky Glam Studio" class="w-full h-56 object-cover object-top hover:scale-105 transition-transform duration-500"></div>
      <div class="rounded-2xl overflow-hidden soft-shadow" data-aos="fade-up" data-aos-delay="100"><img src="assets/img/hero-banner.jpg" alt="Bridal beauty styling" class="w-full h-56 object-cover object-[center_30%] hover:scale-105 transition-transform duration-500"></div>
      <div class="rounded-2xl overflow-hidden soft-shadow" data-aos="fade-up" data-aos-delay="200"><img src="assets/img/logo.jpg" alt="Becky Glam Studio brand mark" class="w-full h-56 object-cover hover:scale-105 transition-transform duration-500"></div>
      <div class="rounded-2xl overflow-hidden soft-shadow" data-aos="fade-up" data-aos-delay="300"><img src="assets/img/hero-banner.jpg" alt="Finished makeup application close up" class="w-full h-56 object-cover object-[center_10%] hover:scale-105 transition-transform duration-500"></div>
    </div>
  </div>
</section>

<!-- REVIEWS -->
<section class="py-20 bg-gradient-to-b from-transparent via-[#150b10] to-transparent">
  <div class="max-w-6xl mx-auto px-5">
    <div class="text-center mb-12" data-aos="fade-up">
      <p class="eyebrow mb-3">Client Love</p>
      <h2 class="font-display text-3xl sm:text-4xl text-white">Customer Reviews</h2>
    </div>
    <div class="grid md:grid-cols-3 gap-6">
      <div class="glass-card p-7" data-aos="fade-up">
        <div class="text-gold mb-3"><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i></div>
        <p class="text-sm text-ink-muted leading-relaxed">"My bridal makeup lasted the entire event and photographed beautifully. Becky's team truly understood my vision."</p>
        <p class="mt-5 text-sm font-semibold text-white">— Josephine T.</p>
      </div>
      <div class="glass-card p-7" data-aos="fade-up" data-aos-delay="100">
        <div class="text-gold mb-3"><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i></div>
        <p class="text-sm text-ink-muted leading-relaxed">"The studio is spotless and the braiding is so neat and gentle on my edges. My go-to place now."</p>
        <p class="mt-5 text-sm font-semibold text-white">— Marie K.</p>
      </div>
      <div class="glass-card p-7" data-aos="fade-up" data-aos-delay="200">
        <div class="text-gold mb-3"><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i></div>
        <p class="text-sm text-ink-muted leading-relaxed">"Booked my nails and pedicure together — professional, relaxing, and the nail art was stunning."</p>
        <p class="mt-5 text-sm font-semibold text-white">— Ruth A.</p>
      </div>
    </div>
  </div>
</section>

<!-- INSTAGRAM PLACEHOLDER -->
<section class="py-20">
  <div class="max-w-7xl mx-auto px-5 md:px-8 text-center" data-aos="fade-up">
    <p class="eyebrow mb-3">Follow The Glam</p>
    <h2 class="font-display text-3xl sm:text-4xl text-white mb-10">@BeckyGlamStudio on Instagram</h2>
    <div class="grid grid-cols-3 md:grid-cols-6 gap-3">
      <div class="aspect-square rounded-xl overflow-hidden"><img src="assets/img/hero-banner.jpg" alt="Instagram feed preview" class="w-full h-full object-cover"></div>
      <div class="aspect-square rounded-xl overflow-hidden"><img src="assets/img/logo.jpg" alt="Instagram feed preview" class="w-full h-full object-cover"></div>
      <div class="aspect-square rounded-xl overflow-hidden"><img src="assets/img/hero-banner.jpg" alt="Instagram feed preview" class="w-full h-full object-cover object-top"></div>
      <div class="aspect-square rounded-xl overflow-hidden"><img src="assets/img/hero-banner.jpg" alt="Instagram feed preview" class="w-full h-full object-cover object-bottom"></div>
      <div class="aspect-square rounded-xl overflow-hidden"><img src="assets/img/logo.jpg" alt="Instagram feed preview" class="w-full h-full object-cover"></div>
      <div class="aspect-square rounded-xl overflow-hidden"><img src="assets/img/hero-banner.jpg" alt="Instagram feed preview" class="w-full h-full object-cover object-left"></div>
    </div>
  </div>
</section>

<!-- CTA -->
<section class="py-20">
  <div class="max-w-5xl mx-auto px-5" data-aos="zoom-in">
    <div class="relative rounded-3xl overflow-hidden p-12 md:p-16 text-center soft-shadow" style="background:linear-gradient(135deg, rgba(255,79,163,.16), rgba(212,175,55,.1));">
      <div class="brand-ring w-56 h-56 mx-auto -mt-28 mb-4 opacity-40"></div>
      <h2 class="font-display text-3xl sm:text-4xl text-white mb-4">Ready To Feel Radiant?</h2>
      <p class="text-ink-muted max-w-xl mx-auto mb-8">Book your appointment today and let us make you look and feel amazing.</p>
      <div class="flex flex-wrap gap-4 justify-center">
        <a href="booking.html" class="btn-primary">Book Appointment</a>
        <a href="WA_LINK_PLACEHOLDER" class="btn-outline"><i class="fa-brands fa-whatsapp"></i> Chat on WhatsApp</a>
      </div>
    </div>
  </div>
</section>
""".replace("WA_LINK_PLACEHOLDER", WHATSAPP_LINK)

render(
    "index.html",
    "Becky Glam Studio | Premium Beauty Salon in Monrovia, Liberia",
    "Becky Glam Studio is Monrovia's premier beauty salon offering professional makeup, bridal makeup, hair styling, braiding, nails and pedicure services. Book your appointment today.",
    "index.html",
    INDEX_BODY,
)

# =====================================================================
# ABOUT PAGE
# =====================================================================
ABOUT_BODY = """
<section class="relative pt-40 pb-20 overflow-hidden">
  <div class="absolute inset-0 -z-10 bg-gradient-to-b from-ink to-[#150b10]"></div>
  <div class="max-w-5xl mx-auto px-5 text-center" data-aos="fade-up">
    <p class="eyebrow mb-4">About Us</p>
    <h1 class="font-display text-4xl sm:text-5xl text-white stroke-underline">Our <span class="grad-text italic">Story</span></h1>
  </div>
</section>

<section class="py-16">
  <div class="max-w-7xl mx-auto px-5 md:px-8 grid lg:grid-cols-2 gap-14 items-center">
    <div data-aos="fade-right">
      <div class="relative">
        <div class="brand-ring w-[110%] h-[110%] -top-[5%] -left-[5%]"></div>
        <img src="assets/img/hero-banner.jpg" alt="Becky, founder of Becky Glam Studio, applying makeup" class="relative rounded-3xl soft-shadow w-full h-[460px] object-cover object-[center_15%]">
      </div>
    </div>
    <div data-aos="fade-left">
      <p class="eyebrow mb-4">How It Began</p>
      <h2 class="font-display text-3xl sm:text-4xl text-white mb-6">A Chair, A Brush, A Calling</h2>
      <div data-cms-block="about_story">
      <p class="text-ink-muted leading-relaxed mb-4">Becky Glam Studio began with a simple belief: every woman deserves to feel like the best version of herself, without traveling outside Liberia to find that experience. What started as a single makeup chair in Monrovia has grown into a full beauty studio offering makeup artistry, hair styling, braiding, and nail care under one roof.</p>
      <p class="text-ink-muted leading-relaxed">Every service we offer is guided by the same standard we set on day one — clean tools, honest consultations, and results our clients are proud to wear out the door.</p>
      </div>
    </div>
  </div>
</section>

<section class="py-20 bg-gradient-to-b from-transparent via-[#150b10] to-transparent">
  <div class="max-w-7xl mx-auto px-5 md:px-8 grid md:grid-cols-2 gap-8">
    <div class="glass-card p-9" data-aos="fade-up">
      <div class="w-14 h-14 rounded-2xl bg-pink/10 flex items-center justify-center text-pink text-2xl mb-5"><i class="fa-solid fa-bullseye"></i></div>
      <h3 class="font-display text-2xl text-white mb-3">Our Mission</h3>
      <p class="text-ink-muted leading-relaxed" data-cms="about_mission">To enhance every client's natural beauty while providing exceptional beauty services in a clean, welcoming, luxurious, and professional environment.</p>
    </div>
    <div class="glass-card p-9" data-aos="fade-up" data-aos-delay="100">
      <div class="w-14 h-14 rounded-2xl bg-gold/10 flex items-center justify-center text-gold text-2xl mb-5"><i class="fa-solid fa-eye"></i></div>
      <h3 class="font-display text-2xl text-white mb-3">Our Vision</h3>
      <p class="text-ink-muted leading-relaxed" data-cms="about_vision">To become Liberia's most trusted beauty destination for makeup artistry, hair styling, nail care, and complete beauty solutions.</p>
    </div>
  </div>
</section>

<section class="py-20">
  <div class="max-w-7xl mx-auto px-5 md:px-8 grid lg:grid-cols-2 gap-14 items-center">
    <div data-aos="fade-right" class="order-2 lg:order-1">
      <p class="eyebrow mb-4">Meet The Founder</p>
      <h2 class="font-display text-3xl sm:text-4xl text-white mb-6">Meet Becky</h2>
      <div data-cms-block="meet_becky">
      <p class="text-ink-muted leading-relaxed mb-4">Becky founded the studio with years of hands-on artistry and an eye for detail that clients notice the moment they sit in the chair. Her approach blends technical skill with genuine listening — she designs every look around the person wearing it, not a trend.</p>
      <p class="text-ink-muted leading-relaxed">Today Becky leads a team of specialists trained in her standards of hygiene, precision, and care, so every client — whether it's their first visit or fiftieth — receives the same studio-quality experience.</p>
      </div>
    </div>
    <div class="order-1 lg:order-2" data-aos="fade-left">
      <img src="assets/img/logo.jpg" alt="Becky Glam Studio brand mark" class="rounded-3xl soft-shadow w-full h-[420px] object-cover bg-ink">
    </div>
  </div>
</section>

<section class="py-20 bg-gradient-to-b from-transparent via-[#150b10] to-transparent">
  <div class="max-w-7xl mx-auto px-5 md:px-8">
    <div class="text-center mb-14" data-aos="fade-up">
      <p class="eyebrow mb-3">What Guides Us</p>
      <h2 class="font-display text-3xl sm:text-4xl text-white">Our Beauty Philosophy</h2>
      <p class="text-ink-muted max-w-2xl mx-auto mt-4">Beauty work is trust work. Every value below shapes how we greet you, how we handle your hair and skin, and how we send you back into the world.</p>
    </div>
    <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-6">
CARDS_PLACEHOLDER
    </div>
  </div>
</section>

<section class="py-20">
  <div class="max-w-5xl mx-auto px-5 text-center" data-aos="zoom-in">
    <div class="relative rounded-3xl overflow-hidden p-12 md:p-16 soft-shadow" style="background:linear-gradient(135deg, rgba(255,79,163,.16), rgba(212,175,55,.1));">
      <h2 class="font-display text-3xl sm:text-4xl text-white mb-4">Why Choose Becky Glam Studio</h2>
      <p class="text-ink-muted max-w-2xl mx-auto mb-8">A hygienic studio, skilled artists, and a client-first philosophy — all in one convenient Monrovia location.</p>
      <a href="booking.html" class="btn-primary">Book Your Appointment</a>
    </div>
  </div>
</section>
"""

VALUES = [
    ("fa-user-tie", "Professionalism", "pink"),
    ("fa-heart", "Beauty", "gold"),
    ("fa-medal", "Excellence", "pink"),
    ("fa-palette", "Creativity", "gold"),
    ("fa-face-smile-beam", "Confidence", "pink"),
    ("fa-hand-sparkles", "Hygiene", "gold"),
    ("fa-thumbs-up", "Customer Satisfaction", "pink"),
]
cards = []
for i, (icon, label, color) in enumerate(VALUES):
    delay = (i % 4) * 100
    cards.append(f"""
      <div class="glass-card p-7 text-center" data-aos="fade-up" data-aos-delay="{delay}">
        <div class="w-14 h-14 mx-auto rounded-2xl bg-{color}/10 flex items-center justify-center text-{color} text-2xl mb-4"><i class="fa-solid {icon}"></i></div>
        <h3 class="font-display text-lg text-white">{label}</h3>
      </div>""")
ABOUT_BODY = ABOUT_BODY.replace("CARDS_PLACEHOLDER", "".join(cards))

render(
    "about.html",
    "About Us | Becky Glam Studio – Monrovia's Trusted Beauty Studio",
    "Learn the story behind Becky Glam Studio in Monrovia, Liberia — our mission, vision, founder Becky, and the beauty philosophy behind every service.",
    "about.html",
    ABOUT_BODY,
)

# =====================================================================
# SERVICES PAGE
# =====================================================================
SERVICES = [
    {
        "id": "makeup", "name": "Professional Makeup", "icon": "fa-wand-magic-sparkles",
        "desc": "Full-face makeup application tailored to your skin tone, features and the occasion — from soft natural glam to bold editorial looks.",
        "benefits": ["Long-wear, photo-ready finish", "Skin-matched foundation blending", "Personalized consultation before application"],
        "duration": "60–90 mins", "price": "Starting at $35",
    },
    {
        "id": "bridal", "name": "Bridal Makeup", "icon": "fa-ring",
        "desc": "Radiant, camera-durable bridal artistry designed to hold through vows, first dances and every photograph in between.",
        "benefits": ["Trial session included", "Waterproof, smudge-resistant products", "Touch-up kit provided on the day"],
        "duration": "90–120 mins", "price": "Starting at $120",
    },
    {
        "id": "birthday-makeup", "name": "Birthday Makeup", "icon": "fa-cake-candles",
        "desc": "Celebration-ready glam that photographs beautifully, matched to your outfit and the mood of your special day.",
        "benefits": ["Bold or soft-glam options", "Lash application included", "Quick touch-up guidance"],
        "duration": "45–60 mins", "price": "Starting at $30",
    },
    {
        "id": "graduation-makeup", "name": "Graduation Makeup", "icon": "fa-graduation-cap",
        "desc": "Polished, natural-leaning looks that photograph well under gown colors and outdoor ceremony lighting.",
        "benefits": ["Natural, long-wear finish", "Complements gown and cap colors", "Group booking discounts available"],
        "duration": "45–60 mins", "price": "Starting at $30",
    },
    {
        "id": "party-makeup", "name": "Party Makeup", "icon": "fa-champagne-glasses",
        "desc": "Statement looks for nights out, engagements and celebrations — glowing skin, defined eyes, and staying power.",
        "benefits": ["Customizable glam intensity", "False lash options", "Setting spray for all-night wear"],
        "duration": "45–60 mins", "price": "Starting at $30",
    },
    {
        "id": "photoshoot-makeup", "name": "Photoshoot Makeup", "icon": "fa-camera-retro",
        "desc": "Makeup engineered for the camera — controlled shine, precise contour, and tones that read true under studio lighting.",
        "benefits": ["HD-camera optimized products", "Contour built for your lighting setup", "On-location service available"],
        "duration": "60–90 mins", "price": "Starting at $40",
    },
    {
        "id": "hair", "name": "Hair Styling", "icon": "fa-scissors",
        "desc": "Blowouts, updos, curls and event styling shaped around your hair type and the look you're going for.",
        "benefits": ["Heat-protected styling", "Event-ready hold", "Style consultation included"],
        "duration": "45–75 mins", "price": "Starting at $25",
    },
    {
        "id": "braiding", "name": "Hair Braiding", "icon": "fa-grip-lines",
        "desc": "Neat, gentle braiding across a range of styles, sized and parted for comfort and lasting hold.",
        "benefits": ["Edge-friendly technique", "Custom parting and sizing", "Long-lasting neat finish"],
        "duration": "2–5 hrs (style dependent)", "price": "Starting at $20",
    },
    {
        "id": "wig", "name": "Wig Installation", "icon": "fa-user-ninja",
        "desc": "Secure, natural-looking wig installs with clean lace melting and styling to match your desired look.",
        "benefits": ["Natural hairline melt", "Secure, breathable install", "Styling included after fitting"],
        "duration": "60–120 mins", "price": "Starting at $35",
    },
    {
        "id": "hair-treatment", "name": "Hair Treatment", "icon": "fa-leaf",
        "desc": "Restorative deep-conditioning and scalp treatments that rebuild moisture and strength between styling sessions.",
        "benefits": ["Deep moisture restoration", "Scalp health focus", "Recommended every 4–6 weeks"],
        "duration": "30–45 mins", "price": "Starting at $18",
    },
    {
        "id": "nails", "name": "Nails", "icon": "fa-hand-sparkles",
        "desc": "Full nail services from shaping to polish, finished with precision and a smooth, salon-clean result.",
        "benefits": ["Sanitized tools per client", "Shape and length customization", "Cuticle care included"],
        "duration": "30–60 mins", "price": "Starting at $15",
    },
    {
        "id": "acrylic-nails", "name": "Acrylic Nails", "icon": "fa-mitten",
        "desc": "Durable acrylic extensions built to your preferred length and shape, finished smooth and even.",
        "benefits": ["Long-lasting durability", "Custom length and shape", "Chip-resistant finish"],
        "duration": "60–90 mins", "price": "Starting at $30",
    },
    {
        "id": "gel-polish", "name": "Gel Polish", "icon": "fa-droplet",
        "desc": "High-shine, chip-resistant gel color cured for a glossy finish that lasts weeks, not days.",
        "benefits": ["Weeks of chip-free wear", "High-gloss salon finish", "Wide color selection"],
        "duration": "40–50 mins", "price": "Starting at $20",
    },
    {
        "id": "nail-art", "name": "Nail Art", "icon": "fa-paintbrush",
        "desc": "Hand-painted detail work, from minimalist accents to fully custom designs for any occasion.",
        "benefits": ["Custom hand-painted designs", "Add-on to any nail service", "Seasonal design inspiration available"],
        "duration": "20–45 mins (add-on)", "price": "Starting at $10",
    },
    {
        "id": "manicure", "name": "Manicure", "icon": "fa-hand",
        "desc": "A complete hand treatment — shaping, cuticle care, exfoliation and polish for soft, well-groomed hands.",
        "benefits": ["Exfoliation and hand massage", "Cuticle and nail shaping", "Polish or gel finish options"],
        "duration": "35–45 mins", "price": "Starting at $18",
    },
    {
        "id": "pedicure", "name": "Pedicure", "icon": "fa-shoe-prints",
        "desc": "A relaxing foot treatment with soak, exfoliation, and polish, leaving feet soft, smooth and refreshed.",
        "benefits": ["Callus and cuticle care", "Relaxing soak and massage", "Polish or gel finish options"],
        "duration": "45–60 mins", "price": "Starting at $22",
    },
    {
        "id": "consultation", "name": "Beauty Consultation", "icon": "fa-comments",
        "desc": "A one-on-one session to map out the right services, routine and looks for your skin, hair and lifestyle.",
        "benefits": ["Personalized service roadmap", "Skin and hair type assessment", "No obligation to book same day"],
        "duration": "20–30 mins", "price": "Free with any booking",
    },
]

cards = []
for i, s in enumerate(SERVICES):
    delay = (i % 3) * 100
    benefits_html = "".join([f'<li class="flex items-center gap-2"><i class="fa-solid fa-check text-gold text-xs"></i>{b}</li>' for b in s["benefits"]])
    cards.append(f"""
    <div id="{s['id']}" class="glass-card overflow-hidden scroll-mt-28" data-aos="fade-up" data-aos-delay="{delay}">
      <div class="h-52 overflow-hidden">
        <img src="assets/img/hero-banner.jpg" alt="{s['name']} at Becky Glam Studio" class="w-full h-full object-cover hover:scale-105 transition-transform duration-500">
      </div>
      <div class="p-7">
        <div class="w-12 h-12 rounded-xl bg-pink/10 flex items-center justify-center text-pink text-xl mb-4"><i class="fa-solid {s['icon']}"></i></div>
        <h3 class="font-display text-xl text-white mb-2">{s['name']}</h3>
        <p class="text-sm text-ink-muted leading-relaxed mb-4">{s['desc']}</p>
        <ul class="text-xs text-ink-muted space-y-1.5 mb-5">{benefits_html}</ul>
        <div class="flex items-center justify-between text-xs text-ink-muted mb-5 pt-4 border-t border-gold/10">
          <span><i class="fa-regular fa-clock mr-1 text-gold"></i>{s['duration']}</span>
          <span class="text-gold-soft font-semibold">{s['price']}</span>
        </div>
        <a href="booking.html" class="btn-primary w-full justify-center text-sm !py-2.5">Book Now</a>
      </div>
    </div>""")

SERVICES_BODY = f"""
<section class="relative pt-40 pb-16 overflow-hidden">
  <div class="absolute inset-0 -z-10 bg-gradient-to-b from-ink to-[#150b10]"></div>
  <div class="max-w-5xl mx-auto px-5 text-center" data-aos="fade-up">
    <p class="eyebrow mb-4">What We Offer</p>
    <h1 class="font-display text-4xl sm:text-5xl text-white stroke-underline">Our <span class="grad-text italic">Services</span></h1>
    <p class="mt-6 text-ink-muted max-w-2xl mx-auto">Every service below includes a brief consultation, sanitized tools, and an artist matched to what you're looking for. Prices are starting points — your consultation confirms the final quote.</p>
  </div>
</section>

<section class="py-10">
  <div id="services-grid" class="max-w-7xl mx-auto px-5 md:px-8 grid sm:grid-cols-2 lg:grid-cols-3 gap-7">
    {''.join(cards)}
  </div>
</section>

<section class="py-20">
  <div class="max-w-5xl mx-auto px-5 text-center" data-aos="zoom-in">
    <div class="relative rounded-3xl overflow-hidden p-12 md:p-16 soft-shadow" style="background:linear-gradient(135deg, rgba(255,79,163,.16), rgba(212,175,55,.1));">
      <h2 class="font-display text-3xl sm:text-4xl text-white mb-4">Not Sure Which Service Fits?</h2>
      <p class="text-ink-muted max-w-xl mx-auto mb-8">Book a free beauty consultation and we'll map out the right services for your skin, hair, and occasion.</p>
      <a href="booking.html" class="btn-primary">Book A Consultation</a>
    </div>
  </div>
</section>
"""

render(
    "services.html",
    "Services | Makeup, Hair, Braiding &amp; Nails – Becky Glam Studio",
    "Explore Becky Glam Studio's full service menu: professional and bridal makeup, hair styling and braiding, wig installation, acrylic and gel nails, manicures and pedicures.",
    "services.html",
    SERVICES_BODY,
)

# =====================================================================
# GALLERY PAGE
# =====================================================================
GALLERY_ITEMS = [
    ("makeup", "Soft glam makeup application", "hero-banner.jpg", "h-72"),
    ("bridal", "Bridal makeup, radiant finish", "hero-banner.jpg", "h-96"),
    ("hair", "Styled updo hairstyle", "hero-banner.jpg", "h-64"),
    ("nails", "Gel polish manicure detail", "logo.jpg", "h-80"),
    ("braiding", "Neat protective braiding style", "hero-banner.jpg", "h-72"),
    ("pedicure", "Relaxing pedicure treatment", "hero-banner.jpg", "h-60"),
    ("makeup", "Bold editorial eye makeup", "hero-banner.jpg", "h-80"),
    ("bridal", "Bridal party glam session", "hero-banner.jpg", "h-64"),
    ("nails", "Custom hand-painted nail art", "logo.jpg", "h-72"),
    ("hair", "Blowout and curl styling", "hero-banner.jpg", "h-96"),
    ("braiding", "Long box braid style", "hero-banner.jpg", "h-72"),
    ("makeup", "Photoshoot-ready makeup look", "hero-banner.jpg", "h-64"),
]

CATEGORIES = ["all", "makeup", "hair", "braiding", "nails", "pedicure", "bridal"]
filter_buttons = "".join([
    f'<button class="filter-btn{" active" if c=="all" else ""}" data-filter="{c}">{c.capitalize()}</button>'
    for c in CATEGORIES
])

masonry_items = []
for cat, alt, img, h in GALLERY_ITEMS:
    masonry_items.append(f"""
    <div class="masonry-item {h}" data-category="{cat}">
      <img src="assets/img/{img}" alt="{alt} — Becky Glam Studio" class="w-full h-full object-cover" loading="lazy">
      <button class="masonry-overlay w-full text-left" data-lightbox-src="assets/img/{img}" data-lightbox-alt="{alt}" aria-label="View larger image: {alt}">
        <span class="text-xs uppercase tracking-widest text-gold-soft">{cat}</span>
        <span class="block text-white text-sm font-medium mt-1">{alt}</span>
      </button>
    </div>""")

GALLERY_BODY = f"""
<section class="relative pt-40 pb-14 overflow-hidden">
  <div class="absolute inset-0 -z-10 bg-gradient-to-b from-ink to-[#150b10]"></div>
  <div class="max-w-5xl mx-auto px-5 text-center" data-aos="fade-up">
    <p class="eyebrow mb-4">Our Portfolio</p>
    <h1 class="font-display text-4xl sm:text-5xl text-white stroke-underline">Beauty <span class="grad-text italic">Gallery</span></h1>
    <p class="mt-6 text-ink-muted max-w-2xl mx-auto">A look at real transformations from our studio — filter by category or click any image to view it up close.</p>
  </div>
</section>

<section class="pb-6">
  <div class="max-w-7xl mx-auto px-5 md:px-8 flex flex-wrap gap-3 justify-center" data-aos="fade-up">
    {filter_buttons}
  </div>
</section>

<section class="py-10">
  <div class="max-w-7xl mx-auto px-5 md:px-8">
    <div id="gallery-grid" class="masonry columns-1 sm:columns-2 lg:columns-3" data-aos="fade-up">
      {''.join(masonry_items)}
    </div>
  </div>
</section>

<section class="py-16">
  <div class="max-w-5xl mx-auto px-5 text-center" data-aos="zoom-in">
    <div class="relative rounded-3xl overflow-hidden p-12 md:p-16 soft-shadow" style="background:linear-gradient(135deg, rgba(255,79,163,.16), rgba(212,175,55,.1));">
      <h2 class="font-display text-3xl sm:text-4xl text-white mb-4">Love What You See?</h2>
      <p class="text-ink-muted max-w-xl mx-auto mb-8">Let's create your own look. Book your appointment and become our next transformation.</p>
      <a href="booking.html" class="btn-primary">Book Appointment</a>
    </div>
  </div>
</section>
"""

render(
    "gallery.html",
    "Gallery | Real Client Transformations – Becky Glam Studio",
    "Browse Becky Glam Studio's gallery of makeup, hair, braiding, nail and bridal transformations from our Monrovia beauty studio.",
    "gallery.html",
    GALLERY_BODY,
)

# =====================================================================
# PRICING PAGE
# =====================================================================
TIERS = [
    {
        "name": "Starter", "tagline": "Everyday polish", "price": "$25", "unit": "/ visit",
        "featured": False,
        "features": ["1 core service of your choice", "Basic consultation", "Standard finish products", "Approx. 45 min duration"],
    },
    {
        "name": "Premium", "tagline": "Most-booked package", "price": "$65", "unit": "/ visit",
        "featured": True,
        "features": ["2 services bundled (e.g. makeup + hair)", "Extended consultation", "Premium long-wear products", "Approx. 90 min duration", "Priority scheduling"],
    },
    {
        "name": "Luxury", "tagline": "Full glam experience", "price": "$140", "unit": "/ visit",
        "featured": False,
        "features": ["Full glam: makeup, hair &amp; nails", "In-depth consultation + trial option", "Premium products throughout", "Approx. 3 hrs duration", "Complimentary touch-up kit"],
    },
]

tier_cards = []
for t in TIERS:
    feat_html = "".join([f'<li class="flex items-start gap-2"><i class="fa-solid fa-check text-gold mt-1 text-xs"></i><span>{f}</span></li>' for f in t["features"]])
    ring = "border-2 border-pink shadow-[0_0_60px_-15px_rgba(255,79,163,.5)] scale-[1.03]" if t["featured"] else "border border-gold/20"
    badge = '<span class="absolute -top-4 left-1/2 -translate-x-1/2 bg-gradient-to-r from-pink to-gold text-ink text-xs font-bold px-4 py-1 rounded-full">Most Popular</span>' if t["featured"] else ""
    tier_cards.append(f"""
    <div class="relative glass-card {ring} p-9 flex flex-col" data-aos="fade-up">
      {badge}
      <h3 class="font-display text-2xl text-white mb-1">{t['name']}</h3>
      <p class="text-sm text-ink-muted mb-6">{t['tagline']}</p>
      <p class="mb-6"><span class="font-display text-4xl grad-text">{t['price']}</span> <span class="text-ink-muted text-sm">{t['unit']}</span></p>
      <ul class="text-sm text-ink-muted space-y-3 mb-8 flex-1">{feat_html}</ul>
      <a href="booking.html" class="btn-primary w-full justify-center">Book Now</a>
    </div>""")

PRICING_BODY = f"""
<section class="relative pt-40 pb-16 overflow-hidden">
  <div class="absolute inset-0 -z-10 bg-gradient-to-b from-ink to-[#150b10]"></div>
  <div class="max-w-5xl mx-auto px-5 text-center" data-aos="fade-up">
    <p class="eyebrow mb-4">Investment</p>
    <h1 class="font-display text-4xl sm:text-5xl text-white stroke-underline">Pricing <span class="grad-text italic">Packages</span></h1>
    <p class="mt-6 text-ink-muted max-w-2xl mx-auto">Simple packages built around how most clients book with us. Need something custom? Mention it during your consultation.</p>
  </div>
</section>

<section class="py-10">
  <div id="pricing-grid" class="max-w-6xl mx-auto px-5 md:px-8 grid md:grid-cols-3 gap-8 pt-4">
    {''.join(tier_cards)}
  </div>
  <p class="text-center text-xs text-ink-muted mt-10 max-w-xl mx-auto">Prices shown are starting rates for standard bookings. Final pricing for bridal parties, extensive braiding styles, or add-on nail art is confirmed during consultation.</p>
</section>

<section class="py-16">
  <div class="max-w-5xl mx-auto px-5 text-center" data-aos="zoom-in">
    <div class="relative rounded-3xl overflow-hidden p-12 md:p-16 soft-shadow" style="background:linear-gradient(135deg, rgba(255,79,163,.16), rgba(212,175,55,.1));">
      <h2 class="font-display text-3xl sm:text-4xl text-white mb-4">Ready To Choose Your Package?</h2>
      <p class="text-ink-muted max-w-xl mx-auto mb-8">Reserve your spot and we'll confirm every detail before your visit.</p>
      <a href="booking.html" class="btn-primary">Book Appointment</a>
    </div>
  </div>
</section>
"""

render(
    "pricing.html",
    "Pricing | Beauty Packages – Becky Glam Studio Monrovia",
    "See Starter, Premium and Luxury beauty packages at Becky Glam Studio in Monrovia, Liberia, covering makeup, hair, braiding and nail services.",
    "pricing.html",
    PRICING_BODY,
)

# =====================================================================
# BOOKING PAGE
# =====================================================================
service_options = "".join([f'<option value="{s["name"]}">{s["name"]}</option>' for s in SERVICES])

BOOKING_BODY = f"""
<section class="relative pt-40 pb-16 overflow-hidden">
  <div class="absolute inset-0 -z-10 bg-gradient-to-b from-ink to-[#150b10]"></div>
  <div class="max-w-5xl mx-auto px-5 text-center" data-aos="fade-up">
    <p class="eyebrow mb-4">Reserve Your Chair</p>
    <h1 class="font-display text-4xl sm:text-5xl text-white stroke-underline">Book Your <span class="grad-text italic">Appointment</span></h1>
    <p class="mt-6 text-ink-muted max-w-2xl mx-auto">Fill out the form below and our team will confirm your appointment by phone or WhatsApp within a few hours.</p>
  </div>
</section>

<section class="py-10">
  <div class="max-w-5xl mx-auto px-5 md:px-8 grid lg:grid-cols-5 gap-10">
    <div class="lg:col-span-3 glass-card p-8 md:p-10" data-aos="fade-up">
      <form name="booking" method="POST" data-netlify="true" netlify-honeypot="bot-field" data-confirm="booking-confirm" data-demo-only class="space-y-5">
        <input type="hidden" name="form-name" value="booking">
        <p class="hidden"><label>Don't fill this out: <input name="bot-field"></label></p>

        <div class="grid sm:grid-cols-2 gap-5">
          <div>
            <label for="b-name" class="field-label">Full Name</label>
            <input id="b-name" name="name" type="text" required placeholder="Your full name" class="field-input">
          </div>
          <div>
            <label for="b-phone" class="field-label">Phone Number</label>
            <input id="b-phone" name="phone" type="tel" required placeholder="e.g. 0777993434" class="field-input">
          </div>
        </div>

        <div>
          <label for="b-email" class="field-label">Email Address</label>
          <input id="b-email" name="email" type="email" placeholder="you@example.com" class="field-input">
        </div>

        <div>
          <label for="b-service" class="field-label">Service</label>
          <select id="b-service" name="service" required class="field-select">
            <option value="">Select a service</option>
            {service_options}
          </select>
        </div>

        <div class="grid sm:grid-cols-2 gap-5">
          <div>
            <label for="b-date" class="field-label">Preferred Date</label>
            <input id="b-date" name="date" type="date" required class="field-input">
          </div>
          <div>
            <label for="b-time" class="field-label">Preferred Time</label>
            <input id="b-time" name="time" type="time" required class="field-input">
          </div>
        </div>

        <div>
          <label for="b-notes" class="field-label">Notes (optional)</label>
          <textarea id="b-notes" name="notes" rows="4" placeholder="Tell us about your occasion, inspiration photos, allergies, etc." class="field-textarea"></textarea>
        </div>

        <button type="submit" class="btn-primary w-full justify-center">Confirm Appointment Request</button>
      </form>

      <div id="booking-confirm" class="hidden text-center py-8">
        <div class="w-16 h-16 mx-auto rounded-full bg-pink/15 flex items-center justify-center text-pink text-3xl mb-4"><i class="fa-solid fa-check"></i></div>
        <h3 class="font-display text-2xl text-white mb-2">Request Received!</h3>
        <p class="text-ink-muted">Thank you — our team will contact you shortly to confirm your appointment details.</p>
      </div>
    </div>

    <div class="lg:col-span-2 space-y-6">
      <div class="glass-card p-8" data-aos="fade-up" data-aos-delay="100">
        <h3 class="font-display text-xl text-white mb-4">Prefer To Book Instantly?</h3>
        <p class="text-sm text-ink-muted mb-5">Skip the form and message us directly on WhatsApp for a same-day reply.</p>
        <a href="{WHATSAPP_LINK}" data-cms-whatsapp="whatsapp_link" target="_blank" rel="noopener" class="btn-primary w-full justify-center !bg-[#25D366] !shadow-none"><i class="fa-brands fa-whatsapp"></i> Book on WhatsApp</a>
      </div>
      <div class="glass-card p-8" data-aos="fade-up" data-aos-delay="200">
        <h3 class="font-display text-xl text-white mb-4">Call The Studio</h3>
        <p class="text-sm text-ink-muted mb-4">Speak with our booking team directly.</p>
        <a href="tel:+231{PHONE_1}" data-cms-tel="phone_1" class="flex items-center gap-3 text-white mb-3 hover:text-gold-soft"><i class="fa-solid fa-phone text-pink"></i>{PHONE_1}</a>
        <a href="tel:+231{PHONE_2}" data-cms-tel="phone_2" class="flex items-center gap-3 text-white hover:text-gold-soft"><i class="fa-solid fa-phone text-pink"></i>{PHONE_2}</a>
      </div>
      <div class="glass-card p-8" data-aos="fade-up" data-aos-delay="300">
        <h3 class="font-display text-xl text-white mb-3">Studio Hours</h3>
        <div class="text-sm text-ink-muted space-y-2">
          <div class="flex justify-between"><span>Monday – Saturday</span><span class="text-gold-soft" data-cms="hours_weekday">9:00 AM – 7:00 PM</span></div>
          <div class="flex justify-between"><span>Sunday</span><span class="text-gold-soft" data-cms="hours_sunday">12:00 PM – 5:00 PM</span></div>
        </div>
      </div>
    </div>
  </div>
</section>
"""

render(
    "booking.html",
    "Book Appointment | Becky Glam Studio – Monrovia, Liberia",
    "Book your makeup, hair, braiding or nail appointment online at Becky Glam Studio, or reserve instantly via WhatsApp or phone.",
    "booking.html",
    BOOKING_BODY,
)

# =====================================================================
# TESTIMONIALS PAGE
# =====================================================================
REVIEWS = [
    ("Josephine T.", "Bridal Makeup", "My bridal makeup lasted the entire event and photographed beautifully. Becky's team truly understood my vision and kept me calm all morning."),
    ("Marie K.", "Hair Braiding", "The studio is spotless and the braiding is so neat and gentle on my edges. I've found my permanent hair spot in Monrovia."),
    ("Ruth A.", "Nails &amp; Pedicure", "Booked my nails and pedicure together — professional, relaxing, and the nail art was exactly what I showed them in my photo."),
    ("Comfort D.", "Party Makeup", "Got my makeup done for a friend's birthday and I did not recognize myself — in the best way. Booking again for New Year's."),
    ("Aisha M.", "Wig Installation", "The lace melt was flawless and it stayed secure through a full weekend of dancing. Highly recommend the wig install service."),
    ("Patience G.", "Graduation Makeup", "Natural but polished — exactly what I asked for on graduation day. The team was patient and on time."),
]

slides = []
for i, (name, service, quote) in enumerate(REVIEWS):
    slides.append(f"""
      <div class="carousel-slide px-2">
        <div class="glass-card p-10 md:p-12 max-w-3xl mx-auto text-center">
          <div class="text-gold text-lg mb-5"><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i></div>
          <p class="font-script text-3xl text-pink mb-4">&ldquo;</p>
          <p class="text-lg text-ink-muted leading-relaxed mb-8">{quote}</p>
          <div class="w-14 h-14 mx-auto rounded-full bg-gradient-to-br from-pink to-gold flex items-center justify-center text-ink font-display text-xl mb-3">{name[0]}</div>
          <p class="font-semibold text-white">{name}</p>
          <p class="text-xs text-gold-soft uppercase tracking-widest mt-1">{service}</p>
        </div>
      </div>""")

grid_cards = []
for name, service, quote in REVIEWS:
    grid_cards.append(f"""
    <div class="glass-card p-7" data-aos="fade-up">
      <div class="text-gold mb-3"><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i></div>
      <p class="text-sm text-ink-muted leading-relaxed">"{quote}"</p>
      <div class="mt-5 flex items-center gap-3">
        <div class="w-10 h-10 rounded-full bg-gradient-to-br from-pink to-gold flex items-center justify-center text-ink font-display">{name[0]}</div>
        <div>
          <p class="text-sm font-semibold text-white">{name}</p>
          <p class="text-xs text-gold-soft">{service}</p>
        </div>
      </div>
    </div>""")

TESTIMONIALS_BODY = f"""
<section class="relative pt-40 pb-16 overflow-hidden">
  <div class="absolute inset-0 -z-10 bg-gradient-to-b from-ink to-[#150b10]"></div>
  <div class="max-w-5xl mx-auto px-5 text-center" data-aos="fade-up">
    <p class="eyebrow mb-4">In Their Words</p>
    <h1 class="font-display text-4xl sm:text-5xl text-white stroke-underline">Client <span class="grad-text italic">Testimonials</span></h1>
  </div>
</section>

<section class="py-10 relative">
  <div class="max-w-4xl mx-auto px-5" data-aos="fade-up">
    <div class="overflow-hidden">
      <div id="testimonials-carousel" class="carousel-track">
        {''.join(slides)}
      </div>
    </div>
    <div class="flex items-center justify-center gap-6 mt-8">
      <button id="carousel-prev" aria-label="Previous testimonial" class="w-10 h-10 rounded-full border border-gold/30 text-gold-soft hover:bg-gold hover:text-ink transition-colors"><i class="fa-solid fa-chevron-left"></i></button>
      <div id="carousel-dots" class="flex items-center"></div>
      <button id="carousel-next" aria-label="Next testimonial" class="w-10 h-10 rounded-full border border-gold/30 text-gold-soft hover:bg-gold hover:text-ink transition-colors"><i class="fa-solid fa-chevron-right"></i></button>
    </div>
  </div>
</section>

<section class="py-16">
  <div class="max-w-7xl mx-auto px-5 md:px-8">
    <h2 class="font-display text-2xl text-white text-center mb-10" data-aos="fade-up">More Reviews From Our Clients</h2>
    <div id="testimonials-grid" class="grid md:grid-cols-3 gap-6">
      {''.join(grid_cards)}
    </div>
  </div>
</section>

<section class="py-16">
  <div class="max-w-5xl mx-auto px-5 text-center" data-aos="zoom-in">
    <div class="relative rounded-3xl overflow-hidden p-12 md:p-16 soft-shadow" style="background:linear-gradient(135deg, rgba(255,79,163,.16), rgba(212,175,55,.1));">
      <h2 class="font-display text-3xl sm:text-4xl text-white mb-4">Become Our Next Success Story</h2>
      <a href="booking.html" class="btn-primary mt-4 inline-flex">Book Appointment</a>
    </div>
  </div>
</section>
"""

render(
    "testimonials.html",
    "Testimonials | Client Reviews – Becky Glam Studio",
    "Read real client testimonials from Becky Glam Studio in Monrovia, Liberia, covering bridal makeup, hair braiding, nails and more.",
    "testimonials.html",
    TESTIMONIALS_BODY,
)

# =====================================================================
# FAQ PAGE
# =====================================================================
FAQS = [
    ("How do I book an appointment?", "You can book directly through our online booking form, message us on WhatsApp for an instant reply, or call either of our studio numbers."),
    ("What payment methods do you accept?", "We accept cash and mobile money payments at the studio. Payment details for larger bridal packages are confirmed during your consultation."),
    ("What are your opening hours?", "We're open Monday to Saturday from 9:00 AM to 7:00 PM, and Sunday from 12:00 PM to 5:00 PM."),
    ("Do I need to book in advance?", "We recommend booking at least 2–3 days ahead, and 2–3 weeks ahead for bridal or large group bookings, to guarantee your preferred time."),
    ("Can I reschedule or cancel my appointment?", "Yes — please notify us at least 24 hours in advance via phone or WhatsApp so we can offer your slot to another client."),
    ("Do you offer trial sessions for bridal makeup?", "Yes, a trial session is included in our bridal makeup package so we can perfect your look before the big day."),
    ("Is hair braiding gentle on natural hair and edges?", "Yes, our stylists use edge-friendly parting and tension techniques designed to protect your natural hairline."),
    ("How long does gel polish or acrylic nails last?", "Gel polish typically lasts 2–3 weeks and acrylics 3–4 weeks with proper care, depending on your nail growth and daily activity."),
    ("Can I bring reference photos for my makeup or nails?", "Absolutely — reference photos help our artists understand exactly the look you want and are welcomed during consultation."),
    ("Do you offer services for group events?", "Yes, we accommodate bridal parties, birthday groups and graduation groups. Please contact us in advance to arrange group scheduling."),
]

faq_items = []
for i, (q, a) in enumerate(FAQS):
    faq_items.append(f"""
    <div class="accordion-item" data-aos="fade-up">
      <button class="accordion-btn" aria-expanded="false" aria-controls="faq-panel-{i}">
        <span class="font-display text-lg text-white pr-6">{q}</span>
        <span class="accordion-icon text-xl"><i class="fa-solid fa-plus"></i></span>
      </button>
      <div id="faq-panel-{i}" class="accordion-panel">
        <p class="text-sm text-ink-muted leading-relaxed">{a}</p>
      </div>
    </div>""")

FAQ_BODY = f"""
<section class="relative pt-40 pb-16 overflow-hidden">
  <div class="absolute inset-0 -z-10 bg-gradient-to-b from-ink to-[#150b10]"></div>
  <div class="max-w-5xl mx-auto px-5 text-center" data-aos="fade-up">
    <p class="eyebrow mb-4">Got Questions?</p>
    <h1 class="font-display text-4xl sm:text-5xl text-white stroke-underline">Frequently Asked <span class="grad-text italic">Questions</span></h1>
  </div>
</section>

<section class="py-10 pb-20">
  <div id="faq-list" class="max-w-3xl mx-auto px-5">
    {''.join(faq_items)}
  </div>
</section>

<section class="py-6 pb-20">
  <div class="max-w-4xl mx-auto px-5 text-center" data-aos="fade-up">
    <p class="text-ink-muted mb-5">Still have a question?</p>
    <a href="contact.html" class="btn-outline">Contact Us</a>
  </div>
</section>
"""

render(
    "faq.html",
    "FAQ | Booking, Hours &amp; Services – Becky Glam Studio",
    "Answers to common questions about booking, payments, opening hours, hair, nails and makeup services at Becky Glam Studio in Monrovia.",
    "faq.html",
    FAQ_BODY,
)

# =====================================================================
# CONTACT PAGE
# =====================================================================
CONTACT_BODY = f"""
<section class="relative pt-40 pb-16 overflow-hidden">
  <div class="absolute inset-0 -z-10 bg-gradient-to-b from-ink to-[#150b10]"></div>
  <div class="max-w-5xl mx-auto px-5 text-center" data-aos="fade-up">
    <p class="eyebrow mb-4">Get In Touch</p>
    <h1 class="font-display text-4xl sm:text-5xl text-white stroke-underline">Contact <span class="grad-text italic">Us</span></h1>
    <p class="mt-6 text-ink-muted max-w-2xl mx-auto">Questions, group bookings, or just want to say hello? Reach us any of the ways below.</p>
  </div>
</section>

<section class="py-10">
  <div class="max-w-7xl mx-auto px-5 md:px-8 grid lg:grid-cols-5 gap-10">
    <div class="lg:col-span-2 space-y-5">
      <div class="glass-card p-7 flex gap-4" data-aos="fade-up">
        <div class="w-12 h-12 rounded-xl bg-pink/10 flex items-center justify-center text-pink text-xl shrink-0"><i class="fa-solid fa-location-dot"></i></div>
        <div>
          <h3 class="font-display text-lg text-white mb-1">Studio Address</h3>
          <p class="text-sm text-ink-muted" data-cms="address">{ADDRESS}</p>
        </div>
      </div>
      <div class="glass-card p-7 flex gap-4" data-aos="fade-up" data-aos-delay="100">
        <div class="w-12 h-12 rounded-xl bg-gold/10 flex items-center justify-center text-gold text-xl shrink-0"><i class="fa-solid fa-phone"></i></div>
        <div>
          <h3 class="font-display text-lg text-white mb-1">Phone</h3>
          <a href="tel:+231{PHONE_1}" data-cms-tel="phone_1" class="block text-sm text-ink-muted hover:text-gold-soft">{PHONE_1}</a>
          <a href="tel:+231{PHONE_2}" data-cms-tel="phone_2" class="block text-sm text-ink-muted hover:text-gold-soft">{PHONE_2}</a>
        </div>
      </div>
      <div class="glass-card p-7 flex gap-4" data-aos="fade-up" data-aos-delay="200">
        <div class="w-12 h-12 rounded-xl bg-pink/10 flex items-center justify-center text-pink text-xl shrink-0"><i class="fa-brands fa-whatsapp"></i></div>
        <div>
          <h3 class="font-display text-lg text-white mb-1">WhatsApp</h3>
          <a href="{WHATSAPP_LINK}" data-cms-whatsapp="whatsapp_link" class="text-sm text-ink-muted hover:text-gold-soft">Chat with us instantly</a>
        </div>
      </div>
      <div class="glass-card p-7 flex gap-4" data-aos="fade-up" data-aos-delay="300">
        <div class="w-12 h-12 rounded-xl bg-gold/10 flex items-center justify-center text-gold text-xl shrink-0"><i class="fa-solid fa-clock"></i></div>
        <div>
          <h3 class="font-display text-lg text-white mb-1">Business Hours</h3>
          <p class="text-sm text-ink-muted">Mon–Sat: <span data-cms="hours_weekday">9:00 AM – 7:00 PM</span></p>
          <p class="text-sm text-ink-muted">Sunday: <span data-cms="hours_sunday">12:00 PM – 5:00 PM</span></p>
        </div>
      </div>
      <div class="flex gap-3 pt-2" data-aos="fade-up" data-aos-delay="400">
        <a href="#" aria-label="Facebook" class="w-11 h-11 rounded-full border border-gold/25 flex items-center justify-center hover:bg-pink hover:border-pink transition-colors"><i class="fa-brands fa-facebook-f"></i></a>
        <a href="#" aria-label="Instagram" class="w-11 h-11 rounded-full border border-gold/25 flex items-center justify-center hover:bg-pink hover:border-pink transition-colors"><i class="fa-brands fa-instagram"></i></a>
        <a href="#" aria-label="TikTok" class="w-11 h-11 rounded-full border border-gold/25 flex items-center justify-center hover:bg-pink hover:border-pink transition-colors"><i class="fa-brands fa-tiktok"></i></a>
      </div>
    </div>

    <div class="lg:col-span-3 glass-card p-8 md:p-10" data-aos="fade-up" data-aos-delay="150">
      <h2 class="font-display text-2xl text-white mb-6">Send Us A Message</h2>
      <form name="contact" method="POST" data-netlify="true" netlify-honeypot="bot-field" data-confirm="contact-confirm" data-demo-only class="space-y-5">
        <input type="hidden" name="form-name" value="contact">
        <p class="hidden"><label>Don't fill this out: <input name="bot-field"></label></p>
        <div class="grid sm:grid-cols-2 gap-5">
          <div>
            <label for="c-name" class="field-label">Full Name</label>
            <input id="c-name" name="name" type="text" required placeholder="Your name" class="field-input">
          </div>
          <div>
            <label for="c-email" class="field-label">Email Address</label>
            <input id="c-email" name="email" type="email" required placeholder="you@example.com" class="field-input">
          </div>
        </div>
        <div>
          <label for="c-subject" class="field-label">Subject</label>
          <input id="c-subject" name="subject" type="text" placeholder="What's this about?" class="field-input">
        </div>
        <div>
          <label for="c-message" class="field-label">Message</label>
          <textarea id="c-message" name="message" rows="5" required placeholder="Tell us how we can help" class="field-textarea"></textarea>
        </div>
        <button type="submit" class="btn-primary w-full justify-center">Send Message</button>
      </form>
      <div id="contact-confirm" class="hidden text-center py-8">
        <div class="w-16 h-16 mx-auto rounded-full bg-pink/15 flex items-center justify-center text-pink text-3xl mb-4"><i class="fa-solid fa-check"></i></div>
        <h3 class="font-display text-2xl text-white mb-2">Message Sent!</h3>
        <p class="text-ink-muted">Thanks for reaching out — we'll get back to you soon.</p>
      </div>
    </div>
  </div>
</section>

<section class="pb-20">
  <div class="max-w-7xl mx-auto px-5 md:px-8" data-aos="fade-up">
    <div class="rounded-3xl overflow-hidden soft-shadow border border-gold/15 h-80 relative">
      <iframe title="Becky Glam Studio location map — Monrovia, Liberia" class="w-full h-full grayscale contrast-125" style="filter:invert(92%) hue-rotate(180deg);" loading="lazy" referrerpolicy="no-referrer-when-downgrade"
        src="https://www.google.com/maps?q=Monrovia,Liberia&output=embed"></iframe>
    </div>
  </div>
</section>
"""

render(
    "contact.html",
    "Contact Us | Becky Glam Studio – Monrovia, Liberia",
    "Get in touch with Becky Glam Studio in Monrovia, Liberia. Call, WhatsApp, or send a message to book your beauty appointment.",
    "contact.html",
    CONTACT_BODY,
)

# =====================================================================
# BLOG PAGE
# =====================================================================
POSTS = [
    ("5 Makeup Tips For Long-Lasting Wear In Liberia's Climate", "Makeup Tips", "How to keep your foundation, lashes and lipstick fresh through heat and humidity, from priming to setting spray technique."),
    ("Bridal Beauty Timeline: What To Book And When", "Bridal", "A month-by-month guide to booking trials, treatments and your big-day appointment so everything lines up perfectly."),
    ("Protective Braiding Styles That Are Gentle On Edges", "Hair", "Our stylists break down which braid sizes and parting techniques protect your hairline while still looking sharp."),
    ("Gel Vs. Acrylic: Which Nail Service Is Right For You?", "Nails", "A simple comparison of durability, maintenance and look to help you choose your next nail appointment."),
    ("Beauty Consultation 101: What To Expect At Your First Visit", "Studio Life", "What happens in our free consultation, and how to make the most of it before booking your service."),
    ("Aftercare Guide: Making Your Pedicure Last Longer", "Skincare", "Simple at-home habits that extend the life of your pedicure and keep your feet soft between visits."),
]

blog_cards = []
for i, (title, cat, excerpt) in enumerate(POSTS):
    delay = (i % 3) * 100
    blog_cards.append(f"""
    <article class="glass-card overflow-hidden" data-aos="fade-up" data-aos-delay="{delay}">
      <div class="h-48 overflow-hidden">
        <img src="assets/img/hero-banner.jpg" alt="{title}" class="w-full h-full object-cover hover:scale-105 transition-transform duration-500">
      </div>
      <div class="p-7">
        <span class="eyebrow">{cat}</span>
        <h3 class="font-display text-xl text-white mt-3 mb-3 leading-snug">{title}</h3>
        <p class="text-sm text-ink-muted leading-relaxed mb-5">{excerpt}</p>
        <a href="contact.html" class="text-gold-soft text-sm font-medium hover:text-pink transition-colors">Read more <i class="fa-solid fa-arrow-right ml-1"></i></a>
      </div>
    </article>""")

BLOG_BODY = f"""
<section class="relative pt-40 pb-16 overflow-hidden">
  <div class="absolute inset-0 -z-10 bg-gradient-to-b from-ink to-[#150b10]"></div>
  <div class="max-w-5xl mx-auto px-5 text-center" data-aos="fade-up">
    <p class="eyebrow mb-4">Beauty Journal</p>
    <h1 class="font-display text-4xl sm:text-5xl text-white stroke-underline">Our <span class="grad-text italic">Blog</span></h1>
    <p class="mt-6 text-ink-muted max-w-2xl mx-auto">Tips, guides and studio stories from the Becky Glam Studio team.</p>
  </div>
</section>

<section class="py-10 pb-20">
  <div class="max-w-7xl mx-auto px-5 md:px-8 grid sm:grid-cols-2 lg:grid-cols-3 gap-7">
    {''.join(blog_cards)}
  </div>
</section>
"""

render(
    "blog.html",
    "Blog | Beauty Tips &amp; Guides – Becky Glam Studio",
    "Makeup tips, bridal beauty guides, hair and nail care advice from the Becky Glam Studio team in Monrovia, Liberia.",
    "blog.html",
    BLOG_BODY,
)

# =====================================================================
# 404 PAGE
# =====================================================================
NOTFOUND_BODY = """
<section class="min-h-[80vh] flex items-center justify-center pt-32 pb-20">
  <div class="max-w-2xl mx-auto px-5 text-center" data-aos="zoom-in">
    <div class="brand-ring w-40 h-40 mx-auto mb-2 opacity-60"></div>
    <p class="font-display text-8xl grad-text -mt-24 mb-4">404</p>
    <h1 class="font-display text-3xl text-white mb-4">This Page Stepped Out For A Touch-Up</h1>
    <p class="text-ink-muted mb-8">The page you're looking for doesn't exist or may have moved. Let's get you back to something beautiful.</p>
    <div class="flex flex-wrap gap-4 justify-center">
      <a href="index.html" class="btn-primary">Back To Home</a>
      <a href="services.html" class="btn-outline">View Services</a>
    </div>
  </div>
</section>
"""

render(
    "404.html",
    "Page Not Found | Becky Glam Studio",
    "The page you're looking for could not be found. Return to Becky Glam Studio's homepage to explore our beauty services.",
    "",
    NOTFOUND_BODY,
)

print("ALL PAGES BUILT")

# =====================================================================
# PRIVACY & TERMS (simple legal pages, linked from footer)
# =====================================================================
PRIVACY_BODY = f"""
<section class="relative pt-40 pb-20 overflow-hidden">
  <div class="absolute inset-0 -z-10 bg-gradient-to-b from-ink to-[#150b10]"></div>
  <div class="max-w-3xl mx-auto px-5" data-aos="fade-up">
    <p class="eyebrow mb-4 text-center">Legal</p>
    <h1 class="font-display text-4xl text-white text-center mb-10 stroke-underline">Privacy Policy</h1>
    <div class="glass-card p-8 md:p-10 space-y-6 text-sm text-ink-muted leading-relaxed">
      <p>Becky Glam Studio ("we", "us") respects your privacy. This policy explains what information we collect through this website and how it is used.</p>
      <div>
        <h2 class="font-display text-lg text-white mb-2">Information We Collect</h2>
        <p>When you use our booking or contact forms, we collect your name, phone number, email address, and any details you choose to share about your appointment.</p>
      </div>
      <div>
        <h2 class="font-display text-lg text-white mb-2">How We Use Your Information</h2>
        <p>We use this information solely to confirm appointments, respond to inquiries, and — if you opt in — send occasional newsletter updates about the studio.</p>
      </div>
      <div>
        <h2 class="font-display text-lg text-white mb-2">Cookies</h2>
        <p>This site uses a small cookie to remember that you've acknowledged our cookie notice. We do not use tracking cookies for advertising.</p>
      </div>
      <div>
        <h2 class="font-display text-lg text-white mb-2">Contact Us</h2>
        <p>Questions about this policy can be directed to us via the <a href="contact.html" class="text-gold-soft underline">contact page</a> or by phone at {PHONE_1}.</p>
      </div>
      <p class="text-xs text-ink-muted/70 pt-4 border-t border-gold/10">Last updated: 2026.</p>
    </div>
  </div>
</section>
"""
render("privacy.html", "Privacy Policy | Becky Glam Studio", "Read the Becky Glam Studio privacy policy covering how we collect and use information submitted through our website.", "", PRIVACY_BODY)

TERMS_BODY = """
<section class="relative pt-40 pb-20 overflow-hidden">
  <div class="absolute inset-0 -z-10 bg-gradient-to-b from-ink to-[#150b10]"></div>
  <div class="max-w-3xl mx-auto px-5" data-aos="fade-up">
    <p class="eyebrow mb-4 text-center">Legal</p>
    <h1 class="font-display text-4xl text-white text-center mb-10 stroke-underline">Terms of Service</h1>
    <div class="glass-card p-8 md:p-10 space-y-6 text-sm text-ink-muted leading-relaxed">
      <div>
        <h2 class="font-display text-lg text-white mb-2">Appointments</h2>
        <p>Appointment requests submitted online or via WhatsApp are confirmed by our team before being finalized. Please arrive on time; late arrivals may result in a shortened service.</p>
      </div>
      <div>
        <h2 class="font-display text-lg text-white mb-2">Cancellations</h2>
        <p>We ask for at least 24 hours' notice for cancellations or rescheduling so we can offer the time slot to another client.</p>
      </div>
      <div>
        <h2 class="font-display text-lg text-white mb-2">Pricing</h2>
        <p>Prices listed on this website are starting rates and may vary based on hair length, style complexity, or add-on services confirmed during consultation.</p>
      </div>
      <div>
        <h2 class="font-display text-lg text-white mb-2">Website Use</h2>
        <p>Content on this website, including images and the Becky Glam Studio brand mark, is the property of Becky Glam Studio and may not be reproduced without permission.</p>
      </div>
      <p class="text-xs text-ink-muted/70 pt-4 border-t border-gold/10">Last updated: 2026.</p>
    </div>
  </div>
</section>
"""
render("terms.html", "Terms of Service | Becky Glam Studio", "Terms of service for booking appointments and using the Becky Glam Studio website.", "", TERMS_BODY)

print("LEGAL PAGES BUILT")

# =====================================================================
# CONTENT JSON EXPORT — powers the Decap CMS admin panel.
# These files are the single source of truth for editable text content.
# content-loader.js fetches them at runtime and overlays the latest
# CMS-edited copy onto the statically-baked HTML (which stays as a
# fast, SEO-friendly, no-JS fallback).
# =====================================================================
CONTENT_DIR = os.path.join(ROOT, "content")
os.makedirs(CONTENT_DIR, exist_ok=True)

def write_json(name, data):
    path = os.path.join(CONTENT_DIR, name)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print("wrote content/" + name)

write_json("site.json", {
    "business_name": SITE_NAME,
    "tagline": "Enhancing Your Beauty with Style & Care",
    "phone_1": PHONE_1,
    "phone_2": PHONE_2,
    "whatsapp_link": WHATSAPP_LINK,
    "address": ADDRESS,
    "hours_weekday": "9:00 AM – 7:00 PM",
    "hours_sunday": "12:00 PM – 5:00 PM",
    "hero_headline": "Beauty That Inspires Confidence",
    "hero_subheadline": "Professional Makeup, Hair Styling, Braiding, Nails, Manicure and Pedicure Services in Monrovia, Liberia.",
    "welcome_text": "At Becky Glam Studio, every appointment is treated as a personal transformation. From bridal mornings to birthday glow-ups, our artists bring skill, hygiene and heart to every chair — enhancing your natural beauty with style and care, in a space built to feel as luxurious as the results.",
    "about_story": "Becky Glam Studio began with a simple belief: every woman deserves to feel like the best version of herself, without traveling outside Liberia to find that experience. What started as a single makeup chair in Monrovia has grown into a full beauty studio offering makeup artistry, hair styling, braiding, and nail care under one roof. Every service we offer is guided by the same standard we set on day one — clean tools, honest consultations, and results our clients are proud to wear out the door.",
    "about_mission": "To enhance every client's natural beauty while providing exceptional beauty services in a clean, welcoming, luxurious, and professional environment.",
    "about_vision": "To become Liberia's most trusted beauty destination for makeup artistry, hair styling, nail care, and complete beauty solutions.",
    "meet_becky": "Becky founded the studio with years of hands-on artistry and an eye for detail that clients notice the moment they sit in the chair. Her approach blends technical skill with genuine listening — she designs every look around the person wearing it, not a trend. Today Becky leads a team of specialists trained in her standards of hygiene, precision, and care, so every client — whether it's their first visit or fiftieth — receives the same studio-quality experience.",
    "stat_clients": 1200,
    "stat_services": 17,
    "stat_rating": "5.0",
    "stat_satisfaction": 98,
})

write_json("services.json", SERVICES)
write_json("pricing.json", TIERS)
write_json("faq.json", [{"question": q, "answer": a} for q, a in FAQS])
write_json("testimonials.json", [{"name": n, "service": s, "quote": q} for n, s, q in REVIEWS])
write_json("gallery.json", [{"category": c, "alt": a, "image": img, "height": h} for c, a, img, h in GALLERY_ITEMS])
write_json("values.json", [{"icon": i, "label": l, "color": c} for i, l, c in VALUES])

print("CONTENT JSON EXPORTED")
