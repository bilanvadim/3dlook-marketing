Зробимо на 3dlook.ai (WordPress, Gutenberg, я залогінений у wp-admin) ТЗ «каннібалізація з п. 1.6» від 03.12.2026: правки у 7 постах, 301 зі статті machines на comparison і переведення machines у чернетку. Усі тексти правок уже зашиті в скрипт нижче, сам нічого не формулюй і не дописуй.

Пости: 41829 3d-body-scanning · 43908 mobile-body-scanning-insurance-underwriting · 43663 wellness-rewards-verification-… · 43950 body-scanning-technology-comparison · 38746 on-demand-clothing-manufacturing · 38076 body-scanning-technology-for-apparel · 45001 top-7-remote-body-composition-tools-glp-1-clinics · 41875 body-scanner-machines-vs-mobile-3d-body-scan (стане Draft).

ЗАБОРОНЕНО:
- змінювати slug/URL, автора, дату публікації, категорії, featured image, Intro та інші блоки, яких немає в скрипті;
- видаляти будь-які пости (41875 тільки в Draft) і будь-які правила Redirection, крім випадку з кроку 6;
- чіпати головну, virtual-body-measurements і title/H1 статті 38076;
- зберігати пост з редактора, поки скрипт не відпрацював: відкритий до скрипта редактор при Update затре правки. Відкривай редактор посту тільки ПІСЛЯ кроку 2 і тільки свіжим (перезавантаж сторінку);
- ставити або оновлювати плагіни, натискати «Update WordPress / plugins».
Якщо щось іде не так, як описано (помилка, інший текст, плашка «X is currently editing», WordPress просить підтвердження, якого тут немає) — зупинись і напиши мені, нічого не виправляй навмання.

КРОК 0. Відкрий https://3dlook.ai/wp-admin/edit.php і переконайся, що ти в адмінці. Переглянь у списку всі 8 постів (пошук за назвою): якщо біля будь-якого є значок замка / «currently editing» — стоп, напиши мені, хто редагує.

КРОК 1. Перевірка без збереження. На будь-якій сторінці wp-admin виконай JavaScript нижче рівно як є (останній рядок `})(false);` — це режим перевірки). Скопіюй мені повний текст, який він поверне.
- Якщо відповідь починається зі «STOP» — далі не йди, надішли мені відповідь.
- Якщо всі рядки «OK» або «already done» — переходь до кроку 2.
- Якщо рядок «3.2 apparel: другий Further reading» = «MANUAL…» — це не блокер: переходь до кроку 2, а Further reading зробиш руками в кроці 4.

