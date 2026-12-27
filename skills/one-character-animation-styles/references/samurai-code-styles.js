// One samurai, three materials. Drawn in a 301 x 508 space (the size of GoBird's origami drawing),
// one breath every 6 seconds. paint(ctx, seconds, style, W, H) is a pure function of time,
// so frame 180 at 30 fps equals frame 0 and the loop has no seam.
const CYCLE = 6;
const TAU = Math.PI * 2;
const DW = 301, DH = 508;

function breathAt(s) { return (1 - Math.cos(TAU * s / CYCLE)) / 2; }
function wrap(s) { return ((s % CYCLE) + CYCLE) % CYCLE; }
function clamp01(v) { return v < 0 ? 0 : v > 1 ? 1 : v; }
function ease(v) { v = clamp01(v); return v * v * (3 - 2 * v); }

// Parts: name, group (which breath offset moves it), points, two tones per material.
const PARTS = [
  // crossed legs and feet stay planted on the rock
  { g: 'fixed', pts: [[70, 346], [230, 346], [248, 394], [52, 394]], o: ['#1f2f5c', '#2c4180'], k: 'navy' },
  { g: 'fixed', pts: [[150, 350], [230, 346], [248, 394], [150, 394]], o: ['#263a72', '#1a2850'], k: 'navy2' },
  { g: 'fixed', pts: [[62, 380], [92, 372], [100, 392], [58, 394]], o: ['#efe4cc', '#d9caa8'], k: 'cream' },
  { g: 'fixed', pts: [[238, 380], [208, 372], [200, 392], [242, 394]], o: ['#efe4cc', '#d9caa8'], k: 'cream' },
  // torso armour, sleeves and sash ride the chest
  { g: 'chest', pts: [[112, 232], [188, 232], [200, 332], [100, 332]], o: ['#24346a', '#31478c'], k: 'navy' },
  { g: 'chest', pts: [[150, 232], [188, 232], [200, 332], [150, 332]], o: ['#2d4386', '#1d2b58'], k: 'navy2' },
  { g: 'chest', pts: [[112, 244], [100, 262], [78, 318], [96, 338], [128, 340], [110, 300]], o: ['#f2e8d2', '#ddd0b2'], k: 'cream' },
  { g: 'chest', pts: [[188, 244], [200, 262], [222, 318], [204, 338], [172, 340], [190, 300]], o: ['#f2e8d2', '#ddd0b2'], k: 'cream' },
  { g: 'chest', pts: [[100, 316], [200, 316], [203, 334], [97, 334]], o: ['#c8312b', '#a3231f'], k: 'red' },
  { g: 'chest', pts: [[136, 334], [164, 334], [158, 352], [142, 352]], o: ['#c8312b', '#a3231f'], k: 'red' },
  // cupped hands barely move
  { g: 'hands', pts: [[128, 334], [150, 322], [172, 334], [150, 346]], o: ['#f6edda', '#e3d6b8'], k: 'cream' },
  // neck and head
  { g: 'head', pts: [[142, 214], [158, 214], [160, 234], [140, 234]], o: ['#e9dcc0', '#d6c6a2'], k: 'cream' },
  { g: 'head', pts: [[150, 168], [172, 180], [174, 204], [160, 220], [140, 220], [126, 204], [128, 180]], o: ['#f4ead6', '#e0d2b2'], k: 'face' },
  { g: 'head', pts: [[128, 182], [150, 166], [172, 182], [170, 172], [150, 160], [130, 172]], o: ['#16161c', '#2a2a33'], k: 'hair' },
  { g: 'head', pts: [[144, 160], [156, 160], [158, 146], [150, 140], [142, 146]], o: ['#16161c', '#2a2a33'], k: 'hair' },
];
// shoulder plates: hinge at the collar, open 2.5 degrees on the inhale
const PLATES = [
  { pivot: [124, 234], dir: -1, pts: [[124, 234], [104, 228], [80, 240], [76, 270], [106, 268]], o: ['#1b2852', '#33499a'], k: 'navy' },
  { pivot: [176, 234], dir: 1, pts: [[176, 234], [196, 228], [220, 240], [224, 270], [194, 268]], o: ['#1b2852', '#33499a'], k: 'navy' },
];
const MOUNTAINS = [
  [[0, 300], [40, 170], [90, 300]], [[40, 170], [90, 300], [70, 300]],
  [[60, 300], [120, 130], [185, 300]], [[120, 130], [185, 300], [150, 300]],
  [[160, 300], [225, 160], [301, 300]], [[225, 160], [301, 300], [262, 300]],
];
const ROCK = [[[46, 394], [254, 394], [270, 420], [30, 420]], [[150, 394], [254, 394], [270, 420], [150, 420]]];
const WATER_Y = 420;

