// tools — shared header, imprint, file drop, copy buttons and visit statistics. Every page loads it with `defer`.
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
  no uploads, no cookies. Visits are counted with Cloudflare Web Analytics, which receives technical data such as
  the page address, referrer, browser and load times, never what you type or open
  (see the <a href="https://www.cloudflare.com/privacypolicy/">Cloudflare privacy policy</a>). Hosted on GitHub Pages
  (see the <a href="https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement">GitHub privacy statement</a>).</p>
  <p>Tools are provided “as is”, without warranty of any kind: double-check results that matter.
  This website is not a news publication and is not an editorial product under Italian Law no. 62 of 7 March 2001.</p>
</div></footer>`);

  // Cloudflare Web Analytics
  const beacon = document.createElement('script');
  beacon.type = 'module';
  beacon.src = 'https://static.cloudflareinsights.com/beacon.min.js';
  beacon.dataset.cfBeacon = '{"token": "0d8db885f1b7441880f584e816b827fc"}';
  document.body.append(beacon);

  // <label class="dropzone" data-drop> with a file input inside: files dropped anywhere on the page go to
  // that input and fire its `change` event, so a tool only has to handle `change`.
  const zone = document.querySelector('.dropzone[data-drop]');
  if (zone) {
    const input = zone.querySelector('input[type=file]');
    addEventListener('dragover', e => { e.preventDefault(); zone.classList.add('over'); });
    addEventListener('dragleave', e => { if (!e.relatedTarget) zone.classList.remove('over'); });
    addEventListener('drop', e => {
      e.preventDefault();
      zone.classList.remove('over');
      let files = e.dataTransfer.files;
      if (!files.length) return;
      if (!input.multiple) {
        const one = new DataTransfer();
        one.items.add(files[0]);
        files = one.files;
      }
      input.files = files;
      input.dispatchEvent(new Event('change', { bubbles: true }));
    });
  }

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
