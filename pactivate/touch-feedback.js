(() => {
  const selector = '.phone-wrap .phone, .setup-grid > article, .step-grid > article, .course-preview, .english-grid > article, .english-reading';
  const motion = matchMedia('(prefers-reduced-motion: no-preference)');
  const animations = new WeakMap();
  let press;

  function clearPress() {
    press?.card.classList.remove('touch-pressed');
    press = undefined;
  }

  document.addEventListener('pointerdown', (event) => {
    if (event.pointerType !== 'touch' || !event.isPrimary || !motion.matches) return;
    const card = event.target.closest(selector);
    if (!card || event.target.closest('a, button, input, summary')) return;

    clearPress();
    animations.get(card)?.cancel();
    press = { card, id: event.pointerId, x: event.clientX, y: event.clientY };
    card.classList.add('touch-pressed');
  }, { passive: true });

  document.addEventListener('pointermove', (event) => {
    if (press?.id === event.pointerId && Math.hypot(event.clientX - press.x, event.clientY - press.y) > 10) {
      clearPress();
    }
  }, { passive: true });

  document.addEventListener('pointercancel', (event) => {
    if (press?.id === event.pointerId) clearPress();
  });

  document.addEventListener('pointerup', (event) => {
    if (press?.id !== event.pointerId) return;
    const { card } = press;
    clearPress();
    if (!motion.matches) return;

    const blue = getComputedStyle(card).getPropertyValue('--green').trim();
    const restingShadow = getComputedStyle(card).boxShadow;
    const bounce = card.animate([
      { scale: '.975', translate: '0 1px', boxShadow: restingShadow },
      { scale: '1.018', translate: '0 -5px', boxShadow: `8px 10px 0 ${blue}`, offset: .38 },
      { scale: '1', translate: '0 0', boxShadow: restingShadow },
    ], { duration: 340, easing: 'ease-out' });
    animations.set(card, bounce);
  });
})();
