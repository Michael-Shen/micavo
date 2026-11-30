const carousel = document.querySelector('.photo-carousel');
const slides = carousel.querySelectorAll('[data-photo-slide]');
const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
let current = 0;

setInterval(() => {
  if (document.hidden || reducedMotion.matches || carousel.matches(':hover, :focus-within')) return;

  slides[current].hidden = true;
  current = (current + 1) % slides.length;
  slides[current].hidden = false;
}, 6500);
