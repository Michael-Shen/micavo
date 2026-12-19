(() => {
  const root = document.documentElement;
  const button = document.querySelector('[data-lang-toggle]');
  // Pages without Japanese, such as the legal ones, show English instead.
  const hasJapanese = !!document.querySelector('[data-copy="ja"]');
  const order = hasJapanese ? ['zh', 'en', 'ja'] : ['zh', 'en'];
  const names = { zh: '中文', en: 'EN', ja: '日本語' };
  const tags = { zh: 'zh-Hant', en: 'en', ja: 'ja' };
  // Images marked data-zh-only exist in Chinese alone; data-zh names a Chinese-only swap.
  const images = [...document.querySelectorAll('img[src^="shots/"]:not([data-zh-only])')];
  images.forEach((img) => { img.dataset.shot = img.getAttribute('src').slice('shots/'.length); });
  const browser = navigator.language.slice(0, 2);
  let chosen = localStorage.getItem('pactivate-lang') || (browser in names ? browser : 'en');
  const apply = () => {
    const lang = order.includes(chosen) ? chosen : 'en';
    root.dataset.lang = lang;
    root.lang = tags[lang];
    images.forEach((img) => { img.src = lang === 'zh' ? `shots/${img.dataset.zh || img.dataset.shot}` : `shots/${lang}/${img.dataset.shot}`; });
    // The button names the language it switches to.
    if (button) button.textContent = names[order[(order.indexOf(lang) + 1) % order.length]];
  };
  apply();
  button?.addEventListener('click', () => {
    chosen = order[(order.indexOf(root.dataset.lang) + 1) % order.length];
    localStorage.setItem('pactivate-lang', chosen);
    apply();
  });
})();
