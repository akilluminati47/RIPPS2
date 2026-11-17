// capture_site_loop.mjs: a seamless loop of a site's own WebGL scene, for its Discord preview (the user, 11/17: "have it
// appear to respawn in the loop cleanly so you cannot tell its looping, but make the camera movements opposites and smooth
// easy to see the content of the render before the booms, and respawn timings line up with camera position by the reset
// time").
//
//   node capture_site_loop.mjs <bible|rippcsx2> <site dir> <out dir> [prerollLoops]
//
// The loop is two halves. In the first, kind A stands while the camera eases from yawA to yawB; it is blown up so that
// kind B respawns exactly as the camera arrives. In the second, the camera eases back over kind B, which is blown up so
// that kind A respawns as the camera is home: the last frame runs into the first as one more respawn. The page runs on a
// virtual clock (performance.now, requestAnimationFrame, Date.now) stepped 25 ms at a time, with Math.random seeded, and
// a few loops run before the one that is kept, so slow things (the floor's scorch) are the same at both ends. The site is
// served from <site dir> with its js/main.js patched in memory only (scene time exposed, BIBLE's backdrop held still).
// Each kept frame is the WebGL canvas read straight after it is drawn (no HTML over it), written as PNG with
// frames.json (the flashes, for loop_gif.py).
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';

const [, , kind, siteDir, outDir, prerollArg] = process.argv;
const SITES = {
  // half: seconds a half lasts; wreck: blow to respawn (the site's own); yaw/pitch: where the camera starts and turns to
  // margin: px kept free above and below (the camera sits back that much)
  rippcsx2: { api: '__rippcsx2', half: 7.6, wreck: 3.6, yawA: -0.95, yawB: -0.12, pitchA: 0.36, pitchB: 0.28, margin: 92 },
  // BIBLE's power on, with Power-on Wait 4000 ms: 0.72 s boot, then its splash up until the blow at 4.75 s
  bible: { api: '__bible', half: 6.0, wreck: 1.25, yawA: -0.5, yawB: 0.22, pitchA: 0.07, pitchB: 0.1, margin: 36, wait: '4000' },
};
const S = SITES[kind];
if (!S || !siteDir || !outDir) { console.error('usage: capture_site_loop.mjs <bible|rippcsx2> <site dir> <out dir> [prerollLoops]'); process.exit(2); }
const PREROLL = +(prerollArg || 4), STEP = 25, KEEP_EVERY = 2; // 40 steps a second, every second one kept: 20 fps
const W = 1280, H = 720;

function findPuppeteer() {
  if (process.env.PUPPETEER_CORE) return process.env.PUPPETEER_CORE;
  const base = path.join(process.env.LOCALAPPDATA || '', 'npm-cache', '_npx');
  for (const d of fs.existsSync(base) ? fs.readdirSync(base) : []) {
    const p = path.join(base, d, 'node_modules', 'puppeteer-core');
    if (fs.existsSync(path.join(p, 'package.json'))) return p;
  }
  throw new Error('puppeteer-core not found: set PUPPETEER_CORE');
}
const puppeteer = createRequire(import.meta.url)(findPuppeteer());
const CHROME = process.env.CHROME || 'C:/Program Files/Google/Chrome/Application/chrome.exe';

// the site, served as it is, but for main.js's few hooks
const PATCHES = {
  bible: [
    ['window.__bible = { st, blow,', 'window.__bible = { get sceneT() { return sceneT; }, set sceneT(v) { sceneT = v; }, st, blow,'],
    ['backdrop.pose(14 + sceneT * 0.5)', 'backdrop.pose(14 + (window.__poseT !== undefined ? window.__poseT : sceneT * 0.5))'],
  ],
  rippcsx2: [],
};
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.json': 'application/json',
  '.png': 'image/png', '.jpg': 'image/jpeg', '.gif': 'image/gif', '.svg': 'image/svg+xml', '.glb': 'model/gltf-binary', '.gltf': 'model/gltf+json',
  '.bin': 'application/octet-stream', '.woff2': 'font/woff2', '.ttf': 'font/ttf', '.wasm': 'application/wasm', '.ktx2': 'image/ktx2', '.hdr': 'application/octet-stream' };
