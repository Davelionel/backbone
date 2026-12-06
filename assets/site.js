// BACKBONE 0 · site interactions
{
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ---------- onboarding intro (once per visit) ---------- */
const intro = document.getElementById('intro');
if (intro) {
  let seen = false;
  try { seen = sessionStorage.getItem('bb-intro') === '1'; sessionStorage.setItem('bb-intro', '1'); } catch (e) {}
  if (seen && intro.dataset.always === undefined) intro.remove();
  else {
    const boot = intro.querySelector('.boot');
    const lines = ['> init area_0 ...', '> link up  eth0 · 10 Gb/s', '> route  0.0.0.0/0 via backbone', '> status  OK'];
    let i = 0;
    const t = setInterval(() => { if (i < lines.length) boot.textContent += lines[i++] + '\n'; else clearInterval(t); }, 230);
    const close = () => { intro.classList.add('out'); setTimeout(() => intro.remove(), 900); };
    intro.addEventListener('click', close);
    setTimeout(close, reduce ? 300 : 3000);
  }
}

/* ---------- living network background ---------- */
const cv = document.getElementById('net');
if (cv) {
  const g = cv.getContext('2d');
  let W, H, nodes = [], links = [], packets = [], mx = .5, my = .5;
  const DPR = Math.min(devicePixelRatio || 1, 2);
  function build() {
    W = cv.width = innerWidth * DPR; H = cv.height = innerHeight * DPR;
    const n = Math.round(Math.min(70, innerWidth * innerHeight / 22000));
    nodes = Array.from({ length: n }, () => ({ x: Math.random() * W, y: Math.random() * H, vx: (Math.random() - .5) * .15 * DPR, vy: (Math.random() - .5) * .15 * DPR, r: (Math.random() * 1.6 + .8) * DPR }));
    packets = [];
  }
  build(); addEventListener('resize', build);
  let sparks = [];
  addEventListener('pointermove', e => { mx = e.clientX / innerWidth; my = e.clientY / innerHeight;
    for (let k = 0; k < (e.pointerType === 'mouse' ? 1 : 3); k++) sparks.push({ x: e.clientX * DPR, y: e.clientY * DPR, vx: (Math.random() - .5) * 2.4 * DPR, vy: (Math.random() - .5) * 2.4 * DPR, l: 1 });
    if (sparks.length > 160) sparks.splice(0, sparks.length - 160); }, { passive: true });
  addEventListener('touchmove', e => { const t = e.touches[0]; for (let k = 0; k < 3; k++) sparks.push({ x: t.clientX * DPR, y: t.clientY * DPR, vx: (Math.random() - .5) * 2.4 * DPR, vy: (Math.random() - .5) * 2.4 * DPR, l: 1 }); }, { passive: true });
  const MAX = 170;
  function frame() {
    g.clearRect(0, 0, W, H);
    const ox = (mx - .5) * 30 * DPR, oy = (my - .5) * 30 * DPR;
    links = [];
    for (const p of nodes) { p.x += p.vx; p.y += p.vy; if (p.x < 0 || p.x > W) p.vx *= -1; if (p.y < 0 || p.y > H) p.vy *= -1; }
    for (let i = 0; i < nodes.length; i++) for (let j = i + 1; j < nodes.length; j++) {
      const a = nodes[i], b = nodes[j], d = Math.hypot(a.x - b.x, a.y - b.y);
      if (d < MAX * DPR) {
        links.push([a, b]);
        g.strokeStyle = `rgba(62,224,255,${(1 - d / (MAX * DPR)) * .22})`; g.lineWidth = DPR * .8;
        g.beginPath(); g.moveTo(a.x + ox, a.y + oy); g.lineTo(b.x + ox, b.y + oy); g.stroke();
      }
    }
    for (const p of nodes) { g.fillStyle = '#7fe9ff'; g.beginPath(); g.arc(p.x + ox, p.y + oy, p.r, 0, 7); g.fill(); }
    if (links.length && packets.length < 18 && Math.random() < .2) { const l = links[Math.random() * links.length | 0]; packets.push({ a: l[0], b: l[1], t: 0, s: .008 + Math.random() * .012 }); }
    packets = packets.filter(k => (k.t += k.s) < 1);
    for (const k of packets) {
      const x = k.a.x + (k.b.x - k.a.x) * k.t + ox, y = k.a.y + (k.b.y - k.a.y) * k.t + oy;
      g.fillStyle = '#ffffff'; g.shadowColor = '#3ee0ff'; g.shadowBlur = 12 * DPR;
      g.beginPath(); g.arc(x, y, 1.8 * DPR, 0, 7); g.fill(); g.shadowBlur = 0;
    }
    sparks = sparks.filter(k => (k.l -= .025) > 0);
    for (const k of sparks) { k.x += k.vx; k.y += k.vy; k.vx *= .96; k.vy *= .96;
      g.fillStyle = `rgba(150,240,255,${k.l})`; g.shadowColor = '#3ee0ff'; g.shadowBlur = 10 * DPR;
      g.beginPath(); g.arc(k.x, k.y, 1.6 * DPR * k.l + .4, 0, 7); g.fill(); }
    g.shadowBlur = 0;
    // nodes near the finger/mouse glow and connect to it
    const fx = mx * W, fy = my * H;
    for (const p of nodes) { const d = Math.hypot(p.x + ox - fx, p.y + oy - fy); if (d < 140 * DPR) { g.strokeStyle = `rgba(62,224,255,${(1 - d / (140 * DPR)) * .5})`; g.beginPath(); g.moveTo(p.x + ox, p.y + oy); g.lineTo(fx, fy); g.stroke(); } }
    if (!reduce) requestAnimationFrame(frame);
  }
  frame();
}

/* ---------- scroll progress + reveal ---------- */
const prog = document.querySelector('.progress');
addEventListener('scroll', () => { if (prog) { const h = document.documentElement; prog.style.width = (h.scrollTop / Math.max(1, h.scrollHeight - innerHeight) * 100) + '%'; } }, { passive: true });
const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: .12 });
document.querySelectorAll('.rv').forEach((el, i) => { el.style.transitionDelay = (el.dataset.d || 0) + 'ms'; io.observe(el); });

