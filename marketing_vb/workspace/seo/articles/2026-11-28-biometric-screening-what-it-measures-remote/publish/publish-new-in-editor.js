// Run in the WordPress block editor of a NEW post (wp-admin/post-new.php), DevTools-style.
// Does NOT save. Uploads the new images (reuses a Media Library file only if its size matches the repo file,
// otherwise stops: a stale same-name upload broke the body-fat run on 2026-11-29),
// replaces the editor content with native blocks built from content.html, sets title, slug, author (ID 32) + featured image.
// Then a human/agent inserts the ACF «Intro» block first (resetBlocks removes it), fills Yoast and publishes.
// The theme has no separate description field: the subtitle under H1 is the Yoast meta description.
// window.BF_BASE must point at this article folder on raw.githubusercontent.com (pinned to a commit).
(async () => {
  const BASE = window.BF_BASE;
  if (!BASE) throw new Error('set window.BF_BASE first');
  const ed = wp.data.select('core/editor');
  const st = ed.getEditedPostAttribute('status');
  const curTitle = ed.getEditedPostAttribute('title') || '';
  const curBlocks = wp.data.select('core/block-editor').getBlocks().filter(b => !(b.name === 'core/paragraph' && !String(b.attributes.content || '').trim()));
  if (!['auto-draft', 'draft'].includes(st)) throw new Error('not a new draft: status ' + st);
  if (curTitle.trim() && curTitle !== (window.BF_TITLE || '')) throw new Error('post already has a title: ' + curTitle);
  if (curBlocks.length && !window.BF_FORCE) throw new Error('post already has content (' + curBlocks.length + ' blocks): open a fresh post-new.php');
  const get = async (p, as = 'text') => { const r = await fetch(BASE + p); if (!r.ok) throw new Error(p + ' ' + r.status); return as === 'json' ? r.json() : as === 'blob' ? r.blob() : r.text(); };
  const man = await get('publish/manifest.json', 'json');
  const AUTHOR_ID = 32;
  let au;
  try { au = await wp.apiFetch({ path: `/wp/v2/users/${AUTHOR_ID}?context=edit` }); } catch (e) { throw new Error('cannot read user ' + AUTHOR_ID + ': ' + (e.message || e.code)); }
  if (!/Asselya/i.test(au.name || '')) throw new Error('user ' + AUTHOR_ID + ' is ' + au.name + ', not Asselya Sekerova');
  const log = [], ids = {}, srcs = {};
  for (const im of man.images) {
    const stem = im.file.replace(/\.webp$/, '');
    const found = await wp.apiFetch({ path: `/wp/v2/media?search=${encodeURIComponent(im.title)}&per_page=50&context=edit` });
    let m = found.find(x => (x.source_url || '').split('/').pop().replace(/\.webp$/, '').replace(/-\d+$/, '') === stem);
    const blob = await get('images/' + im.file, 'blob');
    if (!m) {
      const fd = new FormData();
      fd.append('file', new File([blob], im.file, { type: 'image/webp' }));
      fd.append('alt_text', im.alt);
      fd.append('title', im.title);
      m = await wp.apiFetch({ path: '/wp/v2/media', method: 'POST', body: fd });
      log.push(`uploaded ${im.file} → id ${m.id}`);
    } else {
      const fs = m.media_details && m.media_details.filesize;
      if (fs && fs !== blob.size) throw new Error(`stale media ${im.file} id ${m.id}: ${fs} bytes in WP, ${blob.size} in repo`);
      log.push(`reused ${im.file} → id ${m.id}` + (fs ? ' (same size)' : ' (size unknown)'));
    }
    if (m.alt_text !== im.alt) await wp.apiFetch({ path: `/wp/v2/media/${m.id}`, method: 'POST', data: { alt_text: im.alt } });
    ids[im.file] = m.id; srcs[im.file] = m.source_url;
  }
  let html = await get('publish/content.html');
  html = html.replace(/\{\{SRC:([^}]+)\}\}/g, (_, f) => srcs[f]).replace(/\{\{ID:([^}]+)\}\}/g, (_, f) => ids[f]);
  const missing = html.match(/\{\{(SRC|ID):[^}]+\}\}/g);
  if (missing) throw new Error('unresolved placeholders: ' + missing.join(', '));
  let blocks = wp.blocks.rawHandler({ HTML: html });
  blocks = blocks.map(b => {
    const txt = (b.attributes && typeof b.attributes.content === 'string' ? b.attributes.content : String(b.attributes?.content ?? '')).replace(/<[^>]+>/g, '').trim();
    if (b.name === 'core/paragraph' && txt === 'Book a demo') {
      const url = (String(b.attributes.content).match(/href="([^"]+)"/) || [])[1];
      return wp.blocks.createBlock('core/buttons', {}, [wp.blocks.createBlock('core/button', { text: 'Book a demo', url })]);
    }
    return b;
  });
  const faq = await get('publish/faq-jsonld.html');
  blocks.push(wp.blocks.createBlock('core/html', { content: faq }));
  wp.data.dispatch('core/block-editor').resetBlocks(blocks);
  wp.data.dispatch('core/editor').editPost({ title: man.title, slug: man.slug, author: AUTHOR_ID, featured_media: ids[man.featured] });
  const names = {};
  blocks.forEach(b => { names[b.name] = (names[b.name] || 0) + 1; });
  const invalid = blocks.filter(b => b.isValid === false).map(b => b.name);
  const out = { post_id: ed.getCurrentPostId(), author: { id: ed.getEditedPostAttribute('author'), name: au.name }, log, featured: { file: man.featured, id: ids[man.featured] }, blocks: blocks.length, byType: names, invalid };
  console.log(JSON.stringify(out, null, 1));
  return out;
})();
