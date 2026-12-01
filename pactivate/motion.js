// Scroll effects. Without this file, or with reduced motion, everything is
// simply visible.
(() => {
  const root = document.documentElement;
  const header = document.querySelector('.site-header');
  const onScroll = () => header.classList.toggle('is-stuck', scrollY > 8);
  addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // The pinned phone shows the screen of the step nearest the middle.
  const steps = [...document.querySelectorAll('.story-step')];
  const screens = [...document.querySelectorAll('.story-phone [data-screen]')];
  const show = (index) => {
    steps.forEach((step, i) => step.classList.toggle('is-active', i === index));
    screens.forEach((screen, i) => screen.classList.toggle('is-active', i === index));
  };

  if (!('IntersectionObserver' in window)) return;
  const middle = new IntersectionObserver((entries) => {
    for (const entry of entries) {
      if (entry.isIntersecting) show(Number(entry.target.dataset.step));
    }
  }, { rootMargin: '-45% 0px -45% 0px' });
  steps.forEach((step) => middle.observe(step));

  if (!matchMedia('(prefers-reduced-motion: no-preference)').matches) return;
  const targets = document.querySelectorAll(
    '#main > section > h2, #main > section > .eyebrow, #main > section > .lead, .audience-grid > article, .setup-grid > article, .course-preview, .shot-row > figure, .english-reading, .photo-story > *, .partner-top > *, .partner-examples > li, .promise li, .closing > *');
  const reveal = new IntersectionObserver((entries) => {
    let order = 0;
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      const el = entry.target;
      el.style.transitionDelay = `${order++ * 90}ms`;
      el.classList.add('is-shown');
      reveal.unobserve(el);
      // Hand the element back to its own hover effects.
      setTimeout(() => {
        el.classList.remove('reveal', 'is-shown');
        el.style.transitionDelay = '';
      }, 1200);
    }
  }, { threshold: 0.12 });
  root.classList.add('motion');
  targets.forEach((el) => {
    // Content already on screen stays as it is, so nothing flashes.
    if (el.getBoundingClientRect().top < innerHeight) return;
    el.classList.add('reveal');
    reveal.observe(el);
  });
})();