/* ---------- card tilt + spotlight ---------- */
document.querySelectorAll('.card').forEach(c => {
  c.addEventListener('pointermove', e => {
    const r = c.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
    c.style.setProperty('--mx', x * 100 + '%'); c.style.setProperty('--my', y * 100 + '%');
    if (e.pointerType === 'mouse') { c.style.setProperty('--ry', (x - .5) * 10 + 'deg'); c.style.setProperty('--rx', (.5 - y) * 10 + 'deg'); }
  });
  c.addEventListener('pointerleave', () => { c.style.setProperty('--rx', '0deg'); c.style.setProperty('--ry', '0deg'); });
});

/* ---------- live terminal ---------- */
const pre = document.getElementById('term');
if (pre) {
  const SCRIPT = [
    ['cmd', 'ipconfig /flushdns'], ['ok', 'Cache de résolution DNS vidé. ✓'], ['gap'],
    ['cmd', 'ping 8.8.8.8'], ['out', 'Réponse de 8.8.8.8 : temps=14 ms'], ['gap'],
    ['cmd', 'repadmin /replsummary'], ['out', 'DC01-PAR   04m:12s   0 / 5'], ['out', 'DC02-MTL   11m:47s   0 / 5'], ['ok', '0 échec · tout est synchro ✓'], ['gap'],
    ['cmd', 'sfc /scannow'], ['warn', 'Fichiers corrompus trouvés…'], ['ok', 'Réparés. ✓']
  ];
  let html = '', li = 0, ci = 0;
  const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
  function step() {
    if (li >= SCRIPT.length) { setTimeout(() => { html = ''; li = 0; step(); }, 2600); return; }
    const [k, txt] = SCRIPT[li];
    if (k === 'cmd') {
      if (ci <= txt.length) { pre.innerHTML = html + '<span class="p">C:\\&gt; </span>' + esc(txt.slice(0, ci)) + '<span class="cur"></span>'; ci++; return setTimeout(step, 38 + Math.random() * 40); }
      html += '<span class="p">C:\\&gt; </span>' + esc(txt) + '\n'; ci = 0; li++; return setTimeout(step, 350);
    }
    html += k === 'gap' ? '\n' : `<span class="${k}">${esc(txt)}</span>\n`;
    pre.innerHTML = html + '<span class="cur"></span>'; li++; setTimeout(step, k === 'gap' ? 120 : 260);
  }
  step();
}

/* ---------- copy buttons ---------- */
document.querySelectorAll('.cmd').forEach(box => {
  const btn = document.createElement('button');
  btn.type = 'button'; btn.textContent = 'Copier'; box.appendChild(btn);
  btn.addEventListener('click', async () => {
    const code = box.querySelector('code');
    try { await navigator.clipboard.writeText(code.textContent); }
    catch (e) { const r = document.createRange(); r.selectNodeContents(code); const s = getSelection(); s.removeAllRanges(); s.addRange(r); try { document.execCommand('copy'); } catch (e2) {} }
    btn.textContent = 'Copié ✓'; btn.classList.add('ok');
    setTimeout(() => { btn.textContent = 'Copier'; btn.classList.remove('ok'); }, 1500);
  });
});
}

/* ---------- TP filters ---------- */
{
const bar = document.querySelector('.filters');
if (bar) bar.addEventListener('click', e => {
  const b = e.target.closest('button'); if (!b) return;
  bar.querySelectorAll('button').forEach(x => x.classList.toggle('on', x === b));
  const c = b.dataset.cat;
  document.querySelectorAll('.tp').forEach(t => t.classList.toggle('hide', c !== 'all' && t.dataset.cat !== c));
});
document.querySelectorAll('.tp').forEach(c => c.addEventListener('pointermove', e => {
  const r = c.getBoundingClientRect();
  c.style.setProperty('--mx', (e.clientX - r.left) + 'px'); c.style.setProperty('--my', (e.clientY - r.top) + 'px');
}));
}

