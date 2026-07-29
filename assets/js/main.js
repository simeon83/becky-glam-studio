/* =====================================================================
   BECKY GLAM STUDIO — Shared site behavior
   ===================================================================== */
(function () {
  "use strict";

  window.BGS = {
    initAccordion: initAccordion,
    initCarousel: initCarousel,
    initGalleryFilter: initGalleryFilter,
    initLightbox: initLightbox,
    initCounters: initCounters,
    initReveal: initReveal,
  };

  document.addEventListener("DOMContentLoaded", init);

  function init() {
    hideLoader();
    initNav();
    initMoreDropdown();
    initParticles();
    initReveal();
    initBackToTop();
    initAccordion();
    initCarousel();
    initGalleryFilter();
    initLightbox();
    initCounters();
    initForms();
    initCookieNotice();
    initYear();
    initActiveNavLink();
  }

  /* ---------- Loading screen ---------- */
  function hideLoader() {
    var loader = document.getElementById("loader");
    if (!loader) return;
    window.addEventListener("load", function () {
      setTimeout(function () { loader.classList.add("hide"); }, 350);
    });
    // Safety fallback in case load event is delayed
    setTimeout(function () { loader.classList.add("hide"); }, 2500);
  }

  /* ---------- Sticky nav + mobile menu ---------- */
  function initNav() {
    var nav = document.getElementById("site-nav");
    var toggle = document.getElementById("nav-toggle");
    var menu = document.getElementById("mobile-menu");

    if (nav) {
      window.addEventListener("scroll", function () {
        if (window.scrollY > 30) nav.classList.add("scrolled");
        else nav.classList.remove("scrolled");
      });
    }
    if (toggle && menu) {
      toggle.addEventListener("click", function () {
        var isOpen = menu.classList.toggle("flex");
        menu.classList.toggle("hidden");
        toggle.setAttribute("aria-expanded", isOpen ? "true" : "false");
      });
      menu.querySelectorAll("a").forEach(function (a) {
        a.addEventListener("click", function () {
          menu.classList.add("hidden");
          menu.classList.remove("flex");
          toggle.setAttribute("aria-expanded", "false");
        });
      });
    }
  }

  function initMoreDropdown() {
    var toggle = document.getElementById("more-toggle");
    var panel = document.getElementById("more-panel");
    if (!toggle || !panel) return;
    function close() {
      panel.classList.add("hidden");
      toggle.setAttribute("aria-expanded", "false");
    }
    function open() {
      panel.classList.remove("hidden");
      toggle.setAttribute("aria-expanded", "true");
    }
    toggle.addEventListener("click", function (e) {
      e.stopPropagation();
      if (panel.classList.contains("hidden")) open(); else close();
    });
    document.addEventListener("click", function (e) {
      if (!panel.contains(e.target) && e.target !== toggle) close();
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") close();
    });
  }

  function initActiveNavLink() {
    var path = window.location.pathname.split("/").pop() || "index.html";
    document.querySelectorAll(".nav-link").forEach(function (link) {
      var href = link.getAttribute("href");
      if (href === path || (path === "" && href === "index.html")) {
        link.classList.add("active");
      }
    });
  }

  /* ---------- Ambient hero particles ---------- */
  function initParticles() {
    var field = document.querySelector(".particle-field");
    if (!field) return;
    var count = window.innerWidth < 640 ? 10 : 22;
    for (var i = 0; i < count; i++) {
      var p = document.createElement("span");
      p.className = "particle";
      var size = Math.random() * 5 + 2;
      p.style.width = size + "px";
      p.style.height = size + "px";
      p.style.left = Math.random() * 100 + "%";
      p.style.bottom = "-" + Math.random() * 20 + "px";
      p.style.animationDuration = 10 + Math.random() * 14 + "s";
      p.style.animationDelay = Math.random() * 10 + "s";
      field.appendChild(p);
    }
  }

  /* ---------- Scroll reveal ---------- */
  function initReveal() {
    var els = document.querySelectorAll(".reveal, .stroke-underline");
    if (!("IntersectionObserver" in window) || !els.length) {
      els.forEach(function (el) { el.classList.add("in-view"); });
      return;
    }
    var io = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add("in-view");
            io.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.15 }
    );
    els.forEach(function (el) { io.observe(el); });
  }

  /* ---------- Back to top ---------- */
  function initBackToTop() {
    var btn = document.getElementById("back-to-top");
    if (!btn) return;
    window.addEventListener("scroll", function () {
      if (window.scrollY > 500) btn.classList.add("show");
      else btn.classList.remove("show");
    });
    btn.addEventListener("click", function () {
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
  }

  /* ---------- FAQ accordion ---------- */
  function initAccordion() {
    document.querySelectorAll(".accordion-btn").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var panel = document.getElementById(btn.getAttribute("aria-controls"));
        var isOpen = btn.getAttribute("aria-expanded") === "true";

        document.querySelectorAll(".accordion-btn").forEach(function (other) {
          if (other !== btn) {
            other.setAttribute("aria-expanded", "false");
            var op = document.getElementById(other.getAttribute("aria-controls"));
            if (op) { op.classList.remove("open"); op.style.maxHeight = null; }
          }
        });

        btn.setAttribute("aria-expanded", isOpen ? "false" : "true");
        if (panel) {
          if (isOpen) {
            panel.classList.remove("open");
            panel.style.maxHeight = null;
          } else {
            panel.classList.add("open");
            panel.style.maxHeight = panel.scrollHeight + 40 + "px";
          }
        }
      });
    });
  }

  /* ---------- Testimonial carousel ---------- */
  function initCarousel() {
    var track = document.querySelector(".carousel-track");
    if (!track) return;
    if (track._bgsTimer) { clearInterval(track._bgsTimer); track._bgsTimer = null; }
    var slides = track.querySelectorAll(".carousel-slide");
    var prev = document.getElementById("carousel-prev");
    var next = document.getElementById("carousel-next");
    var dotsWrap = document.getElementById("carousel-dots");
    var index = 0;

    if (dotsWrap) {
      dotsWrap.innerHTML = "";
      slides.forEach(function (_, i) {
        var dot = document.createElement("button");
        dot.className = "w-2.5 h-2.5 rounded-full bg-white/20 mx-1 transition-all";
        dot.setAttribute("aria-label", "Go to testimonial " + (i + 1));
        dot.addEventListener("click", function () { goTo(i); });
        dotsWrap.appendChild(dot);
      });
    }

    function render() {
      track.style.transform = "translateX(-" + index * 100 + "%)";
      if (dotsWrap) {
        dotsWrap.querySelectorAll("button").forEach(function (d, i) {
          d.style.background = i === index ? "linear-gradient(135deg,#FF4FA3,#D4AF37)" : "rgba(255,255,255,.2)";
          d.style.width = i === index ? "22px" : "10px";
          d.style.borderRadius = "999px";
        });
      }
    }
    function goTo(i) { index = (i + slides.length) % slides.length; render(); resetTimer(); }
    function resetTimer() {
      if (track._bgsTimer) clearInterval(track._bgsTimer);
      track._bgsTimer = setInterval(function () { goTo(index + 1); }, 6000);
    }

    // Clone nav buttons to strip any listeners from a previous init pass
    if (next) { var newNext = next.cloneNode(true); next.parentNode.replaceChild(newNext, next); newNext.addEventListener("click", function () { goTo(index + 1); }); }
    if (prev) { var newPrev = prev.cloneNode(true); prev.parentNode.replaceChild(newPrev, prev); newPrev.addEventListener("click", function () { goTo(index - 1); }); }
    render();
    resetTimer();
  }

  /* ---------- Gallery filter ---------- */
  function initGalleryFilter() {
    var buttons = document.querySelectorAll(".filter-btn");
    var items = document.querySelectorAll(".masonry-item");
    if (!buttons.length) return;
    buttons.forEach(function (btn) {
      btn.addEventListener("click", function () {
        buttons.forEach(function (b) { b.classList.remove("active"); });
        btn.classList.add("active");
        var cat = btn.getAttribute("data-filter");
        items.forEach(function (item) {
          var show = cat === "all" || item.getAttribute("data-category") === cat;
          item.style.display = show ? "" : "none";
        });
      });
    });
  }

  /* ---------- Lightbox ---------- */
  function initLightbox() {
    var lightbox = document.getElementById("lightbox");
    if (!lightbox) return;
    var img = lightbox.querySelector("img");
    var closeBtn = lightbox.querySelector(".lightbox-close");
    document.querySelectorAll("[data-lightbox-src]").forEach(function (trigger) {
      trigger.addEventListener("click", function () {
        img.src = trigger.getAttribute("data-lightbox-src");
        img.alt = trigger.getAttribute("data-lightbox-alt") || "";
        lightbox.classList.add("open");
        document.body.style.overflow = "hidden";
      });
    });
    function close() {
      lightbox.classList.remove("open");
      document.body.style.overflow = "";
    }
    if (closeBtn) closeBtn.addEventListener("click", close);
    lightbox.addEventListener("click", function (e) { if (e.target === lightbox) close(); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") close(); });
  }

  /* ---------- Animated counters ---------- */
  function initCounters() {
    var counters = document.querySelectorAll(".counter-num");
    if (!counters.length || !("IntersectionObserver" in window)) return;
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        animateCounter(entry.target);
        io.unobserve(entry.target);
      });
    }, { threshold: 0.5 });
    counters.forEach(function (c) { io.observe(c); });
  }
  function animateCounter(el) {
    var target = parseInt(el.getAttribute("data-target"), 10) || 0;
    var suffix = el.getAttribute("data-suffix") || "";
    var duration = 1600;
    var start = null;
    function step(ts) {
      if (!start) start = ts;
      var progress = Math.min((ts - start) / duration, 1);
      var eased = 1 - Math.pow(1 - progress, 3);
      el.textContent = Math.floor(eased * target) + suffix;
      if (progress < 1) requestAnimationFrame(step);
      else el.textContent = target + suffix;
    }
    requestAnimationFrame(step);
  }

  /* ---------- Forms (Booking + Contact + Newsletter) ---------- */
  function initForms() {
    document.querySelectorAll("form[data-confirm]").forEach(function (form) {
      form.addEventListener("submit", function (e) {
        // Netlify handles the real submission; we just show a confirmation state.
        var confirmId = form.getAttribute("data-confirm");
        var confirmEl = document.getElementById(confirmId);
        if (form.hasAttribute("data-demo-only")) {
          e.preventDefault();
          if (confirmEl) {
            form.classList.add("hidden");
            confirmEl.classList.remove("hidden");
            confirmEl.scrollIntoView({ behavior: "smooth", block: "center" });
          }
        }
      });
    });
  }

  /* ---------- Cookie notice ---------- */
  function initCookieNotice() {
    var notice = document.getElementById("cookie-notice");
    if (!notice) return;
    var accept = document.getElementById("cookie-accept");
    try {
      if (!getCookie("bgs_cookie_consent")) {
        setTimeout(function () { notice.classList.add("show"); }, 1200);
      }
    } catch (e) { setTimeout(function () { notice.classList.add("show"); }, 1200); }
    if (accept) {
      accept.addEventListener("click", function () {
        setCookie("bgs_cookie_consent", "accepted", 180);
        notice.classList.remove("show");
      });
    }
  }
  function setCookie(name, value, days) {
    var d = new Date();
    d.setTime(d.getTime() + days * 24 * 60 * 60 * 1000);
    document.cookie = name + "=" + value + ";expires=" + d.toUTCString() + ";path=/";
  }
  function getCookie(name) {
    var match = document.cookie.match(new RegExp("(^| )" + name + "=([^;]+)"));
    return match ? match[2] : null;
  }

  /* ---------- Footer year ---------- */
  function initYear() {
    document.querySelectorAll("[data-year]").forEach(function (el) {
      el.textContent = new Date().getFullYear();
    });
  }
})();
