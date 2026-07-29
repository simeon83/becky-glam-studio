/* =====================================================================
   BECKY GLAM STUDIO — CMS content loader
   Fetches /content/*.json (edited via /admin, powered by Decap CMS +
   Netlify Identity + Git Gateway) and overlays it onto the page at
   runtime. The HTML shipped by build.py is a fast, SEO-friendly
   fallback; this script keeps the *live* site in sync with whatever
   the studio owner last saved in the admin panel — no rebuild needed,
   since Netlify auto-deploys on every CMS commit anyway.
   ===================================================================== */
(function () {
  "use strict";

  function fetchJSON(path) {
    return fetch(path, { cache: "no-store" })
      .then(function (res) { if (!res.ok) throw new Error("Failed to load " + path); return res.json(); })
      .catch(function (err) { console.warn(err); return null; });
  }

  function refreshAOS() {
    if (window.AOS && typeof window.AOS.refresh === "function") window.AOS.refresh();
  }

  document.addEventListener("DOMContentLoaded", function () {
    applySiteContent();

    if (document.getElementById("services-grid")) applyServices();
    if (document.getElementById("pricing-grid")) applyPricing();
    if (document.getElementById("faq-list")) applyFAQ();
    if (document.getElementById("testimonials-carousel")) applyTestimonials();
    if (document.getElementById("gallery-grid")) applyGallery();
  });

  /* ---------- Site-wide singleton fields ---------- */
  function applySiteContent() {
    fetchJSON("content/site.json").then(function (site) {
      if (!site) return;

      document.querySelectorAll("[data-cms]").forEach(function (el) {
        var key = el.getAttribute("data-cms");
        if (site[key] !== undefined) el.textContent = site[key];
      });

      document.querySelectorAll("[data-cms-block]").forEach(function (el) {
        var key = el.getAttribute("data-cms-block");
        if (site[key] !== undefined) {
          el.innerHTML = '<p class="text-ink-muted leading-relaxed">' + escapeHTML(site[key]) + "</p>";
        }
      });

      document.querySelectorAll("[data-cms-tel]").forEach(function (el) {
        var key = el.getAttribute("data-cms-tel");
        if (site[key] !== undefined) {
          el.setAttribute("href", "tel:+231" + site[key]);
          var span = el.querySelector("[data-cms]");
          if (span) span.textContent = site[key];
          else if (!el.querySelector("i")) el.textContent = site[key];
        }
      });

      document.querySelectorAll("[data-cms-whatsapp]").forEach(function (el) {
        var key = el.getAttribute("data-cms-whatsapp");
        if (site[key] !== undefined) el.setAttribute("href", site[key]);
      });

      document.querySelectorAll("[data-cms-target]").forEach(function (el) {
        var key = el.getAttribute("data-cms-target");
        if (site[key] !== undefined) {
          var num = parseFloat(site[key]);
          if (!isNaN(num)) el.setAttribute("data-target", Math.trunc(num));
        }
      });

      refreshAOS();
    });
  }

  function escapeHTML(str) {
    var div = document.createElement("div");
    div.textContent = str;
    return div.innerHTML;
  }

  /* ---------- Services ---------- */
  function applyServices() {
    fetchJSON("content/services.json").then(function (services) {
      if (!services || !services.length) return;
      var grid = document.getElementById("services-grid");
      grid.innerHTML = services.map(function (s, i) {
        var benefits = (s.benefits || [])
          .map(function (b) { return '<li class="flex items-center gap-2"><i class="fa-solid fa-check text-gold text-xs"></i>' + escapeHTML(b) + "</li>"; })
          .join("");
        return (
          '<div id="' + escapeHTML(s.id || "") + '" class="glass-card overflow-hidden scroll-mt-28" data-aos="fade-up" data-aos-delay="' + ((i % 3) * 100) + '">' +
            '<div class="h-52 overflow-hidden"><img src="assets/img/hero-banner.jpg" alt="' + escapeHTML(s.name) + ' at Becky Glam Studio" class="w-full h-full object-cover hover:scale-105 transition-transform duration-500"></div>' +
            '<div class="p-7">' +
              '<div class="w-12 h-12 rounded-xl bg-pink/10 flex items-center justify-center text-pink text-xl mb-4"><i class="fa-solid ' + escapeHTML(s.icon || "fa-star") + '"></i></div>' +
              '<h3 class="font-display text-xl text-white mb-2">' + escapeHTML(s.name) + "</h3>" +
              '<p class="text-sm text-ink-muted leading-relaxed mb-4">' + escapeHTML(s.desc) + "</p>" +
              '<ul class="text-xs text-ink-muted space-y-1.5 mb-5">' + benefits + "</ul>" +
              '<div class="flex items-center justify-between text-xs text-ink-muted mb-5 pt-4 border-t border-gold/10"><span><i class="fa-regular fa-clock mr-1 text-gold"></i>' + escapeHTML(s.duration) + '</span><span class="text-gold-soft font-semibold">' + escapeHTML(s.price) + "</span></div>" +
              '<a href="booking.html" class="btn-primary w-full justify-center text-sm !py-2.5">Book Now</a>' +
            "</div>" +
          "</div>"
        );
      }).join("");
      refreshAOS();
    });
  }

  /* ---------- Pricing ---------- */
  function applyPricing() {
    fetchJSON("content/pricing.json").then(function (tiers) {
      if (!tiers || !tiers.length) return;
      var grid = document.getElementById("pricing-grid");
      grid.innerHTML = tiers.map(function (t) {
        var features = (t.features || [])
          .map(function (f) { return '<li class="flex items-start gap-2"><i class="fa-solid fa-check text-gold mt-1 text-xs"></i><span>' + escapeHTML(f) + "</span></li>"; })
          .join("");
        var ring = t.featured
          ? "border-2 border-pink shadow-[0_0_60px_-15px_rgba(255,79,163,.5)] scale-[1.03]"
          : "border border-gold/20";
        var badge = t.featured
          ? '<span class="absolute -top-4 left-1/2 -translate-x-1/2 bg-gradient-to-r from-pink to-gold text-ink text-xs font-bold px-4 py-1 rounded-full">Most Popular</span>'
          : "";
        return (
          '<div class="relative glass-card ' + ring + '" data-aos="fade-up">' + badge +
            '<h3 class="font-display text-2xl text-white mb-1">' + escapeHTML(t.name) + "</h3>" +
            '<p class="text-sm text-ink-muted mb-6">' + escapeHTML(t.tagline) + "</p>" +
            '<p class="mb-6"><span class="font-display text-4xl grad-text">' + escapeHTML(t.price) + '</span> <span class="text-ink-muted text-sm">' + escapeHTML(t.unit) + "</span></p>" +
            '<ul class="text-sm text-ink-muted space-y-3 mb-8 flex-1">' + features + "</ul>" +
            '<a href="booking.html" class="btn-primary w-full justify-center">Book Now</a>' +
          "</div>"
        );
      }).join("");
      grid.className = grid.className; // no-op, keeps class list (grid layout) intact
      refreshAOS();
    });
  }

  /* ---------- FAQ ---------- */
  function applyFAQ() {
    fetchJSON("content/faq.json").then(function (faqs) {
      if (!faqs || !faqs.length) return;
      var list = document.getElementById("faq-list");
      list.innerHTML = faqs.map(function (f, i) {
        return (
          '<div class="accordion-item" data-aos="fade-up">' +
            '<button class="accordion-btn" aria-expanded="false" aria-controls="faq-panel-' + i + '">' +
              '<span class="font-display text-lg text-white pr-6">' + escapeHTML(f.question) + "</span>" +
              '<span class="accordion-icon text-xl"><i class="fa-solid fa-plus"></i></span>' +
            "</button>" +
            '<div id="faq-panel-' + i + '" class="accordion-panel"><p class="text-sm text-ink-muted leading-relaxed">' + escapeHTML(f.answer) + "</p></div>" +
          "</div>"
        );
      }).join("");
      if (window.BGS && window.BGS.initAccordion) window.BGS.initAccordion();
      refreshAOS();
    });
  }

  /* ---------- Testimonials ---------- */
  function applyTestimonials() {
    fetchJSON("content/testimonials.json").then(function (reviews) {
      if (!reviews || !reviews.length) return;

      var track = document.getElementById("testimonials-carousel");
      track.innerHTML = reviews.map(function (r) {
        return (
          '<div class="carousel-slide px-2"><div class="glass-card p-10 md:p-12 max-w-3xl mx-auto text-center">' +
            '<div class="text-gold text-lg mb-5">' + starIcons() + "</div>" +
            '<p class="font-script text-3xl text-pink mb-4">&ldquo;</p>' +
            '<p class="text-lg text-ink-muted leading-relaxed mb-8">' + escapeHTML(r.quote) + "</p>" +
            '<div class="w-14 h-14 mx-auto rounded-full bg-gradient-to-br from-pink to-gold flex items-center justify-center text-ink font-display text-xl mb-3">' + escapeHTML((r.name || "?")[0]) + "</div>" +
            '<p class="font-semibold text-white">' + escapeHTML(r.name) + "</p>" +
            '<p class="text-xs text-gold-soft uppercase tracking-widest mt-1">' + escapeHTML(r.service) + "</p>" +
          "</div></div>"
        );
      }).join("");

      var grid = document.getElementById("testimonials-grid");
      if (grid) {
        grid.innerHTML = reviews.map(function (r) {
          return (
            '<div class="glass-card p-7" data-aos="fade-up">' +
              '<div class="text-gold mb-3">' + starIcons() + "</div>" +
              '<p class="text-sm text-ink-muted leading-relaxed">&quot;' + escapeHTML(r.quote) + '&quot;</p>' +
              '<div class="mt-5 flex items-center gap-3">' +
                '<div class="w-10 h-10 rounded-full bg-gradient-to-br from-pink to-gold flex items-center justify-center text-ink font-display">' + escapeHTML((r.name || "?")[0]) + "</div>" +
                '<div><p class="text-sm font-semibold text-white">' + escapeHTML(r.name) + '</p><p class="text-xs text-gold-soft">' + escapeHTML(r.service) + "</p></div>" +
              "</div>" +
            "</div>"
          );
        }).join("");
      }

      var dotsWrap = document.getElementById("carousel-dots");
      if (dotsWrap) dotsWrap.innerHTML = "";
      if (window.BGS && window.BGS.initCarousel) window.BGS.initCarousel();
      refreshAOS();
    });
  }

  function starIcons() {
    return '<i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i>';
  }

  /* ---------- Gallery ---------- */
  function applyGallery() {
    fetchJSON("content/gallery.json").then(function (items) {
      if (!items || !items.length) return;
      var grid = document.getElementById("gallery-grid");
      grid.innerHTML = items.map(function (item) {
        var img = item.image && item.image.indexOf("/") !== -1
          ? item.image.replace(/^\//, "")
          : "assets/img/" + (item.image || "hero-banner.jpg");
        return (
          '<div class="masonry-item ' + escapeHTML(item.height || "h-72") + '" data-category="' + escapeHTML(item.category) + '">' +
            '<img src="' + escapeHTML(img) + '" alt="' + escapeHTML(item.alt) + ' — Becky Glam Studio" class="w-full h-full object-cover" loading="lazy">' +
            '<button class="masonry-overlay w-full text-left" data-lightbox-src="' + escapeHTML(img) + '" data-lightbox-alt="' + escapeHTML(item.alt) + '" aria-label="View larger image: ' + escapeHTML(item.alt) + '">' +
              '<span class="text-xs uppercase tracking-widest text-gold-soft">' + escapeHTML(item.category) + "</span>" +
              '<span class="block text-white text-sm font-medium mt-1">' + escapeHTML(item.alt) + "</span>" +
            "</button>" +
          "</div>"
        );
      }).join("");
      if (window.BGS && window.BGS.initGalleryFilter) window.BGS.initGalleryFilter();
      if (window.BGS && window.BGS.initLightbox) window.BGS.initLightbox();
      refreshAOS();
    });
  }
})();
