// tools — shared header, imprint and copy buttons. Every page loads it with `defer`.
(() => {
  const root = new URL('..', document.currentScript.src).href;
  const year = new Date().getFullYear();

  if (!document.body.hasAttribute('data-home')) {
    document.body.insertAdjacentHTML('afterbegin',
      `<header class="site-header"><a href="${root}">← All tools</a></header>`);
  }

  document.body.insertAdjacentHTML('beforeend', `<footer class="imprint"><div>
  <p><strong>Imprint</strong></p>
  <p><a href="${root}">tools</a> is a project by Andrea Rufo · <a href="https://www.rufo.dev">rufo.dev</a> · © 2026${year > 2026 ? '–' + year : ''}.
  Source code on <a href="https://github.com/andrearufo/tools">GitHub</a>, released under the MIT License.</p>
  <p>Privacy: every tool runs entirely in your browser. Your files and inputs never leave your device:
  no uploads, no cookies, no analytics, no third-party requests. Hosted on GitHub Pages
  (see the <a href="https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement">GitHub privacy statement</a>).</p>
  <p>Tools are provided “as is”, without warranty of any kind: double-check results that matter.
  This website is not a news publication and is not an editorial product under Italian Law no. 62 of 7 March 2001.</p>
</div></footer>`);

  // <button data-copy="#id">Copy</button> copies the target's value (inputs) or text (anything else).
  document.addEventListener('click', async e => {
    const btn = e.target.closest('[data-copy]');
    if (!btn) return;
    const el = document.querySelector(btn.dataset.copy);
    await navigator.clipboard.writeText(el.value ?? el.textContent);
    btn.dataset.label ??= btn.textContent;
    btn.textContent = 'Copied';
    setTimeout(() => (btn.textContent = btn.dataset.label), 1200);
  });
})();
