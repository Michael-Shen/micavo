(() => {
  const root = document.documentElement;
  const button = document.querySelector('[data-lang-toggle]');
  const stored = localStorage.getItem('pactivate-lang');
  const initial = stored || (navigator.language.startsWith('zh') ? 'zh' : 'en');
  const apply = (lang) => {
    root.dataset.lang = lang;
    root.lang = lang === 'zh' ? 'zh-Hant' : 'en';
    if (button) button.textContent = lang === 'zh' ? 'EN' : '中文';
    localStorage.setItem('pactivate-lang', lang);
  };
  apply(initial);
  button?.addEventListener('click', () => apply(root.dataset.lang === 'zh' ? 'en' : 'zh'));
})();
