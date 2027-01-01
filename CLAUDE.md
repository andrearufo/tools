# tools

Static collection of small web tools, one new tool every day at 23:00 (scheduled task on Andrea's Mac).
Live site: https://andrearufo.github.io/tools/ · repo: `andrearufo/tools`, branch `main`, GitHub Pages from the root.

## Layout

- `index.html` — the index. Reads `tools.json`, groups tools by category, search + category filter, preview cards.
- `tools.json` — the registry. One entry per tool: `slug`, `title`, `description` (one sentence, ≤ 140 chars),
  `category`, `tags`, `added` (YYYY-MM-DD). Categories, in display order:
  Text, Developer, Images & Media, Documents, Calculators, Health, Time & Dates, Converters, Security & Privacy, Design, Everyday.
  A new category is allowed only if none fits; add it to `ORDER` in `index.html` too.
- `<slug>/index.html` — one tool, one self-contained page. `<slug>/preview.png` — its card image.
- `assets/style.css` — the shared style. `assets/site.js` — injects the "← All tools" header and the imprint
  (gerenza) footer and the Cloudflare Web Analytics beacon on every page, and handles `<button data-copy="#id">` copy buttons.
- `_template/index.html` — start every tool from this. (Folders starting with `_` are not published.)
- `IDEAS.md` — the backlog.
- `scripts/new.py <slug> "<Title>" "<Category>" "<description>" tag,tag` — new page from the template + `tools.json` entry.
- `scripts/serve.py` — local server on http://127.0.0.1:8765/.
- `scripts/preview.sh <slug>` — makes the preview screenshot.
- `scripts/check.py` — checks registry and pages against these rules. Must print `OK` before every commit.

## Rules for every tool

- English, plain and short. Useful to anyone, not only developers.
- One file: `<slug>/index.html`, slug in kebab-case. Link `../assets/style.css`, `../assets/site.js` (defer),
  `../assets/favicon.svg`. Never write your own header or footer: the imprint must come from `site.js`.
- Look homogeneous and minimal: reuse the classes in `style.css` (`lead`, `grid`, `row`, `card`, `panel`, `stat`,
  `dropzone`, `btn`, `secondary`, `small`, `muted`, `good`, `bad`, `scroll`, `table.num`…) and its CSS variables. Tool-specific CSS stays
  short and inline. No new colours, fonts, shadows or icon sets. Must work in light and dark mode and at 375px width.
- Structure: `h1` title, `p.lead`, the tool, then `h2` "How it works" with formulas, limits, sources.
- Plain JavaScript, no build step, no frameworks. **No network requests at all**: no CDNs, web fonts, APIs or
  analytics in the tools (the only exception is the Cloudflare Web Analytics beacon, already injected by `site.js`
  on every page: never add it again). The tool must work offline once loaded. If a library is truly unavoidable, vendor it in
  `assets/vendor/` with its license file, and only under a permissive license (MIT, BSD, Apache, ISC, CC0).
  Tools that need live data (exchange rates, weather…) are out of scope.
- Files and text stay in the browser. `localStorage` is fine for the user's own data and preferences, always inside
  `try` (it throws when the browser blocks storage); no cookies.
- File tools: put `data-drop` on the `.dropzone` and listen for the input's `change`; `site.js` does drag and drop.
- Accessible: every input has a `<label>`, everything works with the keyboard, results update live (`aria-live`
  where useful), sensible defaults so the tool shows something useful on first load when possible.
- Legal and safe, always: nothing for piracy, DRM or paywall circumvention, downloading from platforms against
  their terms, scraping, spam, phishing or impersonation, fake documents/receipts/reviews, gambling, malware or
  attacks. No third-party trademarks or copyrighted content (word lists, fonts, images) unless permissively
  licensed. Health and finance tools are informational: say so in "How it works" and cite the formula used.

## Daily routine (what the 23:00 task does)

1. `cd /Users/andrearufo/Sites/tools && git pull --rebase`.
2. Read `tools.json` and `IDEAS.md`. Choose today's tool: an unticked idea from a category different from the last
   two tools added, favouring broad usefulness. A quick web search for what people need is allowed when the backlog
   runs thin; add good finds to `IDEAS.md`. Never duplicate an existing tool.
3. Run `scripts/new.py` (see Layout), then build the tool in `<slug>/index.html` following the rules above. Quality
   over size: one tool that works well, handles edge cases (empty input, huge input, invalid values) and explains itself.
4. Test it for real: run `scripts/serve.py` in the background (stop it after), open
   `http://127.0.0.1:8765/<slug>/` in the built-in browser if available, use the tool, check the console for errors
   and try a narrow (375px) viewport. Without a browser, at least run headless Chrome on the page and check the
   logic in Node. Fix everything before going on. Also open `http://127.0.0.1:8765/` and check the new card.
   (Console CORS errors from `cloudflareinsights.com` are expected on localhost.)
5. `scripts/preview.sh <slug>` and look at the PNG: it must show the tool, not an error.
6. Tick the idea in `IDEAS.md` with `→ \`slug\``, then run `scripts/check.py`.
7. Commit only this tool's files plus `tools.json` / `IDEAS.md` (and shared assets if you truly had to improve
   them, without breaking other tools): message `Add <Title>`, then `git push`.
8. Check the deploy: wait ~1–2 minutes, then `gh api repos/andrearufo/tools/pages/builds/latest --jq .status`
   should be `built`, and `curl -sI https://andrearufo.github.io/tools/<slug>/` should answer 200.
9. If something cannot be fixed, do not push a broken tool: leave the work uncommitted and explain why in the
   final message.
