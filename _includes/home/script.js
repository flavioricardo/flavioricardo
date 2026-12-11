(function () {
  'use strict';

  var root = document.documentElement;
  // Still hidden means GSAP made it in time; past the limit, animating what is
  // already on screen would make it blink.
  var introPending = root.classList.contains('anim');
  root.classList.remove('anim');

  var themeBtn = document.getElementById('theme-toggle');
  function paintTheme() {
    var dark = root.getAttribute('data-theme') === 'dark';
    themeBtn.textContent = dark ? 'LIGHT' : 'DARK';
    themeBtn.setAttribute('aria-label', themeBtn.getAttribute(dark ? 'data-light' : 'data-dark'));
    document.querySelector('meta[name="theme-color"]').setAttribute('content', dark ? '#16181a' : '#f5f6f4');
  }
  themeBtn.addEventListener('click', function () {
    var next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    root.setAttribute('data-theme', next);
    try { localStorage.setItem('theme', next); } catch (e) {}
    paintTheme();
  });
  paintTheme();

  // The blog writes the same key; / reads it to send Portuguese readers to /pt/.
  var langLink = document.getElementById('lang-toggle');
  ['click', 'auxclick'].forEach(function (type) {
    langLink.addEventListener(type, function () {
      try { localStorage.setItem('lang', langLink.hreflang === 'en' ? 'en' : 'pt'); } catch (e) {}
    });
  });

  /* ---------- motion (GSAP, progressive enhancement) ---------- */
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hasGsap = typeof window.gsap !== 'undefined' && typeof window.ScrollTrigger !== 'undefined';
  var hasDrawSvg = hasGsap && typeof window.DrawSVGPlugin !== 'undefined';
  if (hasGsap) gsap.registerPlugin(ScrollTrigger);
  if (hasDrawSvg) gsap.registerPlugin(DrawSVGPlugin);

  function animateHero() {
    if (!hasGsap || reduceMotion) return;
    gsap.timeline({ defaults: { ease: 'power2.out', duration: 0.5 } })
      .from('.eyebrow', { y: 14, autoAlpha: 0 })
      .from('.hero h1', { y: 16, autoAlpha: 0 }, '-=0.3')
      .from('.redline-dim .dline', { scaleX: 0, duration: 0.6, ease: 'power2.inOut' }, '-=0.15')
      .from('.redline-dim .dlabel', { autoAlpha: 0, duration: 0.35 }, '-=0.15')
      .from('.hero-sub', { y: 14, autoAlpha: 0 }, '-=0.2')
      .from('.hero-ctas', { y: 12, autoAlpha: 0 }, '-=0.25')
      .from('.availability', { y: 12, autoAlpha: 0 }, '-=0.3');
  }

  var FRAME_ATOMS = '.w-nav, .w-col, .w-item, .w-rec, .w-main .row, .w-week .day, ' +
    '.w-week .slot, .w-pdp .gallery, .w-pdp .buy > *, .w-hero-mini > *, .w-cta, ' +
    '.w-cards .c, .w-wrow, .w-msg, .w-input, .w-counter, .w-dots, .w-route, .w-stats';

  function animateFrames() {
    if (!hasGsap || reduceMotion) return;
    document.querySelectorAll('.project-frame, .pcard').forEach(function (frame) {
      var atoms = frame.querySelectorAll(FRAME_ATOMS);
      if (!atoms.length) return;
      if (!introPending && frame.getBoundingClientRect().top < window.innerHeight) return;
      var tl = gsap.timeline({
        scrollTrigger: { trigger: frame, start: 'top 85%', once: true }
      });
      tl.from(atoms, { autoAlpha: 0, y: 8, duration: 0.35, stagger: 0.05, ease: 'power1.out' });
      var fills = frame.querySelectorAll('.w-rec .score i');
      if (fills.length) {
        tl.from(fills, { scaleX: 0, transformOrigin: 'left center', duration: 0.5, ease: 'power2.out' }, '-=0.1');
      }
      var route = frame.querySelector('.w-route path');
      if (route && hasDrawSvg) {
        tl.from(route, { drawSVG: 0, duration: 1.1, ease: 'power1.inOut' }, '-=0.15');
      }
      var msgs = frame.querySelectorAll('.w-msg');
      if (msgs.length) {
        var streamingLines = msgs[msgs.length - 1].querySelectorAll('.w-line');
        if (streamingLines.length) {
          tl.from(streamingLines, { scaleX: 0, transformOrigin: 'left center', duration: 0.55, stagger: 0.4, ease: 'power1.inOut' }, '-=0.1');
        }
      }
      var callout = frame.querySelector('.callout');
      if (callout) {
        tl.from(callout, { autoAlpha: 0, scale: 0.7, duration: 0.35, ease: 'back.out(1.8)' }, '-=0.1');
      }
    });
    ScrollTrigger.refresh();
  }

  if (introPending) animateHero();
  animateFrames();
})();
