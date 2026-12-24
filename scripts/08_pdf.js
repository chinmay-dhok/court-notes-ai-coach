// Print a standalone Court Notes HTML to A4 PDF: every tab expanded, every frame shown full size with its
// caption (no dimmed thumbnails), court diagrams rendered in all four states, drills as tick boxes.
// usage: node 08_pdf.js IN.html OUT.pdf   (uses playwright if installed, else local Google Chrome via CDP)
const path = require('path');
const fs = require('fs');
const os = require('os');
const { spawn } = require('child_process');

const [inp, out] = process.argv.slice(2);
if (!inp || !out) {
  console.error('Usage: node 08_pdf.js IN.html OUT.pdf');
  process.exit(1);
}

const css = `
*{transition:none!important;animation:none!important}
.nav,.lb,.reset,.progress,.seg,.toggle,.thumbs,.cap,.warm,.rfilter,.theme-btn,.gif-pill,.fun-confetti{display:none!important}
.award-emo{filter:none!important}
.award-card,.award-card.warn-tint{background:var(--surface)!important}
tr[data-cat]{display:table-row!important}
body::before{display:none!important}
body{font-size:13px;line-height:1.5}
.wrap{max-width:none!important;padding-left:0!important;padding-right:0!important}
.panel[hidden]{display:block!important}section.panel{break-before:page;padding-block:0!important}section.panel:first-of-type{break-before:auto}
div.panel{break-before:auto!important}
section.panel::before{content:attr(data-label);display:block;font-family:"Barlow Condensed",sans-serif;font-weight:700;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:#5A6672;margin:0 0 8px}
.phead{grid-template-columns:1.25fr .75fr!important;gap:16px!important;margin-bottom:14px!important;break-inside:avoid}
.phead h2,.hero h1{font-size:34px!important}
.phead .lede{font-size:13.5px!important;margin-top:8px!important}
.eyebrow{font-size:12px}
.hero-fig{border-radius:10px}
.sub{font-size:21px;margin:18px 0 8px;break-after:avoid}
.sec-head{margin-bottom:12px}.sec-head h2{font-size:30px!important}.sec-head p{font-size:13px}
/* scoreboard: fit the page, never clip */
.wrapx{overflow:visible!important}
.board{box-shadow:inset 0 0 0 1px var(--line)!important;break-inside:auto}
.board table{font-size:11.5px;table-layout:fixed;width:100%;word-wrap:break-word;overflow-wrap:break-word}
.board th,.board td{padding:7px 6px;vertical-align:top}
.board th{font-size:10px;letter-spacing:.04em}
.board th:first-child,.board td:first-child{text-align:left}
.board td small{display:none}
.board td.n{font-size:18px}.board td.tot{font-size:22px}
.board .lv{font-size:9.5px;padding:3px 6px;white-space:normal}
.note{font-size:11.5px}
/* two-column blocks may break across pages; only small cards stay whole */
.two,.ant,.pairs,.tracker{break-inside:auto}
.vcard,.pcard,.pri,.drill,.rule,.cue,.cat,.sheet,.sfig,.ring,.sc-main,.sc-cats{break-inside:avoid}
.panelc{break-inside:auto}
.score{display:grid;grid-template-columns:.8fr 1.2fr;gap:12px}
.sc-main{padding:16px}.sc-level h3{font-size:26px}.dial{width:120px;height:120px}.dial svg{width:120px;height:120px}.dial .num b{font-size:44px}
.sc-cats{padding:14px;gap:9px}.cat .cl{font-size:13px}.cat .cv{font-size:24px}.cat .cr{font-size:11.5px}
.ladder div{font-size:10px;padding:6px 3px}
.verdict{gap:10px}.vcard{padding:14px}.vcard h3{font-size:19px}.vcard p{font-size:12.5px}
.strengths{gap:10px}.sfig figcaption{padding:10px 12px 12px}.sfig h4{font-size:17px}.sfig p{font-size:12px}
.plan{gap:10px}.pri{padding:16px 14px 14px;border-radius:14px}.pri .num{font-size:60px}.pri h3{font-size:21px}.pri p{font-size:12.5px}
/* issues: body text block + full frame grid, no viewer */
.issue{display:block!important;box-shadow:inset 0 0 0 1px var(--line)!important;border-radius:12px;margin-bottom:12px;break-inside:auto}
.issue .viewer{display:none!important}
.issue .body{padding:14px 16px 4px!important;gap:10px!important;break-inside:avoid}
.ihead h3{font-size:22px!important}.rank{font-size:40px!important;min-width:30px!important}
.issue .body p{font-size:13px!important}.cue span{font-size:12.5px}.drill .dd{font-size:12px}
.pgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;padding:0 16px 14px}
.pgrid figure{margin:0;break-inside:avoid}
.pgrid img{display:block;width:100%;aspect-ratio:900/683;object-fit:cover;border-radius:6px}
.pgrid figcaption{font-size:11px;line-height:1.3;margin-top:4px}
.pgrid figcaption b{font-family:"JetBrains Mono",monospace;font-size:10px;background:var(--shuttle);color:var(--shuttle-ink);padding:1px 4px;border-radius:3px;margin-right:4px}
.pgrid figcaption i{color:var(--muted);font-style:normal}
/* courts: four static states */
.courtprint{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;break-inside:avoid;margin-bottom:12px}
.courtprint .courtcard{position:static!important;padding:8px!important;border-radius:12px}
.courtprint h4{margin:0 0 4px;font-family:"Barlow Condensed",sans-serif;font-size:13px;text-transform:uppercase;letter-spacing:.04em;line-height:1.15}
.courtprint .courtnote{min-height:0!important;font-size:10.5px;padding:8px}
.courtprint .legend{display:none}
.pairs,.pair{display:block!important}
.courtcard{position:static!important}
.awards-grid{display:grid!important;grid-template-columns:repeat(5,minmax(0,1fr))!important;gap:8px!important;break-inside:avoid}
.gif-grid{display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:10px!important;break-inside:avoid}
.viz-grid{display:grid!important;grid-template-columns:1.35fr .65fr!important;gap:12px!important;break-inside:avoid}
.hot-pulse{transform-box:view-box!important}
.mini{gap:6px}
.ant{grid-template-columns:1fr!important}.ant table{font-size:12px}
.sheet figcaption{font-size:11.5px}
.srcs{font-size:12px}
footer{padding-block:18px 0}
/* the print page is ~900px wide, so re-assert the desktop grids that the phone media query collapses */
.hero-grid,.tracker{display:grid!important;grid-template-columns:1fr 1fr!important}
/* grid rows cannot split across pages, so two-up text blocks stack and flow */
.two{display:block!important}.two>*{margin-bottom:10px}.cant{break-inside:auto}
.phead{display:grid!important}
.verdict,.strengths,.plan{display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr))!important}
.score{grid-template-columns:.8fr 1.2fr!important}
.tactics{display:grid!important;grid-template-columns:1fr 1fr!important}
.mini{display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr))!important}
.pcard{break-inside:avoid}
`;

