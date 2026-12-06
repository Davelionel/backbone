// BACKBONE 0 · Area 0 core (three.js)
import * as THREE from './three.module.min.js';

const box = document.getElementById('core');
if (box) {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const R = new THREE.WebGLRenderer({ antialias: true, alpha: true });
  R.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
  box.appendChild(R.domElement);
  const sc = new THREE.Scene();
  const cam = new THREE.PerspectiveCamera(40, 1, .1, 100);
  cam.position.set(0, 0, 7.4);
  const CY = new THREE.Color('#3ee0ff'), BL = new THREE.Color('#2f6bff'), VI = new THREE.Color('#8b5cf6');
  const add = { blending: THREE.AdditiveBlending, transparent: true, depthWrite: false };

  const G = new THREE.Group(); sc.add(G);
  // glow sprite texture
  const gc = document.createElement('canvas'); gc.width = gc.height = 128;
  const gx = gc.getContext('2d'); const gr = gx.createRadialGradient(64, 64, 0, 64, 64, 64);
  gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(.25, 'rgba(120,230,255,.6)'); gr.addColorStop(1, 'rgba(0,0,0,0)');
  gx.fillStyle = gr; gx.fillRect(0, 0, 128, 128);
  const glowTex = new THREE.CanvasTexture(gc);
  const sprite = (s, c, o = 1) => { const m = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex, color: c, opacity: o, ...add })); m.scale.setScalar(s); return m; };

  // shell
  const shellGeo = new THREE.IcosahedronGeometry(1.6, 2);
  G.add(new THREE.LineSegments(new THREE.EdgesGeometry(shellGeo), new THREE.LineBasicMaterial({ color: CY, opacity: .22, ...add })));
  const outer = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.IcosahedronGeometry(2.05, 1)), new THREE.LineBasicMaterial({ color: BL, opacity: .12, ...add }));
  G.add(outer);
  // nodes on the shell
  const pos = shellGeo.attributes.position, seen = new Set(), nodes = [];
  for (let i = 0; i < pos.count; i++) { const v = new THREE.Vector3().fromBufferAttribute(pos, i); const k = v.toArray().map(n => n.toFixed(3)).join(); if (!seen.has(k)) { seen.add(k); nodes.push(v); } }
  const pg = new THREE.BufferGeometry().setFromPoints(nodes);
  G.add(new THREE.Points(pg, new THREE.PointsMaterial({ color: '#bff6ff', size: .045, ...add })));
  // core
  const core = new THREE.Mesh(new THREE.IcosahedronGeometry(.5, 1), new THREE.MeshBasicMaterial({ color: CY, wireframe: true, ...add, opacity: .9 }));
  G.add(core);
  const coreGlow = sprite(3.2, CY, .75); G.add(coreGlow);
  G.add(sprite(6.5, BL, .25));

  // orbit rings
  const rings = [];
  [[2.45, .35, .0, CY], [2.75, -.6, .9, VI], [3.05, 1.2, -.4, BL]].forEach(([r, tx, tz, c], i) => {
    const pts = []; for (let a = 0; a <= 128; a++) { const t = a / 128 * Math.PI * 2; pts.push(new THREE.Vector3(Math.cos(t) * r, 0, Math.sin(t) * r)); }
    const g = new THREE.BufferGeometry().setFromPoints(pts);
    const line = new THREE.Line(g, new THREE.LineDashedMaterial({ color: c, dashSize: .12 + i * .05, gapSize: .1, opacity: .55, ...add }));
    line.computeLineDistances();
    const holder = new THREE.Group(); holder.rotation.set(tx, 0, tz); holder.add(line);
    const sat = sprite(.5, c, 1); sat.position.set(r, 0, 0); const satG = new THREE.Group(); satG.add(sat); holder.add(satG);
    sc.add(holder); rings.push({ holder, satG, sp: .25 + i * .12 });
  });

  // data arcs with packets
  const arcs = [];
  function newArc() {
    const a = nodes[Math.random() * nodes.length | 0], b = nodes[Math.random() * nodes.length | 0];
    if (a.distanceTo(b) < 1.2) return;
    const mid = a.clone().add(b).multiplyScalar(.5).normalize().multiplyScalar(1.6 + a.distanceTo(b) * .45);
    const curve = new THREE.QuadraticBezierCurve3(a, mid, b);
    const line = new THREE.Line(new THREE.BufferGeometry().setFromPoints(curve.getPoints(40)), new THREE.LineBasicMaterial({ color: Math.random() < .7 ? CY : VI, opacity: 0, ...add }));
    const pk = sprite(.32, '#ffffff', 1);
    G.add(line); G.add(pk);
    arcs.push({ curve, line, pk, t: 0, sp: .006 + Math.random() * .01 });
  }

  // interaction: drag to spin, pointer parallax
  let rx = .3, ry = 0, vx = 0, vy = .0025, drag = false, lx = 0, ly = 0, px = 0, py = 0;
  box.addEventListener('pointerdown', e => { drag = true; lx = e.clientX; ly = e.clientY; box.setPointerCapture(e.pointerId); });
  box.addEventListener('pointermove', e => { if (!drag) return; vy = (e.clientX - lx) * .0009; vx = (e.clientY - ly) * .0009; lx = e.clientX; ly = e.clientY; });
  box.addEventListener('pointerup', () => { drag = false; });
  addEventListener('pointermove', e => { px = e.clientX / innerWidth - .5; py = e.clientY / innerHeight - .5; });
  let lastY = scrollY;
  addEventListener('scroll', () => { const d = scrollY - lastY; lastY = scrollY; vy += d * .00035; vx += d * .00012; }, { passive: true });
  // tap on the core = pulse + burst of packets
  let pulse = 0;
  box.addEventListener('click', () => { pulse = 1; for (let k = 0; k < 5; k++) newArc(); if (navigator.vibrate) try { navigator.vibrate(12); } catch (x) {} });

  function size() { const w = box.clientWidth, h = box.clientHeight; R.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix(); }
  size(); new ResizeObserver(size).observe(box);

  let visible = true;
  new IntersectionObserver(es => { visible = es[0].isIntersecting; }).observe(box);
  const clock = new THREE.Clock();
  (function loop() {
    requestAnimationFrame(loop);
    if (!visible) return;
    const t = clock.getElapsedTime();
    if (!drag) { vy += (.0025 - vy) * .02; vx *= .95; }
    ry += vy; rx = Math.max(-1, Math.min(1, rx + vx));
    G.rotation.set(rx + py * .25, ry + px * .35, 0);
    outer.rotation.y = -t * .05;
    core.rotation.set(t * .6, t * .9, 0);
    pulse *= .94;
    const beat = 1 + Math.sin(t * 2.2) * .08 + pulse * .6;
    core.scale.setScalar(beat); coreGlow.scale.setScalar(3.2 * beat);
    rings.forEach(r => { r.satG.rotation.y = t * r.sp; r.holder.children[0].rotation.y = -t * r.sp * .3; });
    if (!reduce && arcs.length < 9 && Math.random() < .08) newArc();
    G.scale.setScalar(1 + pulse * .08);
    for (let i = arcs.length - 1; i >= 0; i--) {
      const a = arcs[i]; a.t += a.sp;
      a.pk.position.copy(a.curve.getPoint(Math.min(1, a.t)));
      a.line.material.opacity = Math.sin(Math.min(1, a.t) * Math.PI) * .7;
      if (a.t >= 1) { G.remove(a.line, a.pk); a.line.geometry.dispose(); a.line.material.dispose(); a.pk.material.dispose(); arcs.splice(i, 1); }
    }
    R.render(sc, cam);
  })();
}