/* ---------- HUD readouts ---------- */
{
const lat = document.getElementById('lat'), pkt = document.getElementById('pkt'), clk = document.getElementById('clk'), up = document.getElementById('up');
const t0 = Date.now();
function tick() {
  const d = new Date();
  if (clk) clk.textContent = [d.getHours(), d.getMinutes(), d.getSeconds()].map(n => String(n).padStart(2, '0')).join(':');
  if (lat) lat.textContent = (11 + Math.round(Math.random() * 6)) + ' ms';
  if (pkt) pkt.textContent = (1200 + Math.round(Math.random() * 400)).toLocaleString('fr-CA') + ' /s';
  if (up) { const s = Math.floor((Date.now() - t0) / 1000); up.textContent = String(Math.floor(s / 60)).padStart(2, '0') + ':' + String(s % 60).padStart(2, '0'); }
}
tick(); setInterval(tick, 1000);
/* ticker: duplicate content for seamless loop */
const tp = document.querySelector('.ticker p'); if (tp) tp.innerHTML += tp.innerHTML;
/* custom cursor */
if (matchMedia('(hover: hover) and (pointer: fine)').matches) {
  const dot = document.createElement('div'), ring = document.createElement('div');
  dot.className = 'cur-dot'; ring.className = 'cur-ring'; document.body.append(dot, ring);
  let x = -100, y = -100, rx = x, ry = y;
  addEventListener('pointermove', e => { x = e.clientX; y = e.clientY; dot.style.transform = `translate(${x}px,${y}px)`; });
  document.addEventListener('pointerover', e => ring.classList.toggle('big', !!e.target.closest('a,button,#core')));
  (function f() { rx += (x - rx) * .18; ry += (y - ry) * .18; ring.style.transform = `translate(${rx}px,${ry}px)`; requestAnimationFrame(f); })();
}
/* magnetic buttons */
document.querySelectorAll('.btn').forEach(b => {
  b.addEventListener('pointermove', e => { if (e.pointerType !== 'mouse') return; const r = b.getBoundingClientRect(); b.style.transform = `translate(${(e.clientX - r.left - r.width / 2) * .2}px,${(e.clientY - r.top - r.height / 2) * .3}px)`; });
  b.addEventListener('pointerleave', () => { b.style.transform = ''; });
});
}

/* ================= TOUCH EFFECTS ================= */
{
const touch = matchMedia('(hover: none), (pointer: coarse)').matches;
/* 1. on phones, the card in the middle of the screen lights up */
if (touch && 'IntersectionObserver' in window) {
  const mid = new IntersectionObserver(es => es.forEach(e => e.target.classList.toggle('act', e.isIntersecting)), { rootMargin: '-38% 0px -38% 0px' });
  document.querySelectorAll('.card, .tp, .step, .pj-home, .chap, .ps-card').forEach(el => mid.observe(el));
}
/* 2. tap ripple + light haptic (Android) */
document.addEventListener('pointerdown', e => {
  const el = e.target.closest('.btn, .card, .tp, .cmd, .step');
  if (!el) return;
  const r = el.getBoundingClientRect(), s = Math.max(r.width, r.height) * 2.2;
  const d = document.createElement('span'); d.className = 'rip';
  d.style.cssText = `width:${s}px;height:${s}px;left:${e.clientX - r.left - s / 2}px;top:${e.clientY - r.top - s / 2}px`;
  el.appendChild(d); setTimeout(() => d.remove(), 750);
  if (touch && navigator.vibrate) try { navigator.vibrate(8); } catch (x) {}
}, { passive: true });
}

/* ================= CATEGORY CAROUSEL ================= */
{
const rail = document.querySelector('.rail');
if (rail) {
  const step = () => (rail.querySelector('.cat')?.offsetWidth || 250) + 14;
  document.querySelector('.arrows .prev')?.addEventListener('click', () => rail.scrollBy({ left: -step(), behavior: 'smooth' }));
  document.querySelector('.arrows .next')?.addEventListener('click', () => rail.scrollBy({ left: step(), behavior: 'smooth' }));
  rail.querySelectorAll('.cat').forEach(c => c.addEventListener('click', () => {
    const b = document.querySelector(`.filters button[data-cat="${c.dataset.cat}"]`);
    if (b) b.click();
    document.getElementById('tp').scrollIntoView({ behavior: 'smooth' });
  }));
  if (matchMedia('(hover: none), (pointer: coarse)').matches && 'IntersectionObserver' in window) {
    const o = new IntersectionObserver(es => es.forEach(e => e.target.classList.toggle('act', e.intersectionRatio > .9)), { root: rail, threshold: [.9] });
    rail.querySelectorAll('.cat').forEach(c => o.observe(c));
  }
}
}

/* ================= FLOATING PROJECT BUTTON ================= */
{
const fab = document.querySelector('.fab'), sec = document.querySelector('.pj-home');
if (fab) {
  let inSec = false;
  const upd = () => fab.classList.toggle('show', scrollY > innerHeight * .6 && !inSec);
  if (sec && 'IntersectionObserver' in window) new IntersectionObserver(es => { inSec = es[0].isIntersecting; upd(); }).observe(sec);
  addEventListener('scroll', upd, { passive: true }); upd();
}
}
