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

## Admin login & editable content (Decap CMS)

Non-technical staff can log in at **yoursite.com/admin/** and edit site text,
services, pricing, FAQ, testimonials, and gallery captions — changes go live
automatically (Netlify redeploys on every save, usually under a minute).

**One-time setup in the Netlify dashboard** (this can't be done from files alone):

1. Deploy the site via **GitHub** (not drag-and-drop) — Git Gateway needs a
   connected repo. See "Deployment" above, Option B.
2. In Netlify: **Site configuration → Identity → Enable Identity**.
3. Under Identity → **Registration**, set it to **Invite only** (so strangers
   can't self-register as admins).
4. Under Identity → **Services**, enable **Git Gateway**.
5. Still in Identity, click **Invite users** and send an invite to the studio
   owner's email. They'll get an email to set a password.
6. Visit `yoursite.com/admin/`, log in, and start editing.

**What's editable:** hero headline/subheadline, welcome text, about page copy,
mission/vision, "Meet Becky," business hours, phone numbers, WhatsApp link,
the full services list (add/remove/edit), pricing packages, FAQ entries,
testimonials, and gallery images/captions.

**What stays code-managed:** page layout, fonts, colors, and structural design
— that's normal for this kind of setup; the CMS controls content, not layout.

## AI Assistant ("Amara")

The chat bubble in the bottom-left is a real Claude-powered concierge, not a
canned chatbot — it answers from your actual services, pricing, and FAQ.

**One-time setup:**

1. Create an API key at [console.anthropic.com](https://console.anthropic.com).
2. In Netlify: **Site configuration → Environment variables → Add a variable**
   — name it `ANTHROPIC_API_KEY`, paste the key, save.
3. Redeploy the site (Netlify → Deploys → Trigger deploy) so the function
   picks up the new variable.

The API key lives only in Netlify's environment and inside the serverless
function (`netlify/functions/chat.js`) — it's never sent to the browser.

**Cost note:** each visitor message triggers one Claude API call, billed
through your Anthropic account per Anthropic's standard API pricing. There's
no per-message charge from Netlify itself, only normal function-invocation
limits on your Netlify plan.

**Keeping the assistant's knowledge current:** the function reads
`content/site.json`, `content/services.json`, `content/pricing.json`, and
`content/faq.json` directly — the same files the CMS edits. Anything staff
change in `/admin` (services, pricing, FAQ, hours, contact info) is
automatically reflected in Amara's answers on the next deploy. There's
nothing to keep in sync by hand.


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
