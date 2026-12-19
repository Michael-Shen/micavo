// Category filter for the article list. Without it, all articles show.
(() => {
  const bar = document.querySelector('.filters');
  const cards = [...document.querySelectorAll('.post-card')];
  if (!bar) return;
  bar.hidden = false;
  bar.addEventListener('click', (event) => {
    const chosen = event.target.closest('button[data-filter]');
    if (!chosen) return;
    for (const button of bar.children) button.setAttribute('aria-pressed', String(button === chosen));
    for (const card of cards) card.hidden = !!chosen.dataset.filter && card.dataset.category !== chosen.dataset.filter;
  });
})();
