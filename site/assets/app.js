(() => {
  'use strict';
  const content = window.PORTFOLIO_CONTENT;
  if (!content || !content.en) {
    console.warn('Portfolio translations unavailable; using English HTML.');
    return;
  }
  const supported = ['en', 'kk', 'ru'];
  const key = 'muratkhan-portfolio-language';
  const buttons = document.querySelectorAll('[data-lang]');
  const apply = (requested) => {
    const language = supported.includes(requested) && content[requested] ? requested : 'en';
    const dictionary = content[language];
    document.querySelectorAll('[data-i18n]').forEach(element => {
      const value = dictionary[element.dataset.i18n];
      if (typeof value === 'string') element.textContent = value;
      else console.warn('Missing translation:', element.dataset.i18n);
    });
    document.querySelectorAll('[data-i18n-aria]').forEach(element => {
      const value = dictionary[element.dataset.i18nAria];
      if (typeof value === 'string') element.setAttribute('aria-label', value);
      else console.warn('Missing accessible label:', element.dataset.i18nAria);
    });
    document.documentElement.lang = language;
    if (typeof dictionary.title === 'string') document.title = dictionary.title;
    const description = document.querySelector('meta[name="description"]');
    if (description && typeof dictionary.description === 'string') description.content = dictionary.description;
    buttons.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.lang === language)));
    return language;
  };
  let saved = 'en';
  try { saved = localStorage.getItem(key) || 'en'; } catch (_) { /* Use English. */ }
  buttons.forEach(button => button.addEventListener('click', () => {
    const language = apply(button.dataset.lang);
    try { localStorage.setItem(key, language); } catch (_) { /* Session still works. */ }
  }));
  apply(saved);
  const selector = document.getElementById('language');
  if (selector) selector.hidden = false;
})();
