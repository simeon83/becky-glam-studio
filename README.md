# Becky Glam Studio — Website

A premium, production-ready static website for **Becky Glam Studio**, a beauty salon in Monrovia, Liberia.

## Structure

```
becky-glam-studio/
├── index.html            Home
├── about.html             About / Story / Mission / Vision / Meet Becky
├── services.html          Full service menu (17 services, benefits, pricing, duration)
├── gallery.html            Filterable masonry gallery + lightbox
├── pricing.html           Starter / Premium / Luxury packages
├── booking.html            Appointment booking form + WhatsApp shortcut
├── testimonials.html      Carousel + review grid
├── faq.html               Accordion FAQ
├── blog.html               Beauty journal / articles
├── contact.html           Contact form, map, hours, socials
├── privacy.html / terms.html
├── 404.html
├── sitemap.xml / robots.txt / netlify.toml
├── build.py                 Python generator that produces every HTML page
│                             from shared head/nav/footer templates — edit this
│                             file and re-run `python3 build.py` to regenerate
│                             the site instead of hand-editing HTML files.
└── assets/
    ├── css/style.css       Design tokens, glassmorphism, animations
    ├── js/main.js          Nav, loader, carousel, accordion, lightbox, forms
    └── img/                logo.jpg, hero-banner.jpg (brand assets)
```

## Editing content

All page content lives in `build.py` as Python strings/dicts (e.g. `SERVICES`,
`FAQS`, `REVIEWS`, `TIERS`, `GALLERY_ITEMS`). Edit the data there and run:

```bash
python3 build.py
```

This regenerates every `.html` file with consistent nav/footer.

## Deployment (Netlify)

1. Push this folder to a GitHub repository.
2. In Netlify: **New site from Git** → select the repo.
3. Build command: *(none needed)* — Publish directory: `.`
4. Netlify Forms are already wired (`data-netlify="true"` + honeypot fields)
   for the **booking**, **contact**, and **newsletter** forms — submissions
   will appear under Site settings → Forms once deployed.
5. Replace placeholder Google Map embed / social links in `build.py` with
   your real ones, then re-run the build.

## Real photography

The `assets/img/hero-banner.jpg` and `logo.jpg` files are the brand assets
provided. For full production launch, replace the repeated placeholder
gallery/service images with real studio photography for the strongest SEO
and visual impact (alt text is already written per image).

## Performance & accessibility notes

- Semantic HTML5, WCAG-conscious color contrast, visible focus states, skip link.
- `prefers-reduced-motion` respected across all animations.
- Images use `loading="lazy"` where below the fold.
- Tailwind is loaded via CDN for rapid iteration; for a maximum Lighthouse
  score in production, consider compiling Tailwind via its CLI/PostCSS build
  step to ship only the utilities actually used, rather than the CDN runtime.