```js
// 3dlook.ai — п. 1.6 каннібалізація (ТЗ 03.12.2026). APPLY=false: лише перевірка, нічого не зберігає.
(async (APPLY) => {
  const SITE = 'https://3dlook.ai';
  const U = {
    s3d: SITE + '/content-hub/3d-body-scanning/',
    vbm: SITE + '/content-hub/virtual-body-measurements/',
    cmp: SITE + '/content-hub/body-scanning-technology-comparison/',
    app: SITE + '/content-hub/body-scanning-technology-for-apparel/',
    mach: SITE + '/content-hub/body-scanner-machines-vs-mobile-3d-body-scan/',
  };
  const esc = s => s.replace(/[.*+?^${}()|[\]\\\/]/g, '\\$&');
  const A = url => `<a\\b[^>]*href="${esc(url).replace(/\\\/$/, '')}\\/?"[^>]*>`;
  const R = (s, f = 'g') => new RegExp(s, f);
  const NEW_P = 'Booth scanners also break the remote care model. Patients in weight-management or bariatric programs, and members with limited mobility, would have to travel to the device for every check-in, so repeat measurements get skipped. Some people also prefer not to be measured in person, especially early in a weight-loss program. A scan at home on their own phone lowers that barrier.';
  const CMP_ID = 43950;
  const EDITS = [
    // Задача 1 — 3d-body-scanning (41829)
    { post: 41829, id: '1.1 H1 (title)', title: ['3D Body Scanning: Advanced Measurement Technology for Comprehensive Health Insights', 'What Is 3D Body Scanning and How Does It Work?'] },
    { post: 41829, id: '1.1 перший H2', re: R('(<h2\\b[^>]*>\\s*(?:<strong>)?)3D Body Scanning((?:</strong>)?\\s*</h2>)'), rep: (m, a, b) => a + '3D Body Scanning: A Definition' + b, done: R('3D Body Scanning: A Definition') },
    { post: 41829, id: '1.2 посилання на vbm', re: R('(<p\\b[^>]*>(?:<[^>]+>)*3D body scanning technology captures, processes, and reproduces the human body[\\s\\S]*?)(\\s*</p>)'), rep: (m, a, b) => a + ' In apparel, the same kind of capture is used for sizing and custom fit: see <a href="' + U.vbm + '">3D body measurements for clothing</a>.' + b, done: R('>3D body measurements for clothing</a>') },
    // 1.3 вхідні анкори
    { post: 43908, id: '1.3 insurance', re: R(A(U.s3d) + 'Mobile 3D body scanning</a>( provides a practical support for addressing this evidence gap\\.[\\s\\S]*?underwriter review workflows\\.)(?=\\s*</p>)'), rep: (m, a) => 'Mobile 3D body scanning' + a + ' For the basics, see <a href="' + U.s3d + '">how 3D body scanning works</a>.', done: R('For the basics, see <a [^>]*>how 3D body scanning works</a>') },
    { post: 43663, id: '1.3 wellness rewards', re: R(A(U.s3d) + 'AI-driven 3D body scanning</a>( can help verify eligibility and progress in a wellness rewards program\\.)'), rep: (m, a) => 'AI-driven 3D body scanning' + a + ' See <a href="' + U.s3d + '">how 3D body scanning works</a>.', done: R('See <a [^>]*>how 3D body scanning works</a>') },
    // Задача 3 — comparison (43950)
    { post: 43950, id: '3.1 H1 (title)', title: ['2-Photo vs Video vs Hardware Body Scanning', 'Body Scanning Technology Compared: 2-Photo vs Video vs Hardware'] },
    { post: 43950, id: '3.1 перша фраза (Intro)', re: R('Not every body measurement workflow needs a scanner booth\\.'), rep: () => 'Body scanning technology turns a physical body into digital body measurements, a 3D model, or both. Not every body measurement workflow needs a scanner booth.', done: R('or both\\. Not every body measurement workflow') },
    { post: 38746, id: '3.2 on-demand: посилання → comparison', re: R('(<a\\b[^>]*href=")' + esc(U.app).replace(/\\\/$/, '') + '\\/?("[^>]*>body scanning technology</a> to address this situation)'), rep: (m, a, b) => a + U.cmp + b, done: R(esc(U.cmp) + '"[^>]*>body scanning technology</a> to address this situation') },
    { post: 38746, id: '3.2 on-demand: анкор Mobile Tailor', re: R('(Leveraging precise 3D body models through ' + A(U.app) + ')body scanning technology(</a>)'), rep: (m, a, b) => a + '3D body scanning for apparel' + b, done: R('>3D body scanning for apparel</a>') },
    { post: 38076, id: '3.2 apparel: другий Further reading', further: true },
    // Задача 2 — перенос у comparison + посилання на machines
    { post: 43950, id: '2.1 новий абзац (remote care)', re: R('(Hardware is rarely viable outside of in-clinic settings\\.</p>)(\\s*<!-- /wp:paragraph -->)?'), rep: (m, a, b) => b ? a + b + '\n\n<!-- wp:paragraph -->\n<p>' + NEW_P + '</p>\n<!-- /wp:paragraph -->' : a + '\n\n<p>' + NEW_P + '</p>', done: R('Booth scanners also break the remote care model') },
    { post: 43950, id: '2.1 prosthetic / sports', re: R('research labs, anthropometric studies, high-end bespoke ateliers'), rep: () => 'research labs, anthropometric studies, prosthetic design, elite sports testing, high-end bespoke ateliers', done: R('prosthetic design, elite sports testing') },
    { post: 43950, id: '2.2 прибрати рядок «Body Scanner Machines… >>>»', re: R('(?:<!-- wp:paragraph -->\\s*)?<p\\b[^>]*>\\s*' + A(U.mach) + 'Body Scanner Machines vs Mobile 3D Body Scan[^<]*</a>\\s*</p>(?:\\s*<!-- /wp:paragraph -->)?\\s*'), rep: () => '', doneIfAbsent: R(esc(U.mach).replace(/\\\/$/, '')) },
    { post: 45001, id: '2.2 top-7 → comparison', re: R(A(U.mach) + 'body scanner machines vs mobile 3D body scan</a>'), rep: () => '<a href="' + U.cmp + '">how body scanning technologies compare</a>', done: R('>how body scanning technologies compare</a>') },
  ];

  let nonce = (typeof wpApiSettings !== 'undefined' && wpApiSettings.nonce) || null;
  if (!nonce) nonce = (await (await fetch('/wp-admin/admin-ajax.php?action=rest-nonce', { credentials: 'same-origin' })).text()).trim();
  if (!/^[a-f0-9]{10}$/.test(nonce)) return 'STOP: немає REST nonce, ти не залогінений у wp-admin';
  const api = async (path, opts = {}) => {
    const r = await fetch('/wp-json/wp/v2/' + path, { credentials: 'same-origin', ...opts, headers: { 'X-WP-Nonce': nonce, 'Content-Type': 'application/json', ...(opts.headers || {}) } });
    const j = await r.json().catch(() => null);
    if (!r.ok) throw new Error(path + ' → HTTP ' + r.status + ' ' + JSON.stringify(j).slice(0, 200));
    return j;
  };

  // Текст у блоках ACF (Intro тощо) зберігається як JSON усередині коментаря блоку: шукаємо і правимо його розкодованим.
  const ACF = /<!-- wp:(acf\/[a-z0-9-]+) (\{[\s\S]*?\}) (\/)?-->/g;
  const wpJson = o => JSON.stringify(o).replace(/--/g, '\\u002d\\u002d').replace(/</g, '\\u003c').replace(/>/g, '\\u003e').replace(/&/g, '\\u0026').replace(/\\"/g, '\\u0022');
  const walk = (o, f) => { for (const k of Object.keys(o)) { if (typeof o[k] === 'string') o[k] = f(o[k]); else if (o[k] && typeof o[k] === 'object') walk(o[k], f); } };
  const cnt = (t, re) => (t.match(re) || []).length;
  // кількість збігів: у звичайному HTML (поза блоками ACF) + у розкодованих полях блоків ACF
  const countAll = (c, re) => {
    let n = cnt(c.replace(ACF, ''), re);
    for (const m of c.matchAll(ACF)) { try { const a = JSON.parse(m[2]); walk(a, v => { n += cnt(v, re); return v; }); } catch (x) { n += 1000; } }
    return n;
  };
  const replaceAll = (c, re, rep) => {
    const parts = c.split(ACF); // [text, name, json, slash, text, ...]
    let out = '';
    for (let i = 0; i < parts.length; i += 4) {
      out += parts[i].replace(re, rep);
      if (i + 1 < parts.length) {
        const a = JSON.parse(parts[i + 2]);
        let changed = false;
        walk(a, v => { const w = v.replace(re, rep); if (w !== v) changed = true; return w; });
        out += '<!-- wp:' + parts[i + 1] + ' ' + (changed ? wpJson(a) : parts[i + 2]) + ' ' + (parts[i + 3] || '') + '-->';
      }
    }
    return out;
  };

  const ids = [...new Set(EDITS.map(e => e.post))];
  const posts = {};
  for (const id of ids) {
    const p = await api(`posts/${id}?context=edit&_fields=id,slug,status,title,content,modified`);
    posts[id] = { slug: p.slug, status: p.status, modified: p.modified, title: p.title.raw, content: p.content.raw, title0: p.title.raw, content0: p.content.raw };
  }
  const vbmId = (await api('posts?slug=virtual-body-measurements&_fields=id'))[0]?.id;

  const report = [];
  let errors = 0;
  for (const e of EDITS) {
    const p = posts[e.post];
    let st;
    if (p.status !== 'publish') { st = 'ERROR: пост не опублікований (' + p.status + ')'; }
    else if (e.title) {
      if (p.title === e.title[1]) st = 'already done';
      else if (p.title === e.title[0]) { p.title = e.title[1]; st = 'OK'; }
      else st = 'ERROR: title зараз «' + p.title + '»';
    } else if (e.further) {
      const blocks = p.content.match(/<!-- wp:acf\/further-reading\b[\s\S]*?\/-->/g) || [];
      const hasCmp = b => b.includes(String(CMP_ID)) || b.includes('body-scanning-technology-comparison');
      if (blocks.some(hasCmp)) st = 'already done';
      else {
        const src = blocks.filter(b => b.includes('virtual-body-measurements') || (vbmId && R('[":\\[]' + vbmId + '[",\\]}]').test(b)));
        if (src.length !== 1) st = 'MANUAL: знайдено ' + blocks.length + ' блоків Further reading, з vbm — ' + src.length;
        else {
          let c = src[0];
          if (vbmId) c = c.replace(R('([":\\[])' + vbmId + '([",\\]}])'), (m, a, b) => a + CMP_ID + b);
          c = c.split('virtual-body-measurements').join('body-scanning-technology-comparison')
               .replace(/"id":"block_[a-z0-9]+"/, '"id":"block_' + Math.random().toString(36).slice(2, 15) + '"');
          if (/Virtual Body Measurements|virtual-body-measurements/.test(c) || (vbmId && R('[":\\[]' + vbmId + '[",\\]}]').test(c))) st = 'MANUAL: у блоці лишились дані vbm';
          else { p.content = p.content.replace(src[0], src[0] + '\n\n' + c); st = 'OK (блок: ' + src[0].slice(0, 160) + ')'; }
        }
      }
    } else {
      const n = countAll(p.content, e.re);
      if ((e.done && countAll(p.content, e.done) > 0) || (e.doneIfAbsent && countAll(p.content, e.doneIfAbsent) === 0)) st = 'already done';
      else if (n === 1) {
        const before = p.content;
        p.content = replaceAll(p.content, e.re, e.rep);
        const ok = p.content !== before && (e.done ? countAll(p.content, e.done) === 1 : countAll(p.content, e.doneIfAbsent) === 0);
        st = ok ? 'OK' : 'ERROR: після заміни результат не той';
      }
      else st = 'ERROR: збігів ' + n + ' (потрібен рівно 1)';
    }
    if (st.startsWith('ERROR')) errors++;
    report.push(`${e.post} ${p.slug} | ${e.id} | ${st}`);
  }

  if (errors) return 'STOP: ' + errors + ' помилок, НІЧОГО НЕ ЗБЕРЕЖЕНО\n' + report.join('\n');
  if (!APPLY) return 'DRY RUN, нічого не збережено. Помилок 0.\n' + report.join('\n');

  const saved = [];
  for (const id of ids) {
    const p = posts[id];
    const body = {};
    if (p.title !== p.title0) body.title = p.title;
    if (p.content !== p.content0) body.content = p.content;
    if (!Object.keys(body).length) { saved.push(id + ': без змін'); continue; }
    const now = await api(`posts/${id}?context=edit&_fields=modified`);
    if (now.modified !== p.modified) { saved.push(id + ': STOP, пост змінили після читання — не зберігав'); continue; }
    const r = await api(`posts/${id}`, { method: 'POST', body: JSON.stringify(body) });
    saved.push(id + ': збережено, modified ' + r.modified);
  }
  return 'APPLY\n' + report.join('\n') + '\n---\n' + saved.join('\n');
})(false);
```

