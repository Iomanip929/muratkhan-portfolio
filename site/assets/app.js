(() => {
  'use strict';
  const content = window.PORTFOLIO_CONTENT;
  if (!content) return;
  const supported = ['en', 'kk', 'ru'];
  const key = 'muratkhan-portfolio-language';
  const buttons = document.querySelectorAll('[data-lang]');
  const apply = (requested) => {
    const language = supported.includes(requested) ? requested : 'en';
    const dictionary = content[language];
    document.querySelectorAll('[data-i18n]').forEach(element => {
      const value = dictionary[element.dataset.i18n];
      if (typeof value === 'string') element.textContent = value;
    });
    document.querySelectorAll('[data-i18n-aria]').forEach(element => {
      element.setAttribute('aria-label', dictionary[element.dataset.i18nAria]);
    });
    document.documentElement.lang = language;
    document.title = dictionary.title;
    document.querySelector('meta[name="description"]').content = dictionary.description;
    buttons.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.lang === language)));
    try { localStorage.setItem(key, language); } catch (_) { /* Session still works. */ }
  };
  let saved = 'en';
  try { saved = localStorage.getItem(key) || 'en'; } catch (_) { /* Use English. */ }
  buttons.forEach(button => button.addEventListener('click', () => apply(button.dataset.lang)));
  apply(saved);
  document.getElementById('language').hidden = false;
})();
