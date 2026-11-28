// node shot.mjs <url> <out.png>
import { chromium } from '/home/vadim_prod/.npm/_npx/9833c18b2d85bc59/node_modules/playwright/index.mjs';
const [, , url, out] = process.argv;
const u = new URL(url), W = +u.searchParams.get('w') || 1600, H = +u.searchParams.get('h') || 1000;
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--font-render-hinting=none'] });
const p = await b.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
p.on('pageerror', e => console.log('pageerror:', e.message));
p.on('console', m => { if (m.type() === 'error') console.log('console:', m.text()); });
await p.goto(url);
await p.waitForFunction(() => window.ready === true, null, { timeout: 120000 });
await p.waitForTimeout(300);
await (await p.$('#stage')).screenshot({ path: out });
await b.close(); console.log('ok', out);
