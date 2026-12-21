/* Shared JP/EN switch. Elements carry Japanese in the markup and English in data-en. */
{
  const KEY = 'sk-wf-lang';
  const apply = l => {
    const r = document.documentElement;
    if (r.dataset.lang === l) return;
    r.dataset.lang = l; r.lang = l;
    for (const e of document.querySelectorAll('[data-en]')) {
      if (e.dataset.ja === undefined) e.dataset.ja = e.innerHTML;
      e.innerHTML = l === 'en' ? e.dataset.en : e.dataset.ja;
    }
    for (const e of document.querySelectorAll('[data-en-aria]')) {
      if (e.dataset.jaAria === undefined) e.dataset.jaAria = e.getAttribute('aria-label') || '';
      e.setAttribute('aria-label', l === 'en' ? e.dataset.enAria : e.dataset.jaAria);
    }
    for (const b of document.querySelectorAll('.lang button')) b.setAttribute('aria-pressed', String(b.dataset.lang === l));
    document.dispatchEvent(new CustomEvent('langchange', {detail: l}));
  };
  const set = l => {
    apply(l);
    try { localStorage.setItem(KEY, l); } catch (e) {}
    for (const f of document.querySelectorAll('iframe')) { try { f.contentWindow.postMessage({skLang: l}, location.origin); } catch (e) {} }
  };
  window.skLang = () => document.documentElement.dataset.lang || 'ja';
  window.skT = (ja, en) => window.skLang() === 'en' ? en : ja;
  document.addEventListener('click', e => { const b = e.target.closest('.lang button'); if (b) set(b.dataset.lang); });
  window.addEventListener('message', e => { if (e.origin === location.origin && (e.data?.skLang === 'en' || e.data?.skLang === 'ja')) apply(e.data.skLang); });
  window.addEventListener('storage', e => { if (e.key === KEY && (e.newValue === 'en' || e.newValue === 'ja')) apply(e.newValue); });
  let l = 'ja';
  try { const s = localStorage.getItem(KEY); if (s === 'en') l = 'en'; } catch (e) {}
  document.documentElement.dataset.lang = 'ja';
  if (l === 'en') apply('en'); else for (const b of document.querySelectorAll('.lang button')) b.setAttribute('aria-pressed', String(b.dataset.lang === 'ja'));
}