const server = http.createServer((req, res) => {
  const u = decodeURIComponent(new URL(req.url, 'http://x').pathname);
  let f = path.join(siteDir, u.endsWith('/') ? u + 'index.html' : u);
  if (!f.startsWith(path.resolve(siteDir)) && !path.resolve(f).startsWith(path.resolve(siteDir))) { res.writeHead(403); return res.end(); }
  if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); return res.end(); }
  let body = fs.readFileSync(f);
  if (u.replace(/\\/g, '/').endsWith('/js/main.js')) {
    let s = body.toString('utf8');
    for (const [a, b] of PATCHES[kind]) {
      if (!s.includes(a)) throw new Error('main.js no longer has: ' + a);
      s = s.replace(a, b);
    }
    body = Buffer.from(s);
  }
  res.writeHead(200, { 'Content-Type': TYPES[path.extname(f).toLowerCase()] || 'application/octet-stream' });
  res.end(body);
});
await new Promise((r) => server.listen(0, '127.0.0.1', r));
const url = `http://127.0.0.1:${server.address().port}/`;

const browser = await puppeteer.launch({
  executablePath: CHROME, headless: 'new',
  args: ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist', '--enable-unsafe-swiftshader', '--autoplay-policy=no-user-gesture-required', `--window-size=${W},${H}`],
});
try {
  const page = await browser.newPage();
  await page.setViewport({ width: W, height: H, deviceScaleFactor: 1 });
  page.on('pageerror', (e) => console.error('page error:', e.message));
  await page.evaluateOnNewDocument(() => {
    let now = 0;
    const rafs = [];
    const base = Date.now();
    performance.now = () => now;
    Date.now = () => base + now;
    window.requestAnimationFrame = (cb) => { rafs.push(cb); return rafs.length; };
    window.cancelAnimationFrame = () => {};
    let s = 0x2f6b1d;
    Math.random = () => { s = (Math.imul(s, 1664525) + 1013904223) >>> 0; return s / 4294967296; };
    window.__vclock = {
      get now() { return now; },
      waiting: () => rafs.length,
      step(ms) { now += ms; const cbs = rafs.splice(0); for (const cb of cbs) cb(now); },
    };
  });
  await page.goto(url, { waitUntil: 'networkidle0', timeout: 120000 });
  // the page's frame loop waits on its models: step until its hook is there and the loop has asked for a frame
  for (let i = 0; i < 2400; i++) {
    const ok = await page.evaluate((api) => !!window[api] && window.__vclock.waiting() > 0, S.api);
    if (ok) break;
    await new Promise((r) => setTimeout(r, 50));
    if (i === 2399) throw new Error('the scene never started');
  }
  fs.mkdirSync(outDir, { recursive: true });
  const L = 2 * S.half, start = (await page.evaluate(() => window.__vclock.now)) + 2000; // loop 0 begins 2 s in
  const total = (PREROLL + 1) * L;
  const flashes = [], kept = [];
  let blows = 0, saved = 0;
  for (let t = start - 2000; t < start + total * 1000; t += STEP) {
    const rel = (t - start) / 1000, k = Math.floor(rel / L), tl = rel - k * L, h = tl >= S.half ? 1 : 0;
    const u = rel < 0 ? 0 : (tl - h * S.half) / S.half, e = 0.5 - 0.5 * Math.cos(Math.PI * u);
    const yaw = rel < 0 ? S.yawA : h === 0 ? S.yawA + (S.yawB - S.yawA) * e : S.yawB + (S.yawA - S.yawB) * e;
    const pitch = rel < 0 ? S.pitchA : h === 0 ? S.pitchA + (S.pitchB - S.pitchA) * e : S.pitchB + (S.pitchA - S.pitchB) * e;
    // a blow lands so the respawn falls on the half's end
    const blowAt = S.half - S.wreck;
    const blowNow = rel >= 0 && (Math.abs(tl - blowAt) < STEP / 2000 || Math.abs(tl - (S.half + blowAt)) < STEP / 2000);
    const keep = k === PREROLL && rel >= 0 && Math.round((t - start) / STEP) % KEEP_EVERY === 0;
    const r = await page.evaluate((api, kind, yaw, pitch, blowNow, n, sinceSpawn, keep, margin, wait) => {
      const A = window[api], v = A.view;
      v.top = margin; v.bot = margin; // room above and below, as the site leaves for its bars: the model sits back, centred
      if (kind === 'rippcsx2') {
        v.yaw = v.ty = yaw; v.pitch = v.tp = pitch; v.swayT = 0; v.lastDrag = -1e9; v.dragging = false;
      } else {
        const sway = Math.sin(A.sceneT * 0.27) * 0.035; // the page adds its sway: taken off again
        v.yaw = v.ty = yaw - sway; v.pitch = v.tp = pitch; v.letGo = -1e9; v.dragging = false;
        window.__poseT = 22;
        if (wait && A.st.wait !== wait) A.st.wait = wait; // the loop is rebuilt from it at every respawn
        if (sinceSpawn >= 0) A.loopT = Math.min(Math.max(0, sinceSpawn - 0.025), A.loop.total - 0.05);
      }
      let respawned = false;
      if (blowNow) {
        if (kind === 'rippcsx2') A.blow();
        else A.blow(null, { next: A.tv.kind === 'crt' ? 'lcd' : 'crt' });
      }
      const before = kind === 'rippcsx2' ? A.state.mode : A.tv.alive;
      window.__vclock.step(25);
      const after = kind === 'rippcsx2' ? A.state.mode : A.tv.alive;
      respawned = kind === 'rippcsx2' ? before === 'blown' && after === 'whole' : !before && after;
      let png = null;
      if (keep) {
        const c = [...document.querySelectorAll('canvas')].sort((a, b) => b.width * b.height - a.width * a.height)[0];
        png = c.toDataURL('image/png');
      }
      return { png, respawned };
    }, S.api, kind, yaw, pitch, blowNow, blows, rel >= 0 ? tl - h * S.half : -1, keep, S.margin, S.wait || null);
    if (blowNow) { blows++; if (k === PREROLL) flashes.push({ at: tl, strength: 1 }); }
    if (r.respawned && k === PREROLL) flashes.push({ at: tl, strength: 1 });
    if (r.respawned && rel >= 0) {
      const off = Math.abs(tl - S.half) < 0.03 || tl < 0.03 || tl > L - 0.03;
      if (!off) console.error(`respawn at ${tl.toFixed(3)} s of the loop, not on a half's end`);
    }
    if (r.png) {
      const name = `${String(saved).padStart(4, '0')}.png`;
      fs.writeFileSync(path.join(outDir, name), Buffer.from(r.png.split(',')[1], 'base64'));
      kept.push(tl);
      saved++;
    }
    if (Math.round((t - start) / STEP) % 400 === 0) console.log(`t ${rel.toFixed(1)} s, loop ${k}, kept ${saved}`);
  }
  fs.writeFileSync(path.join(outDir, 'frames.json'), JSON.stringify({ kind, fps: 1000 / (STEP * KEEP_EVERY), loop: L, half: S.half, frames: kept, flashes }, null, 1));
  console.log(`${kind}: ${saved} frames, ${L.toFixed(2)} s loop, flashes at ${flashes.map((f) => f.at.toFixed(2)).join(', ')}`);
} finally {
  await browser.close();
  server.close();
}
