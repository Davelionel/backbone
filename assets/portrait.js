// BACKBONE 0 · hero portrait built from particles (canvas 2D, no library)
(() => {
  const box = document.getElementById('core');
  if (!box) return;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const bg = document.createElement('canvas'), fg = document.createElement('canvas');
  [bg, fg].forEach(c => { c.style.position = 'absolute'; c.style.inset = '0'; c.style.width = '100%'; c.style.height = '100%'; box.appendChild(c); });
  const bx = bg.getContext('2d'), fx = fg.getContext('2d');
  let W = 0, H = 0, D = 1, img = null, buf = null, P = [], ready = false, t0 = 0, phase = 'wait', visible = true, scan = -1;
  let mx = -1e9, my = -1e9;

  const src = new Image();
  src.src = 'assets/portrait.png';
  src.onload = () => { build(); ready = true; };

  function size() {
    const r = box.getBoundingClientRect();
    D = Math.min(devicePixelRatio || 1, 1.5);
    W = Math.max(200, Math.round(r.width * D)); H = Math.max(200, Math.round(r.height * D));
    bg.width = fg.width = W; bg.height = fg.height = H;
    img = fx.createImageData(W, H); buf = new Uint32Array(img.data.buffer);
  }

  function build() {
    size();
    const c = document.createElement('canvas'); c.width = src.width; c.height = src.height;
    const x = c.getContext('2d'); x.drawImage(src, 0, 0);
    const d = x.getImageData(0, 0, c.width, c.height).data;
    const sc = Math.min(W * .98 / c.width, H * .97 / c.height);
    const ox = (W - c.width * sc) / 2, oy = H - c.height * sc - H * .02;
    const blk = Math.max(1, Math.round(sc * .82));
    const old = P; P = [];
    for (let y = 0; y < c.height; y++) for (let k = 0; k < c.width; k++) {
      const i = (y * c.width + k) * 4, a = d[i + 3];
      if (a < 90) continue;
      const r = Math.min(255, d[i] * 1.08), g = Math.min(255, d[i + 1] * 1.08), b = Math.min(255, d[i + 2] * 1.12);
      const p = { tx: ox + k * sc, ty: oy + y * sc, r, g, b, a: a / 255, blk, x: 0, y: 0, sx: 0, sy: 0, del: 0, ph: Math.random() * 6.28, ox: 0, oy: 0 };
      P.push(p);
    }
    scatter(true);
    if (old.length && phase === 'idle') { P.forEach(p => { p.x = p.tx; p.y = p.ty; }); }
  }

  // every particle starts somewhere around the frame and flies to its pixel
  function scatter(fromEdges) {
    const R = Math.hypot(W, H) * .75;
    P.forEach(p => {
      if (fromEdges) { const a = Math.random() * 6.283, rr = R * (.55 + Math.random() * .6); p.sx = W / 2 + Math.cos(a) * rr; p.sy = H / 2 + Math.sin(a) * rr; }
      else { const a = Math.atan2(p.y - H * .55, p.x - W / 2) + (Math.random() - .5) * .9, v = 80 + Math.random() * R * .7; p.fx = p.x; p.fy = p.y; p.sx = p.x + Math.cos(a) * v; p.sy = p.y + Math.sin(a) * v; }
      p.del = Math.random() * .9 + (p.ty / H) * .45;
      if (fromEdges) { p.x = p.sx; p.y = p.sy; }
    });
  }

  function start() { if (!ready || phase !== 'wait') return; if (reduce) { P.forEach(p => { p.x = p.tx; p.y = p.ty; }); phase = 'idle'; draw(0); return; } t0 = performance.now(); phase = 'build'; }

  const CY = [62, 224, 255];
  function draw(now) {
    // background: slow dashed orbits, like the old core
    bx.clearRect(0, 0, W, H);
    const tt = now / 1000;
    bx.save(); bx.translate(W / 2, H * .52); bx.lineWidth = 1 * D;
    for (let i = 0; i < 3; i++) {
      bx.save(); bx.rotate(tt * (.05 + i * .03) * (i % 2 ? -1 : 1) + i);
      bx.setLineDash([6 * D, 9 * D]); bx.strokeStyle = `rgba(62,224,255,${.16 - i * .03})`;
      bx.beginPath(); bx.ellipse(0, 0, W * (.44 + i * .03), H * (.17 + i * .09), 0, 0, 6.283); bx.stroke(); bx.restore();
    }
    const halo = bx.createRadialGradient(0, -H * .05, 0, 0, -H * .05, W * .42); halo.addColorStop(0, 'rgba(47,107,255,.22)'); halo.addColorStop(1, 'rgba(47,107,255,0)');
    bx.fillStyle = halo; bx.fillRect(-W / 2, -H / 2, W, H); bx.restore();

    // particles straight into the pixel buffer
    buf.fill(0);
    const T = phase === 'build' ? (now - t0) / 1000 : (phase === 'burst' ? -1 : 99);
    const kb = phase === 'burst' ? 1 - Math.pow(1 - Math.min(1, (now - t0) / 450), 3) : 0;
    let done = true;
    const rep = 70 * D, rep2 = rep * rep;
    for (let n = 0; n < P.length; n++) {
      const p = P[n];
      let q = phase === 'burst' ? .999 : Math.min(1, Math.max(0, (T - p.del) / 1.5));
      if (q < 1) done = false;
      const e = 1 - Math.pow(1 - q, 3);
      let x, y;
      if (phase === 'burst') { x = p.fx + (p.sx - p.fx) * kb; y = p.fy + (p.sy - p.fy) * kb; q = .999; }
      else if (q < 1) { const sw = Math.sin(q * 3.1416) * 40 * D * Math.sin(p.ph); x = p.sx + (p.tx - p.sx) * e + sw * .6; y = p.sy + (p.ty - p.sy) * e - sw * .4; }
      else { x = p.tx + Math.sin(tt * 1.3 + p.ph) * .35 * D; y = p.ty + Math.cos(tt * 1.1 + p.ph) * .35 * D; }
      // pointer pushes particles away, they spring back
      const dx = x + p.ox - mx, dy = y + p.oy - my, d2 = dx * dx + dy * dy;
      if (d2 < rep2 && q >= 1) { const f = (1 - Math.sqrt(d2) / rep) * 9 * D; const l = Math.sqrt(d2) || 1; p.ox += dx / l * f; p.oy += dy / l * f; }
      p.ox *= .9; p.oy *= .9; x += p.ox; y += p.oy;
      p.x = x; p.y = y;
      // in flight: cyan sparks; landed: true colour
      const m = q < 1 ? .25 + .5 * e : 1;
      let r = CY[0] + (p.r - CY[0]) * m, g = CY[1] + (p.g - CY[1]) * m, b = CY[2] + (p.b - CY[2]) * m;
      if (scan >= 0) { const dd = Math.abs(p.ty - scan); if (dd < 14 * D) { const k = 1 - dd / (14 * D); r += (180 - r) * k * .6; g += (255 - g) * k * .6; b += (255 - b) * k * .6; } }
      const al = Math.round(255 * p.a * (q < 1 ? .55 + .45 * e : 1));
      const col = (al << 24) | (Math.round(b) << 16) | (Math.round(g) << 8) | Math.round(r);
      const s = q < 1 ? Math.max(1, p.blk - 1) : p.blk;
      const x0 = x | 0, y0 = y | 0;
      if (x0 < 0 || y0 < 0 || x0 + s >= W || y0 + s >= H) continue;
      for (let j = 0; j < s; j++) { let o = (y0 + j) * W + x0; for (let i = 0; i < s; i++) buf[o++] = col; }
    }
    fx.putImageData(img, 0, 0);
    if (phase === 'build' && done) { phase = 'idle'; scan = 0; }
    if (phase === 'burst' && kb >= 1) { phase = 'build'; t0 = now; P.forEach(p => { p.del *= .6; }); }
    if (scan >= 0) { scan += 9 * D; if (scan > H) scan = -1; }
  }

  function loop(now) { if (visible && phase !== 'wait') draw(now); requestAnimationFrame(loop); }
  if (!reduce) requestAnimationFrame(loop);

  // start once the intro splash is gone and the hero is on screen
  new IntersectionObserver(es => { visible = es[0].isIntersecting; }).observe(box);
  const waitIntro = setInterval(() => { const it = document.getElementById('intro'); if ((!it || it.classList.contains('out')) && ready) { clearInterval(waitIntro); setTimeout(start, it ? 500 : 150); } }, 120);

  box.addEventListener('pointermove', e => { const r = box.getBoundingClientRect(); mx = (e.clientX - r.left) * D; my = (e.clientY - r.top) * D; });
  box.addEventListener('pointerleave', () => { mx = my = -1e9; });
  box.addEventListener('pointerup', e => { if (e.pointerType !== 'mouse') mx = my = -1e9; });
  box.addEventListener('click', () => {
    if (reduce || phase !== 'idle') return;
    scatter(false); t0 = performance.now(); phase = 'burst'; mx = my = -1e9;
    if (navigator.vibrate) try { navigator.vibrate(12); } catch (x) {}
  });
  let rt; addEventListener('resize', () => { clearTimeout(rt); rt = setTimeout(() => { if (!ready) return; const was = phase; build(); if (was !== 'build') { P.forEach(p => { p.x = p.tx; p.y = p.ty; }); phase = was === 'wait' ? 'wait' : 'idle'; if (reduce) draw(0); } }, 200); });
  window.__portrait = { start, draw: (t) => draw(t), state: () => phase };
})();