function offsetsAt(s) {
  const b = breathAt(s);
  const bh = breathAt(s - 0.4); // the head settles a little later
  return { b, chest: -6 * b, plate: -5 * b, hands: -1.6 * b, head: -5.5 * bh, fixed: 0, ang: 2.5 * b * Math.PI / 180 };
}

function poly(ctx, pts, dy = 0) {
  ctx.beginPath();
  pts.forEach((p, i) => (i ? ctx.lineTo(p[0], p[1] + dy) : ctx.moveTo(p[0], p[1] + dy)));
  ctx.closePath();
}
function rotPts(pts, pivot, a, dy) {
  const c = Math.cos(a), s = Math.sin(a);
  return pts.map(([x, y]) => {
    const dx = x - pivot[0], dyy = y - pivot[1];
    return [pivot[0] + dx * c - dyy * s, pivot[1] + dx * s + dyy * c + dy];
  });
}
function figureParts(s) {
  const o = offsetsAt(s);
  const list = PARTS.map((p) => ({ ...p, cur: p.pts.map(([x, y]) => [x, y + o[p.g]]) }));
  PLATES.forEach((p) => list.splice(8, 0, { ...p, cur: rotPts(p.pts, p.pivot, p.dir * o.ang, o.plate) }));
  return { list, o };
}

// falling leaf: hidden before 1.6 s, lands on the pond at 4.14 s, gone by 5.6 s
function leafState(s) {
  if (s < 1.6 || s > 5.6) return null;
  if (s <= 4.14) {
    const u = (s - 1.6) / (4.14 - 1.6);
    return { x: 214 + 22 * Math.sin(u * 7) + 16 * u, y: -12 + (WATER_Y + 12 + 12) * ease(u * 1.02), r: u * 9.5, a: 1 };
  }
  const v = (s - 4.14) / (5.6 - 4.14);
  return { x: 230 + 6 * v, y: WATER_Y + 12, r: 9.5, a: 1 - ease(v), flat: true };
}
function leafShape(ctx, x, y, r, flat, fill) {
  ctx.save();
  ctx.translate(x, y);
  ctx.rotate(r);
  if (flat) ctx.scale(1, 0.45);
  ctx.beginPath();
  const pts = [[0, -9], [3, -3], [9, -5], [5, 1], [8, 6], [1, 4], [0, 9], [-1, 4], [-8, 6], [-5, 1], [-9, -5], [-3, -3]];
  pts.forEach((p, i) => (i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])));
  ctx.closePath();
  ctx.fillStyle = fill;
  ctx.fill();
  ctx.restore();
}
function ripples(s) {
  const out = [];
  for (let i = 0; i < 3; i++) {
    const t0 = 4.14 + 0.14 * i;
    const u = (s - t0) / 1.1;
    if (u > 0 && u < 1) out.push({ rx: 6 + 34 * u, ry: 2 + 8 * u, a: (1 - u) * 0.9 });
  }
  return out;
}

function shade(ctx, pts, tone) {
  // a fold: the triangle from the first edge to the centroid gets the second tone
  const cx = pts.reduce((a, p) => a + p[0], 0) / pts.length;
  const cy = pts.reduce((a, p) => a + p[1], 0) / pts.length;
  ctx.beginPath();
  ctx.moveTo(pts[0][0], pts[0][1]);
  ctx.lineTo(pts[1][0], pts[1][1]);
  ctx.lineTo(cx, cy);
  ctx.closePath();
  ctx.fillStyle = tone;
  ctx.fill();
}

const GLASS = { navy: '#2346b8', navy2: '#5b2fa6', cream: '#f0c75e', red: '#d1312a', face: '#f6dca0', hair: '#1b1b22' };
const GLOW = { navy: '#36d6ff', navy2: '#36d6ff', cream: '#ffcf5a', red: '#ff5a3c', face: '#ffcf5a', hair: '#ffcf5a' };