КРОК 2. Той самий скрипт, але останній рядок заміни на `})(true);` і виконай ще раз. Скопіюй мені повну відповідь. Очікую: ті самі рядки OK, а під «---» для кожного посту «збережено» або «без змін». Якщо є «STOP, пост змінили після читання» — напиши мені, нічого не повторюй.

КРОК 3. Yoast у пості 41829. Відкрий свіжо https://3dlook.ai/wp-admin/post.php?post=41829&action=edit. Перевір, що заголовок посту вже «What Is 3D Body Scanning and How Does It Work?» (це зробив скрипт). У Yoast SEO (панель під редактором або іконка Yoast у правій панелі):
- SEO title: повністю заміни вміст поля на `What Is 3D Body Scanning? How It Works for Health and Fitness` (без змінних на кшталт %%sitename%%);
- Meta description: повністю заміни на `What 3D body scanning is, how two smartphone photos become body data, and how fitness and health programs use it to track progress over time.`;
- вкладка Social (і Facebook, і X): якщо в полях Social title / Social description щось написано — очисти їх. Зображення не чіпай.
Натисни Update. Більше нічого в пості не змінюй.

КРОК 4 (тільки якщо в кроці 1 було «MANUAL» для Further reading). Відкрий свіжо пост 38076 (https://3dlook.ai/wp-admin/post.php?post=38076&action=edit). Внизу статті, у розділі Final Thoughts, є блок Further reading з «Virtual Body Measurements: Unlocking the Power of Mobile Body Scanning Technology». Виділи цей блок → три крапки в панелі блоку → Duplicate. У копії (вона стане одразу під оригіналом) вибери пост «Body Scanning Technology Compared: 2-Photo vs Video vs Hardware» (ID 43950). Оригінал лишається як був. Update.

КРОК 5. 301. Tools → Redirection. Спершу в пошуку правил введи `body-scanner-machines` — якщо правило вже є, нічого не додавай і напиши мені, що там стоїть. Якщо немає — Add new:
- Source URL: `/content-hub/body-scanner-machines-vs-mobile-3d-body-scan/`
- у налаштуваннях Source (шестерня біля поля): Ignore case — так, Ignore trailing slash — так, Query parameters — Ignore all parameters;
- Target URL: `/content-hub/body-scanning-technology-comparison/`
- Group: Redirections (форма за замовчуванням підставляє «Modified Posts» — зміни);
- HTTP code: 301 Moved Permanently.
Збережи. Запиши мені ID нового правила.

КРОК 6. Пост 41875 → Draft. Posts → All Posts → знайди «Body Scanner Machines vs Mobile 3D Body Scan» (ID 41875) → Quick Edit → Status: Draft → Update. Не видаляй. Потім знову Tools → Redirection, пошук `body-scanner-machines`: має бути тільки твоє правило з кроку 5. Якщо Redirection сам додав ще одне правило з цим Source (наприклад, на `?p=41875`) — видали тільки його і напиши мені про це.

КРОК 7. Верхня панель → WP Rocket → Clear and preload cache. Зачекай ~1 хвилину.

КРОК 8. Перевірка з боку відвідувача. На будь-якій сторінці 3dlook.ai виконай JavaScript нижче і скопіюй мені відповідь. Очікую всі рядки «OK». Якщо є FAIL — нічого не виправляй, просто надішли.

```js
// Перевірка з боку відвідувача (без cookies), після WP Rocket → Clear and preload.
(async () => {
  const S = 'https://3dlook.ai/content-hub/';
  const get = async u => { const r = await fetch(u + (u.includes('?') ? '&' : '?') + 'nc=' + Date.now(), { credentials: 'omit', cache: 'no-store' }); return { r, t: (await r.text()).replace(/ data-wpel-link="internal"/g, '').replace(/&#8217;/g, '’').replace(/&amp;/g, '&') }; };
  const C = [
    ['3d-body-scanning/', [
      ['title', /<title>What Is 3D Body Scanning\? How It Works for Health and Fitness<\/title>/],
      ['meta', /<meta name="description" content="What 3D body scanning is, how two smartphone photos become body data, and how fitness and health programs use it to track progress over time\.?"/],
      ['og:description = нова meta', /<meta property="og:description" content="What 3D body scanning is/],
      ['H1', /<h1[^>]*>\s*What Is 3D Body Scanning and How Does It Work\?\s*<\/h1>/],
      ['H2', /3D Body Scanning: A Definition<\/strong><\/h2>/],
      ['посилання на vbm', /href="https:\/\/3dlook\.ai\/content-hub\/virtual-body-measurements\/"[^>]*>3D body measurements for clothing<\/a>/]]],
    ['mobile-body-scanning-insurance-underwriting/', [['how … works', />how 3D body scanning works<\/a>/], ['старий анкор прибрано', /^(?![\s\S]*>Mobile 3D body scanning<\/a>)/]]],
    ['wellness-rewards-verification-employers-insurers-using-ai-3d-body-scanning/', [['how … works', />how 3D body scanning works<\/a>/], ['старий анкор прибрано', /^(?![\s\S]*>AI-driven 3D body scanning<\/a>)/]]],
    ['body-scanning-technology-comparison/', [
      ['H1', /<h1[^>]*>\s*Body Scanning Technology Compared: 2-Photo vs Video vs Hardware\s*<\/h1>/],
      ['визначення в Intro', /or both\. Not every body measurement workflow/],
      ['абзац remote care', /Booth scanners also break the remote care model/],
      ['prosthetic / sports', /prosthetic design, elite sports testing/],
      ['немає посилань на machines', /^(?![\s\S]*body-scanner-machines-vs-mobile)/]]],
    ['on-demand-clothing-manufacturing/', [['посилання → comparison', /body-scanning-technology-comparison\/"[^>]*>body scanning technology<\/a> to address this situation/], ['анкор for apparel', />3D body scanning for apparel<\/a>/]]],
    ['body-scanning-technology-for-apparel/', [['Further reading → comparison', /class="further" href="https:\/\/3dlook\.ai\/content-hub\/body-scanning-technology-comparison\/"/], ['Further reading → vbm лишився', /class="further" href="https:\/\/3dlook\.ai\/content-hub\/virtual-body-measurements\/"/]]],
    ['top-7-remote-body-composition-tools-glp-1-clinics/', [['посилання → comparison', /body-scanning-technology-comparison\/"[^>]*>how body scanning technologies compare<\/a>/]]],
  ];
  const out = [];
  for (const [slug, checks] of C) {
    const { r, t } = await get(S + slug);
    for (const [name, re] of checks) out.push(`${re.test(t) ? 'OK  ' : 'FAIL'} | ${slug} | ${name}${r.status !== 200 ? ' (HTTP ' + r.status + ')' : ''}`);
  }
  for (const v of ['body-scanner-machines-vs-mobile-3d-body-scan/', 'body-scanner-machines-vs-mobile-3d-body-scan', 'Body-Scanner-Machines-vs-Mobile-3D-Body-Scan/', 'body-scanner-machines-vs-mobile-3d-body-scan/?utm_source=x']) {
    const r = await fetch(S + v, { credentials: 'omit', cache: 'no-store' });
    out.push(`${r.redirected && r.url.startsWith(S + 'body-scanning-technology-comparison/') && r.status === 200 ? 'OK  ' : 'FAIL'} | 301 ${v} → ${r.url} (${r.status})`);
  }
  return out.join('\n');
})();
```

ЗВІТ мені: відповіді кроків 1, 2 і 8 повністю; що зробив у кроках 3–7 (ID правила Redirection, чи був MANUAL у кроці 4, чи прибирав автоправило в кроці 6); будь-що, що виглядало не так, як тут описано.
