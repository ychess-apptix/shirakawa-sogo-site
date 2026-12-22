/* 白川総合企画 corporate site: small progressive enhancements. Every page works without this file. */
(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];

  /* mobile menu */
  const mb = $('.menu-btn'), dr = $('#drawer');
  if (mb && dr) {
    mb.addEventListener('click', () => {
      const open = mb.getAttribute('aria-expanded') !== 'true';
      mb.setAttribute('aria-expanded', String(open)); dr.hidden = !open;
    });
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && !dr.hidden) { dr.hidden = true; mb.setAttribute('aria-expanded', 'false'); mb.focus(); } });
  }

  /* home: the five stages of a home's life (tabs; the contact card never changes) */
  const stops = $('#stops');
  if (stops) {
    const tabs = $$('[role=tab]', stops);
    const show = (i, focus) => {
      tabs.forEach((t, j) => {
        const on = i === j;
        t.setAttribute('aria-selected', String(on)); t.tabIndex = on ? 0 : -1;
        document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
      });
      if (focus) tabs[i].focus();
    };
    tabs.forEach((t, i) => t.addEventListener('click', () => show(i)));
    stops.addEventListener('keydown', e => {
      const i = tabs.indexOf(document.activeElement); if (i < 0) return;
      const n = tabs.length, k = e.key;
      const to = k === 'ArrowRight' || k === 'ArrowDown' ? (i + 1) % n : k === 'ArrowLeft' || k === 'ArrowUp' ? (i - 1 + n) % n : k === 'Home' ? 0 : k === 'End' ? n - 1 : -1;
      if (to < 0) return; e.preventDefault(); show(to, true);
    });
  }

  /* Q&A accordions */
  $$('.faq button[aria-controls]').forEach(b => b.addEventListener('click', () => {
    const open = b.getAttribute('aria-expanded') !== 'true';
    b.setAttribute('aria-expanded', String(open));
    document.getElementById(b.getAttribute('aria-controls')).hidden = !open;
  }));

  /* service pages: highlight the in-page nav item for the section in view */
  const ip = $$('.inpage a');
  if (ip.length && 'IntersectionObserver' in window) {
    const map = new Map(ip.map(a => [a.hash.slice(1), a]));
    const io = new IntersectionObserver(es => {
      for (const e of es) if (e.isIntersecting) { ip.forEach(a => a.classList.remove('on')); map.get(e.target.id)?.classList.add('on'); }
    }, {rootMargin: '-35% 0px -60% 0px'});
    map.forEach((_, id) => { const s = document.getElementById(id); if (s) io.observe(s); });
  }

  /* contact form: preset the enquiry type from ?type=, validate, send */
  const f = $('#contact-form');
  if (f) {
    const type = new URLSearchParams(location.search).get('type');
    if (type) { const r = f.querySelector(`input[name=type][value="${CSS.escape(type)}"]`); if (r) r.checked = true; }
    const msgs = {
      type: 'お問合せ種類を選んでください。',
      name: 'お名前を入力してください。',
      tel: '電話番号を入力してください。数字とハイフンで入力できます（例：03-1234-5678）。',
      email: 'メールアドレスを「name@example.jp」の形で入力してください。',
      body: 'お問合せ内容を入力してください。',
      agree: '個人情報の取り扱いに同意いただくと送信できます。'
    };
    const check = name => {
      const els = $$(`[name=${name}]`, f), el = els[0], err = document.getElementById('e-' + name);
      let ok = true;
      if (el.type === 'radio') ok = els.some(x => x.checked);
      else if (el.type === 'checkbox') ok = el.checked;
      else if (name === 'tel') ok = /^[0-9０-９+\-‐ー() ]{10,}$/.test(el.value.trim());
      else if (name === 'email') ok = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(el.value.trim());
      else ok = el.value.trim() !== '';
      els.forEach(x => x.setAttribute('aria-invalid', String(!ok)));
      if (err) err.textContent = ok ? '' : msgs[name];
      return ok;
    };
    const names = Object.keys(msgs);
    names.forEach(n => $$(`[name=${n}]`, f).forEach(x => x.addEventListener(x.type === 'radio' || x.type === 'checkbox' ? 'change' : 'blur', () => { if (x.hasAttribute('aria-invalid') || (x.value && x.type !== 'checkbox' && x.type !== 'radio')) check(n); })));
    const st = $('#form-status');
    f.addEventListener('submit', async e => {
      e.preventDefault();
      const bad = names.filter(n => !check(n));
      if (bad.length) {
        st.hidden = false; st.className = 'form-status bad';
        st.textContent = `入力内容を確認してください（${bad.length}件）。`;
        $(`[name=${bad[0]}]`, f).focus();
        return;
      }
      if ($('[name=website]', f).value) return; /* honeypot */
      const ep = f.dataset.endpoint;
      if (!ep) {
        st.hidden = false; st.className = 'form-status';
        st.innerHTML = '入力内容に問題はありません。<br>このフォームの送信先は公開前に設定します。それまでは、お電話でお問合せください。';
        st.focus();
        return;
      }
      const btn = $('button[type=submit]', f); btn.disabled = true;
      try {
        const r = await fetch(ep, {method: 'POST', body: new FormData(f), headers: {Accept: 'application/json'}});
        if (!r.ok) throw new Error(r.status);
        location.href = f.dataset.thanks;
      } catch (err) {
        st.hidden = false; st.className = 'form-status bad';
        st.textContent = '送信できませんでした。時間をおいてもう一度お試しいただくか、お電話でお問合せください。';
        btn.disabled = false;
      }
    });
  }
})();