function paintOrigami(ctx, s) {
  ctx.fillStyle = '#f3ead8';
  ctx.fillRect(0, 0, DW, DH);
  MOUNTAINS.forEach((m, i) => { poly(ctx, m); ctx.fillStyle = i % 2 ? '#cbbf9f' : '#e4d9bd'; ctx.fill(); });
  ctx.fillStyle = '#2b3a67'; ctx.fillRect(0, WATER_Y - 6, DW, DH);
  for (let i = 0; i < 6; i++) { poly(ctx, [[0, WATER_Y + 10 + i * 16], [DW, WATER_Y + 2 + i * 16], [DW, WATER_Y + 8 + i * 16], [0, WATER_Y + 16 + i * 16]]); ctx.fillStyle = i % 2 ? '#33467a' : '#24325a'; ctx.fill(); }
  ROCK.forEach((r, i) => { poly(ctx, r); ctx.fillStyle = i ? '#4d6a3c' : '#5f7f4a'; ctx.fill(); });
  [[40, 60, 0.4], [70, 92, -0.6], [262, 70, 0.9]].forEach(([x, y, r]) => leafShape(ctx, x, y, r, false, '#c8312b'));
  const { list } = figureParts(s);
  list.forEach((p) => {
    poly(ctx, p.cur); ctx.fillStyle = p.o[0]; ctx.fill();
    shade(ctx, p.cur, p.o[1]);
    ctx.strokeStyle = 'rgba(40,30,20,0.18)'; ctx.lineWidth = 0.6; poly(ctx, p.cur); ctx.stroke();
  });
  eyes(ctx, s, '#3a2a20');
  pond(ctx, s, 'rgba(243,234,216,', '#c8312b');
}
function eyes(ctx, s, color) {
  const dy = offsetsAt(s).head;
  ctx.strokeStyle = color; ctx.lineWidth = 1.4; ctx.lineCap = 'round';
  [[140, 194], [160, 194]].forEach(([x, y]) => { ctx.beginPath(); ctx.moveTo(x - 5, y + dy); ctx.quadraticCurveTo(x, y + 3 + dy, x + 5, y + dy); ctx.stroke(); });
}
function pond(ctx, s, rippleRgbaPrefix, leafColor) {
  const leaf = leafState(s);
  if (leaf) { ctx.globalAlpha = leaf.a; leafShape(ctx, leaf.x, leaf.y, leaf.r, leaf.flat, leafColor); ctx.globalAlpha = 1; }
  ripples(s).forEach((r) => {
    ctx.strokeStyle = rippleRgbaPrefix + r.a + ')'; ctx.lineWidth = 1;
    ctx.beginPath(); ctx.ellipse(232, WATER_Y + 12, r.rx, r.ry, 0, 0, TAU); ctx.stroke();
  });
}

function paintGlass(ctx, s) {
  ctx.fillStyle = '#121218'; ctx.fillRect(0, 0, DW, DH);
  // amber halo and mountains as panes
  ctx.beginPath(); ctx.arc(150, 190, 70, 0, TAU); ctx.fillStyle = '#e9a23b'; ctx.fill();
  MOUNTAINS.forEach((m, i) => { poly(ctx, m); ctx.fillStyle = i % 2 ? '#3d7fb0' : '#5aa6c8'; ctx.fill(); ctx.strokeStyle = '#121218'; ctx.lineWidth = 2.4; ctx.stroke(); });
  poly(ctx, [[0, WATER_Y], [DW, WATER_Y], [DW, DH], [0, DH]]); ctx.fillStyle = '#1aa39a'; ctx.fill();
  ROCK.forEach((r, i) => { poly(ctx, r); ctx.fillStyle = i ? '#3f8f4f' : '#56a85f'; ctx.fill(); ctx.strokeStyle = '#121218'; ctx.lineWidth = 2.4; ctx.stroke(); });
  const { list } = figureParts(0); // the panes stay fixed: only light moves
  list.forEach((p) => { poly(ctx, p.cur); ctx.fillStyle = GLASS[p.k]; ctx.fill(); });
  // sunlight band clipped to the glass, sweeping left to right from 1 s to 3 s
  const u = (s - 1) / 2;
  if (u > 0 && u < 1) {
    ctx.save();
    ctx.beginPath(); ctx.rect(0, 0, DW, DH); ctx.clip();
    const x = -120 + u * (DW + 240);
    const g = ctx.createLinearGradient(x - 60, 0, x + 60, 0);
    g.addColorStop(0, 'rgba(255,245,210,0)'); g.addColorStop(0.5, 'rgba(255,245,210,0.55)'); g.addColorStop(1, 'rgba(255,245,210,0)');
    ctx.fillStyle = g;
    ctx.translate(0, 0);
    ctx.fillRect(0, 0, DW, DH);
    ctx.restore();
  }
  // lead lines stay on top and opaque
  ctx.strokeStyle = '#121218'; ctx.lineWidth = 2.4; ctx.lineJoin = 'round';
  list.forEach((p) => { poly(ctx, p.cur); ctx.stroke(); });
  ctx.beginPath(); ctx.arc(150, 190, 70, 0, TAU); ctx.stroke();
  eyes(ctx, 0, '#121218');
}