const preparePageScript = `
(async () => {
  document.querySelectorAll('.tabs a').forEach(a => {
    const s = document.getElementById(a.dataset.tab);
    if (s) {
      s.dataset.label = 'Section · ' + a.textContent;
      s.removeAttribute('hidden');
      s.style.display = 'block';
    }
  });
  for (const [pk, pl] of Object.entries(typeof PLAYERS !== 'undefined' ? PLAYERS : {})) {
    const host = document.getElementById('iss-' + pk);
    if (!host) continue;
    [...host.querySelectorAll('.issue')].forEach((el, i) => {
      const it = pl.issues[i];
      if (!it) return;
      const g = document.createElement('div');
      g.className = 'pgrid';
      g.innerHTML = it.f.map(f => '<figure><img src="' + IMGSRC(f.s) + '" alt=""><figcaption><b>' + f.t + '</b><i>' + f.ph + '</i><br>' + f.c + '</figcaption></figure>').join('');
      el.appendChild(g);
    });
  }
  document.querySelectorAll('.courtcard[data-court]').forEach(card => {
    if (!card._setState) return;
    const wrap = document.createElement('div');
    wrap.className = 'courtprint';
    const titles = {};
    card.querySelectorAll('[data-sc]').forEach(b => titles[b.dataset.sc] = b.textContent);
    for (const sc of ['smash', 'serve']) {
      for (const vw of ['now', 'tgt']) {
        card._setState(sc, vw);
        const c = card.cloneNode(true);
        c.removeAttribute('data-court');
        const h = document.createElement('h4');
        h.textContent = titles[sc] + ' · ' + (vw === 'now' ? 'Today' : 'Target');
        c.prepend(h);
        wrap.appendChild(c);
      }
    }
    card.replaceWith(wrap);
  });
  const emojiLink = document.createElement('link');
  emojiLink.rel = 'stylesheet';
  emojiLink.href = 'https://fonts.googleapis.com/css2?family=Noto+Color+Emoji&display=swap';
  document.head.appendChild(emojiLink);
  await new Promise(r => { emojiLink.onload = r; emojiLink.onerror = r; setTimeout(r, 2500); });
  const st = document.createElement('style');
  st.textContent = ${JSON.stringify(css)} + '\\n*{font-family:inherit,"Noto Color Emoji"!important}h1,h2,h3,h4,.award-title,.brand{font-family:"Barlow Condensed","Noto Color Emoji",sans-serif!important}body,p,td,th,li,span{font-family:"Public Sans","Noto Color Emoji",sans-serif!important}.ts,.stamp,.mono,.dose{font-family:"JetBrains Mono","Noto Color Emoji",monospace!important}';
  document.head.appendChild(st);
  for (const im of document.images) {
    if (!im.src.startsWith('data:image/webp') && !im.src.startsWith('data:image/gif')) continue;
    await im.decode().catch(() => {});
    const c = document.createElement('canvas');
    c.width = im.naturalWidth || 640;
    c.height = im.naturalHeight || 480;
    c.getContext('2d').drawImage(im, 0, 0);
    im.src = c.toDataURL('image/jpeg', 0.82);
    await im.decode().catch(() => {});
  }
  if (document.fonts && document.fonts.ready) await document.fonts.ready;
  await new Promise(r => setTimeout(r, 600));
  return document.querySelectorAll('section.panel').length;
})()
`;