function sleevePath(o) {
  // hands up the sleeve to the collar, then to the topknot
  return [[150, 334 + o.hands], [112, 330 + o.chest], [88, 318 + o.chest], [104, 262 + o.chest], [124, 236 + o.plate], [150, 216 + o.head], [150, 166 + o.head], [150, 142 + o.head]];
}
function along(path, u0, u1, ctx) {
  let total = 0; const seg = [];
  for (let i = 1; i < path.length; i++) { const d = Math.hypot(path[i][0] - path[i - 1][0], path[i][1] - path[i - 1][1]); seg.push(d); total += d; }
  const a = clamp01(u0) * total, b = clamp01(u1) * total;
  let acc = 0; let started = false;
  ctx.beginPath();
  for (let i = 1; i < path.length; i++) {
    const s0 = acc, s1 = acc + seg[i - 1];
    if (s1 >= a && s0 <= b) {
      const t0 = Math.max(0, (a - s0) / seg[i - 1]), t1 = Math.min(1, (b - s0) / seg[i - 1]);
      const p0 = [path[i - 1][0] + (path[i][0] - path[i - 1][0]) * t0, path[i - 1][1] + (path[i][1] - path[i - 1][1]) * t0];
      const p1 = [path[i - 1][0] + (path[i][0] - path[i - 1][0]) * t1, path[i - 1][1] + (path[i][1] - path[i - 1][1]) * t1];
      if (!started) { ctx.moveTo(p0[0], p0[1]); started = true; }
      ctx.lineTo(p1[0], p1[1]);
    }
    acc = s1;
  }
}
function paintLight(ctx, s) {
  ctx.fillStyle = '#05060c'; ctx.fillRect(0, 0, DW, DH);
  const drawFigure = (time, alpha) => {
    ctx.globalAlpha = alpha;
    MOUNTAINS.forEach((m) => { poly(ctx, m); ctx.strokeStyle = 'rgba(70,110,255,0.55)'; ctx.lineWidth = 1; ctx.stroke(); });
    const { list, o } = figureParts(time);
    list.forEach((p) => {
      poly(ctx, p.cur); ctx.strokeStyle = GLOW[p.k]; ctx.globalAlpha = alpha * 0.22; ctx.lineWidth = 4; ctx.stroke();
      ctx.globalAlpha = alpha; ctx.lineWidth = 0.9; ctx.stroke();
    });
    eyes(ctx, time, '#ffcf5a');
    // gold pulse: hands to topknot over 1.2 s, starting at 1.5 s, both sleeves
    const u = (time - 1.5) / 1.2;
    if (u > 0 && u < 1.25) {
      [1, -1].forEach((side) => {
        const path = sleevePath(o).map(([x, y]) => [150 + side * (x - 150), y]);
        ctx.strokeStyle = '#fff1b8'; ctx.lineCap = 'round';
        ctx.globalAlpha = alpha * 0.3; ctx.lineWidth = 6; along(path, u - 0.18, u, ctx); ctx.stroke();
        ctx.globalAlpha = alpha; ctx.lineWidth = 1.8; along(path, u - 0.12, u, ctx); ctx.stroke();
      });
    }
    ctx.globalAlpha = 1;
  };
  drawFigure(s, 1);
  // the pond echoes the figure 0.15 s later
  ctx.save();
  ctx.beginPath(); ctx.rect(0, WATER_Y, DW, DH - WATER_Y); ctx.clip();
  ctx.translate(0, WATER_Y * 2); ctx.scale(1, -1);
  drawFigure(wrap(s - 0.15), 0.35);
  ctx.restore();
  ctx.strokeStyle = 'rgba(54,214,255,0.6)'; ctx.lineWidth = 0.8; ctx.beginPath(); ctx.moveTo(0, WATER_Y); ctx.lineTo(DW, WATER_Y); ctx.stroke();
  pond(ctx, s, 'rgba(255,207,90,', '#ff5a3c');
}

function paint(ctx, seconds, style, W, H) {
  const s = wrap(seconds);
  ctx.save();
  ctx.clearRect(0, 0, W, H);
  const k = Math.max(W / DW, H / DH); // cover the frame
  ctx.translate((W - DW * k) / 2, (H - DH * k) / 2);
  ctx.scale(k, k);
  if (style === 'glass') paintGlass(ctx, s);
  else if (style === 'light') paintLight(ctx, s);
  else paintOrigami(ctx, s);
  ctx.restore();
}