async function renderWithPlaywright(playwright) {
  const b = await playwright.chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 900 }, colorScheme: 'light' });
  await p.emulateMedia({ media: 'print', colorScheme: 'light' });
  await p.goto('file://' + path.resolve(inp), { waitUntil: 'networkidle' }).catch(() => {});
  await p.evaluate(preparePageScript);
  await p.pdf({
    path: out,
    format: 'A4',
    printBackground: true,
    scale: 0.8,
    margin: { top: '10mm', bottom: '10mm', left: '9mm', right: '9mm' }
  });
  await b.close();
  console.log('wrote (playwright)', out);
}

async function renderWithChromeCDP() {
  const candidates = [
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/Applications/Chromium.app/Contents/MacOS/Chromium',
    'google-chrome',
    'chromium'
  ];
  const bin = candidates.find(c => c.startsWith('/') ? fs.existsSync(c) : false) || candidates[0];
  const userDataDir = fs.mkdtempSync(path.join(os.tmpdir(), 'court-notes-cdp-'));

  const proc = spawn(bin, [
    '--headless=new',
    '--disable-gpu',
    '--disable-dev-shm-usage',
    '--no-first-run',
    '--no-default-browser-check',
    '--remote-debugging-port=0',
    `--user-data-dir=${userDataDir}`,
    'about:blank'
  ], { stdio: ['ignore', 'ignore', 'pipe'] });

  const wsUrl = await new Promise((resolve, reject) => {
    let buf = '';
    const timer = setTimeout(() => reject(new Error('Timed out waiting for Chrome DevTools endpoint')), 15000);
    proc.stderr.on('data', chunk => {
      buf += chunk.toString();
      const m = buf.match(/DevTools listening on (ws:\/\/[^\s]+)/);
      if (m) {
        clearTimeout(timer);
        resolve(m[1]);
      }
    });
    proc.on('exit', code => {
      clearTimeout(timer);
      reject(new Error('Chrome exited early with code ' + code));
    });
  });

  const ws = new WebSocket(wsUrl);
  await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });

  let nextId = 1;
  const pending = new Map();
  const waitEvent = new Map();
  ws.onmessage = ev => {
    const msg = JSON.parse(ev.data.toString());
    if (msg.id && pending.has(msg.id)) {
      const { resolve, reject } = pending.get(msg.id);
      pending.delete(msg.id);
      if (msg.error) reject(new Error(msg.error.message));
      else resolve(msg.result);
    } else if (msg.method) {
      const key = `${msg.sessionId || ''}:${msg.method}`;
      if (waitEvent.has(key)) {
        const list = waitEvent.get(key);
        waitEvent.delete(key);
        list.forEach(fn => fn(msg.params));
      }
    }
  };
  const send = (method, params = {}, sessionId = undefined) => new Promise((resolve, reject) => {
    const id = nextId++;
    pending.set(id, { resolve, reject });
    const payload = { id, method, params };
    if (sessionId) payload.sessionId = sessionId;
    ws.send(JSON.stringify(payload));
  });
  const once = (sessionId, method, timeoutMs = 15000) => new Promise(resolve => {
    const key = `${sessionId}:${method}`;
    const timer = setTimeout(() => resolve(null), timeoutMs);
    const list = waitEvent.get(key) || [];
    list.push(p => { clearTimeout(timer); resolve(p); });
    waitEvent.set(key, list);
  });

  try {
    const { targetId } = await send('Target.createTarget', { url: 'about:blank' });
    const { sessionId } = await send('Target.attachToTarget', { targetId, flatten: true });
    await send('Page.enable', {}, sessionId);
    await send('Runtime.enable', {}, sessionId);
    await send('Emulation.setDeviceMetricsOverride', { width: 1280, height: 900, deviceScaleFactor: 2, mobile: false }, sessionId);
    await send('Emulation.setEmulatedMedia', {
      media: 'print',
      features: [{ name: 'prefers-color-scheme', value: 'light' }]
    }, sessionId);

    const loaded = once(sessionId, 'Page.loadEventFired', 20000);
    await send('Page.navigate', { url: 'file://' + path.resolve(inp) }, sessionId);
    await loaded;

    const evalRes = await send('Runtime.evaluate', {
      expression: preparePageScript,
      awaitPromise: true,
      returnByValue: true
    }, sessionId);

    const pdfRes = await send('Page.printToPDF', {
      printBackground: true,
      scale: 0.8,
      paperWidth: 8.2677,   // A4 210 mm
      paperHeight: 11.6929, // A4 297 mm
      marginTop: 0.3937,    // 10 mm
      marginBottom: 0.3937, // 10 mm
      marginLeft: 0.3543,   // 9 mm
      marginRight: 0.3543,  // 9 mm
      preferCSSPageSize: false
    }, sessionId);

    fs.writeFileSync(out, Buffer.from(pdfRes.data, 'base64'));
    console.log(`wrote (chrome-cdp, ${evalRes?.result?.value || '?'} sections)`, out);
  } finally {
    try { ws.close(); } catch (_) {}
    try { proc.kill('SIGKILL'); } catch (_) {}
    try { fs.rmSync(userDataDir, { recursive: true, force: true }); } catch (_) {}
  }
}

(async () => {
  let pw = null;
  try { pw = require('playwright'); } catch (_) {}
  if (pw) await renderWithPlaywright(pw);
  else await renderWithChromeCDP();
})().catch(err => {
  console.error(err);
  process.exit(1);
});
