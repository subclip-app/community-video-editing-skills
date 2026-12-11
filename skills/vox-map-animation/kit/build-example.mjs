// Worked example: writes the six HyperFrames layers of our Strait of Gibraltar test film.
// Copy it, change the places, words and times, run it, then paste each file into
// validate_runtime_layer_source and add_runtime_layer (kind "hyperframes", full frame).
//   node kit/build-example.mjs <out-folder> <photo-url-from-list_editor_assets>
import fs from "node:fs";
import { grid, project, tilesHtml, shapesSvg, seaSvg, SOURCES, DEFAULT_IMAGERY, DEFAULT_RELIEF } from "./vox-map-kit.mjs";

const IMAGERY = process.argv[4] || DEFAULT_IMAGERY;
const CREDIT = SOURCES[IMAGERY].credit;
const SAT_CREDIT = `<div class="credit">${CREDIT}</div>`;

const OUT = process.argv[2] || "layers";
fs.mkdirSync(OUT, { recursive: true });
const PHOTO = process.argv[3] || "PHOTO_URL";

const FONTS = `
@font-face{font-family:"VoxSans";font-weight:700;src:url(https://cdn.jsdelivr.net/npm/@fontsource/inter@5.0.18/files/inter-latin-700-normal.woff2) format("woff2")}
@font-face{font-family:"VoxSans";font-weight:900;src:url(https://cdn.jsdelivr.net/npm/@fontsource/inter@5.0.18/files/inter-latin-900-normal.woff2) format("woff2")}
@font-face{font-family:"VoxSerif";font-style:italic;font-weight:600;src:url(https://cdn.jsdelivr.net/npm/@fontsource/source-serif-4@5.0.19/files/source-serif-4-latin-600-italic.woff2) format("woff2")}`;

const BASE_CSS = `
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1920px;height:1080px;overflow:hidden;background:transparent}
#scene{position:relative;width:1920px;height:1080px;overflow:hidden;background:#0c1116;font-family:"VoxSans",Arial,sans-serif;-webkit-font-smoothing:antialiased}
.cam{position:absolute;inset:0;perspective:1500px;perspective-origin:960px 540px;overflow:hidden}
.plane{position:absolute;left:0;top:0;transform-style:preserve-3d;will-change:transform}
.tiles img{width:256px;height:256px;display:block}
.ov{position:absolute;left:0;top:0;overflow:visible}
.pin{position:absolute;width:0;height:0}
.pin-in{position:absolute;left:0;bottom:0;transform-origin:50% 100%;display:flex;flex-direction:column;align-items:center}
.pop{display:flex;flex-direction:column;align-items:center}
.pill{background:#191d24;color:#fff;font-weight:700;font-size:34px;letter-spacing:.04em;padding:7px 18px;border-radius:3px;box-shadow:0 6px 16px rgba(0,0,0,.5);white-space:nowrap;text-transform:uppercase}
.pill.blue{background:#4d67ba}.pill.amber{background:#f5d142;color:#14161a;font-weight:900}.pill.red{background:#c53636}
.stem{width:2px;height:16px;background:#fff;box-shadow:0 0 6px rgba(255,255,255,.9)}
.dot{width:11px;height:11px;border-radius:50%;background:#fff;border:2px solid #fb923c;box-shadow:0 0 10px rgba(251,146,60,.95)}
.dof-top,.dof-bot{position:absolute;left:0;right:0;pointer-events:none}
.dof-top{top:0;height:280px;backdrop-filter:blur(6px);-webkit-mask-image:linear-gradient(#000,rgba(0,0,0,.55) 45%,transparent);mask-image:linear-gradient(#000,rgba(0,0,0,.55) 45%,transparent)}
.dof-bot{bottom:0;height:220px;backdrop-filter:blur(5px);-webkit-mask-image:linear-gradient(to top,#000,rgba(0,0,0,.5) 40%,transparent);mask-image:linear-gradient(to top,#000,rgba(0,0,0,.5) 40%,transparent)}
.vig{position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse at 50% 50%,transparent 56%,rgba(8,10,14,.45) 100%)}
.sky{position:absolute;left:0;right:0;top:0;height:420px;background:linear-gradient(#cdd6dc,#8d9aa3 60%,rgba(141,154,163,0))}
.credit{position:absolute;right:22px;bottom:14px;font-size:13px;color:rgba(255,255,255,.72);letter-spacing:.02em}
`;

function doc(id, dur, css, body, script) {
  return `<!doctype html>
<html lang="en"><head><meta charset="utf-8"><style>${FONTS}${BASE_CSS}${css}</style>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script></head>
<body><div id="scene" data-composition-id="${id}" data-start="0" data-duration="${dur}" data-width="1920" data-height="1080">
${body}
</div>
<script>
${script}
</script></body></html>`;
}

// Camera helper shared by every map cut: a proxy {fx, fy, pitch, s} tweened by GSAP,
// applied to the plane, with pins counter-rotated and counter-scaled so they stand upright.
const CAM_JS = `
const plane = document.querySelector('.plane');
const pins = Array.from(document.querySelectorAll('.pin-in'));
const cam = CAM0;
function applyCam(){
  plane.style.transformOrigin = cam.fx + 'px ' + cam.fy + 'px';
  plane.style.transform = 'translate3d(' + (960 - cam.fx) + 'px,' + (540 - cam.fy) + 'px,0) rotateX(' + cam.pitch + 'deg) scale(' + cam.s + ')';
  for (const p of pins) p.style.transform = 'translateX(-50%) rotateX(' + (-cam.pitch) + 'deg) scale(' + (1 / cam.s) + ')';
}
applyCam();
const tl = gsap.timeline({ paused: true, onUpdate: applyCam });
`;

function pinHtml(id, [x, y], label, cls = "") {
  return `<div class="pin" style="left:${x}px;top:${y}px"><div class="pin-in"><div class="pop" id="${id}"><div class="pill ${cls}">${label}</div><div class="stem"></div><div class="dot"></div></div></div></div>`;
}

const STRAIT = [-5.6, 35.97];
const OLIVEROS = [-5.565, 36.006]; // Punta de Oliveros, Spain
const CIRES = [-5.476, 35.912]; // Point Cires, Morocco

// ---------- Cut 1: Mode A, tilted satellite with shallow depth of field (3.8 s) ----------
{
  const bbox = [-16.5, 27.5, 9, 49.5];
  const g = grid(bbox, 7);
  const [sx, sy] = project(g, ...STRAIT);
  const f0 = project(g, -3.2, 37.4), f1 = project(g, -4.2, 36.0);
  const body = `<div class="sky"></div><div class="cam"><div class="plane" style="width:${g.width}px;height:${g.height}px">
${tilesHtml(g, IMAGERY)}
${seaSvg(g, await shapesSvg(g, bbox, ["Spain", "Portugal", "Morocco", "Algeria", "France"], 10), "#0a2033", 0.8)}
<div class="ringd" id="ring" style="left:${sx - 70}px;top:${sy - 70}px"></div>
${pinHtml("pEurope", project(g, -3.7, 40.2), "Europe", "")}
${pinHtml("pAfrica", project(g, -5.0, 34.4), "Africa", "")}
</div></div><div class="dof-top"></div><div class="dof-bot"></div><div class="vig"></div>${SAT_CREDIT}`;
  const css = `.tiles img{filter:saturate(.92) brightness(.94)}.ringd{position:absolute;width:140px;height:140px;border-radius:50%;border:6px solid #fffbeb;box-shadow:0 0 14px #f97316,inset 0 0 10px #f97316}`;
  const js = CAM_JS.replace("CAM0", `{fx:${f0[0]},fy:${f0[1]},pitch:32,s:1.12}`) + `
tl.to(cam,{fx:${f1[0]},fy:${f1[1]},pitch:40,s:1.3,duration:3.8,ease:'power1.inOut'},0);
tl.fromTo('#pEurope',{autoAlpha:0,y:14},{autoAlpha:1,y:0,duration:0.4,ease:'power2.out'},1.0);
tl.fromTo('#pAfrica',{autoAlpha:0,y:14},{autoAlpha:1,y:0,duration:0.4,ease:'power2.out'},1.5);
tl.fromTo('#ring',{autoAlpha:0,scale:2.2},{autoAlpha:1,scale:1,duration:0.5,ease:'power3.out'},2.4);
tl.to('#ring',{scale:1.18,duration:0.45,yoyo:true,repeat:1,ease:'sine.inOut'},2.9);
window.__timelines['cut1'] = tl;`;
  fs.writeFileSync(`${OUT}/cut1-satellite-tilt.html`, doc("cut1", 3.8, css, body, js));
}

// ---------- Cut 2: Mode B, printed-atlas paper map with hillshade (4.5 s) ----------
{
  const bbox = [-10.5, 33, -0.5, 39.2];
  const g = grid(bbox, 8);
  const land = await shapesSvg(g, bbox, ["Spain", "Morocco", "Portugal", "Algeria"]);
  const [ox, oy] = project(g, ...OLIVEROS), [cx, cy] = project(g, ...CIRES);
  const [mx, my] = [(ox + cx) / 2, (oy + cy) / 2];
  const f0 = project(g, -5.4, 36.4), f1 = project(g, -5.52, 35.98);
  const relief = tilesHtml(g, DEFAULT_RELIEF).replace('grid-template-columns', 'clip-path:url(#landclip);mix-blend-mode:multiply;opacity:.55;filter:brightness(1.3) contrast(1.6);grid-template-columns');
  const lbl = (id, p, text, rot) => `<div class="pin" style="left:${p[0]}px;top:${p[1]}px"><div class="pin-in"><div class="pop" id="${id}"><div class="strip" style="transform:rotate(${rot}deg)">${text}</div></div></div></div>`;
  const body = `<div class="cam"><div class="plane" style="width:${g.width}px;height:${g.height}px;background:#d9e3eb">
<svg class="ov" width="${g.width}" height="${g.height}">
<defs><g id="landShapes">${land.replace(/data-name="(\w+)"/g, 'id="c$1"')}</g><clipPath id="landclip">${["Spain", "Morocco", "Portugal", "Algeria"].map((n) => `<use href="#c${n}"/>`).join("")}</clipPath></defs>
<use href="#landShapes" fill="#f2efe7" stroke="#b9b2a2" stroke-width="1.2"/>
<use id="spainFill" href="#cSpain" fill="#c96c4c"/>
<use id="moroccoFill" href="#cMorocco" fill="#91ad61"/>
</svg>
${relief}
<svg class="ov" width="${g.width}" height="${g.height}"><line id="dim" x1="${ox}" y1="${oy}" x2="${cx}" y2="${cy}" stroke="#14161a" stroke-width="3" stroke-dasharray="1" />
<circle cx="${ox}" cy="${oy}" r="5" fill="#14161a" class="dimEnd"/><circle cx="${cx}" cy="${cy}" r="5" fill="#14161a" class="dimEnd"/>
</svg>
${lbl("lStrait", project(g, -5.3, 36.32), "Strait of Gibraltar", -4)}
${lbl("lSpain", project(g, -5.25, 36.42), "Spain", -3)}
${lbl("lMorocco", project(g, -5.8, 35.35), "Morocco", -3)}
<div class="pin" style="left:${mx + 51}px;top:${my - 10}px"><div class="pin-in"><div class="pop" id="lKm"><div class="pill amber">14 km</div></div></div></div>
</div></div><div class="vig" style="opacity:.25"></div><div class="credit" style="color:rgba(20,22,26,.6)">${SOURCES[DEFAULT_RELIEF].credit}. Borders: Natural Earth</div>`;
  const css = `.strip{background:#111;color:#fff;font-weight:900;font-size:40px;letter-spacing:.06em;text-transform:uppercase;padding:4px 18px 6px;white-space:nowrap}`;
  const js = CAM_JS.replace("CAM0", `{fx:${f0[0]},fy:${f0[1]},pitch:0,s:1.0}`) + `
tl.to(cam,{fx:${f1[0]},fy:${f1[1]},s:2.3,duration:4.5,ease:'power2.inOut'},0);
tl.fromTo('#spainFill',{opacity:0},{opacity:0.9,duration:0.4},3.3);
tl.fromTo('#moroccoFill',{opacity:0},{opacity:0.9,duration:0.4},3.85);
tl.fromTo('#lStrait',{autoAlpha:0,y:10},{autoAlpha:1,y:0,duration:0.35},0.4);
tl.to('#lStrait',{autoAlpha:0,duration:0.3},1.7);
tl.fromTo('#dim',{strokeDasharray:'0 400'},{strokeDasharray:'400 0',duration:0.6,ease:'power2.out'},1.7);
tl.fromTo('.dimEnd',{opacity:0},{opacity:1,duration:0.2},1.7);
tl.fromTo('#lKm',{autoAlpha:0,scale:0.8},{autoAlpha:1,scale:1,duration:0.35,ease:'back.out(2)'},1.85);
tl.fromTo('#lSpain',{autoAlpha:0,y:10},{autoAlpha:1,y:0,duration:0.3},3.3);
tl.fromTo('#lMorocco',{autoAlpha:0,y:10},{autoAlpha:1,y:0,duration:0.3},3.85);
window.__timelines['cut2'] = tl;`;
  fs.writeFileSync(`${OUT}/cut2-paper-atlas.html`, doc("cut2", 4.5, css, body, js));
}

// ---------- Cut 3: Mode A close-up, ships moving through the strait (4.6 s) ----------
{
  const bbox = [-9.4, 34.4, -1.9, 37.9];
  const g = grid(bbox, 9);
  const laneE = [[-7.4, 35.72], [-6.2, 35.86], [-5.6, 35.935], [-5.1, 35.975], [-3.9, 36.05]].map((p) => project(g, ...p));
  const laneW = [[-3.9, 36.17], [-5.1, 36.03], [-5.6, 35.99], [-6.2, 35.985], [-7.4, 36.2]].map((p) => project(g, ...p));
  const ships = [];
  for (let i = 0; i < 8; i++) ships.push({ lane: "E", p0: i / 8 - 0.04 });
  for (let i = 0; i < 8; i++) ships.push({ lane: "W", p0: i / 8 + 0.03 });
  const f0 = project(g, -5.85, 36.05), f1 = project(g, -5.55, 35.97);
  const body = `<div class="sky"></div><div class="cam"><div class="plane" style="width:${g.width}px;height:${g.height}px">
${tilesHtml(g, IMAGERY)}
${seaSvg(g, await shapesSvg(g, bbox, ["Spain", "Portugal", "Morocco"], 6), "#0a2033", 0.7)}
<svg class="ov" width="${g.width}" height="${g.height}">
<polyline points="${laneE.map((p) => p.join(",")).join(" ")}" fill="none" stroke="#fff" stroke-opacity=".28" stroke-width="3" stroke-dasharray="10 12"/>
<polyline points="${laneW.map((p) => p.join(",")).join(" ")}" fill="none" stroke="#fff" stroke-opacity=".28" stroke-width="3" stroke-dasharray="10 12"/>
</svg>
${ships.map((sh, i) => `<div class="ship" id="s${i}"></div>`).join("")}
</div></div><div class="dof-top"></div><div class="dof-bot"></div><div class="vig"></div>
<div id="stat"><span class="kbig">300</span><span class="ksub">ships a day</span></div>
${SAT_CREDIT}`;
  const css = `.tiles img{filter:saturate(.92) brightness(.94)}
.ship{position:absolute;left:0;top:0;width:14px;height:14px;margin:-7px 0 0 -7px;border-radius:50%;background:#fff;box-shadow:0 0 10px 3px rgba(255,251,235,.85)}
#stat{position:absolute;left:0;right:0;top:70px;display:flex;justify-content:center;align-items:baseline;gap:20px;white-space:nowrap}
.kbig{background:#f6f2e8;color:#b52b27;font-weight:900;font-size:110px;line-height:1;padding:6px 22px 10px;border-radius:3px;box-shadow:0 14px 36px rgba(0,0,0,.38)}
.ksub{background:#111;color:#fff;font-weight:700;font-size:44px;padding:6px 16px;text-transform:uppercase;letter-spacing:.04em}`;
  const js = CAM_JS.replace("CAM0", `{fx:${f0[0]},fy:${f0[1]},pitch:34,s:1.05}`) + `
const lanes = { E: ${JSON.stringify(laneE)}, W: ${JSON.stringify(laneW)} };
function along(pts, u) {
  const segs = []; let total = 0;
  for (let i = 1; i < pts.length; i++) { const l = Math.hypot(pts[i][0] - pts[i-1][0], pts[i][1] - pts[i-1][1]); segs.push(l); total += l; }
  let d = ((u % 1) + 1) % 1 * total;
  for (let i = 0; i < segs.length; i++) { if (d <= segs[i]) { const k = d / segs[i]; return [pts[i][0] + (pts[i+1][0] - pts[i][0]) * k, pts[i][1] + (pts[i+1][1] - pts[i][1]) * k]; } d -= segs[i]; }
  return pts[pts.length - 1];
}
const ships = ${JSON.stringify(ships)};
const flow = { u: 0 };
function placeShips() {
  ships.forEach((sh, i) => { const [x, y] = along(lanes[sh.lane], sh.p0 + flow.u); const el = document.getElementById('s' + i); el.style.transform = 'translate(' + x + 'px,' + y + 'px)'; });
}
tl.eventCallback('onUpdate', () => { applyCam(); placeShips(); });
placeShips();
tl.to(flow,{u:0.16,duration:4.6,ease:'none'},0);
tl.to(cam,{fx:${f1[0]},fy:${f1[1]},pitch:42,s:1.3,duration:4.6,ease:'power1.inOut'},0);
tl.fromTo('.kbig',{autoAlpha:0,scale:0.86},{autoAlpha:1,scale:1,duration:0.35,ease:'back.out(2)'},0.85);
tl.fromTo('.ksub',{autoAlpha:0,x:-20},{autoAlpha:1,x:0,duration:0.3},1.2);
tl.to('#stat',{autoAlpha:0,duration:0.3},2.7);
window.__timelines['cut3'] = tl;`;
  fs.writeFileSync(`${OUT}/cut3-ships-strait.html`, doc("cut3", 4.6, css, body, js));
}

// ---------- Cut 4: Mode C, archival photo split with word-by-word highlights (4.0 s) ----------
{
  const bbox = [-12, 30, 6, 42];
  const g = grid(bbox, 6);
  const f = project(g, -4, 36.5);
  const words = [["The", 0.26], ["Mediterranean", 0.58], ["loses", 1.08], ["more water", 1.34, "box"], ["to", 1.84], ["the sun", 1.96, "box"], ["than", 2.36], ["its", 2.52], ["rivers", 2.74], ["can", 2.98], ["replace.", 3.3, "dark"]];
  const wordHtml = words.map(([w, t, k], i) => `<span class="${k === "box" ? "kbox" : k === "dark" ? "kbox dark" : "kw"}" id="w${i}">${w}</span>`).join(" ");
  const body = `<div class="cam"><div class="plane" style="width:${g.width}px;height:${g.height}px">${tilesHtml(g, IMAGERY)}</div></div>
<div class="wash"></div><div class="vig"></div>
<div class="split"><div class="frame"><img id="photo" src="${PHOTO}" alt=""><div class="cap">Strait of Gibraltar from the ISS, 2015. NASA</div></div>
<div class="copy">${wordHtml}</div></div>
${SAT_CREDIT}`;
  const css = `.tiles img{filter:grayscale(.6) brightness(.8)}
.wash{position:absolute;inset:0;background:rgba(145,42,36,.82)}
.split{position:absolute;inset:0;display:flex;align-items:center;padding:0 88px;gap:64px}
.frame{flex:0 0 900px;height:600px;border:6px solid #f4f1ea;box-shadow:0 28px 72px rgba(0,0,0,.58);overflow:hidden;position:relative;background:#0e1116}
.frame img{width:100%;height:100%;object-fit:cover;display:block}
.cap{position:absolute;left:18px;bottom:18px;background:rgba(16,18,22,.86);color:#f4f1ea;font-size:16px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;padding:6px 14px;border-left:4px solid #f5d142}
.copy{flex:1;font-size:66px;font-weight:700;line-height:1.2;letter-spacing:-.02em;color:#f9f6f0}
.kw{display:inline-block;opacity:0}
.kbox{display:inline-block;background:#f6f2e8;color:#b52b27;padding:0 14px 4px;border-radius:2px;box-shadow:0 6px 18px rgba(0,0,0,.28);opacity:0}
.kbox.dark{color:#161b24}`;
  const js = CAM_JS.replace("CAM0", `{fx:${f[0]},fy:${f[1]},pitch:0,s:1.6}`) + `
tl.to(cam,{s:1.75,duration:4,ease:'none'},0);
tl.fromTo('#photo',{scale:1.02},{scale:1.11,duration:4,ease:'none'},0);
${words.map(([w, t], i) => `tl.fromTo('#w${i}',{opacity:0,y:10},{opacity:1,y:0,duration:0.18,ease:'power2.out'},${t});`).join("\n")}
window.__timelines['cut4'] = tl;`;
  fs.writeFileSync(`${OUT}/cut4-photo-split.html`, doc("cut4", 4.0, css, body, js));
}

// ---------- Cut 5: Mode D, monochrome relief with a fine glowing route (2.6 s) ----------
{
  const bbox = [-19.5, 29, 10, 52];
  const g = grid(bbox, 6);
  const land = await shapesSvg(g, bbox, ["Spain", "Morocco", "Algeria"], 5);
  const [sx, sy] = project(g, ...STRAIT);
  const route = [[-11, 36.4], [-7.5, 36.0], STRAIT, [-3.5, 36.2], [0.5, 37.3], [4.5, 38.6]].map((p) => project(g, ...p));
  const d = "M" + route.map((p) => p.join(",")).join("L");
  const f0 = project(g, -4.5, 37.6), f1 = project(g, -3.4, 37.2);
  const body = `<div class="sky" style="background:linear-gradient(#59626a,#2a3036 60%,rgba(42,48,54,0))"></div><div class="cam"><div class="plane" style="width:${g.width}px;height:${g.height}px">
${tilesHtml(g, IMAGERY)}
<svg class="ov" width="${g.width}" height="${g.height}">
<defs><linearGradient id="fadeN" gradientUnits="userSpaceOnUse" x1="0" y1="${sy - 420}" x2="0" y2="${sy - 280}"><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#fff"/></linearGradient><mask id="seaMask"><rect x="${sx + 12}" y="0" width="${g.width}" height="${g.height}" fill="url(#fadeN)"/><g fill="#000">${land.replace(/class="land" data-name="\w+" /g, "")}</g></mask></defs>
<rect id="salt" x="0" y="0" width="${g.width}" height="${g.height}" fill="#f1ece0" mask="url(#seaMask)"/>
<path id="routeGlow" d="${d}" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
<path id="route" d="${d}" fill="none" stroke="#fff" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>
<rect id="bar" x="${sx - 9}" y="${sy - 34}" width="18" height="68" fill="#c53636"/>
</svg>
${pinHtml("pAtl", project(g, -10.5, 36.4), "Atlantic", "blue")}
</div></div><div class="vig"></div>
<div class="head">Close the gap</div>${SAT_CREDIT}`;
  const css = `.tiles img{filter:grayscale(.92) contrast(1.28) brightness(.74)}
.head{position:absolute;left:0;right:0;top:64px;text-align:center;font-family:"VoxSerif",Georgia,serif;font-style:italic;font-weight:600;font-size:72px;color:#f4f1ea;white-space:nowrap}`;
  const js = CAM_JS.replace("CAM0", `{fx:${f0[0]},fy:${f0[1]},pitch:38,s:1.65}`) + `
const len = document.getElementById('route').getTotalLength();
gsap.set(['#route','#routeGlow'],{strokeDasharray:len});
tl.to(cam,{fx:${f1[0]},fy:${f1[1]},pitch:44,s:1.85,duration:2.6,ease:'power1.inOut'},0);
tl.fromTo(['#route','#routeGlow'],{strokeDashoffset:len},{strokeDashoffset:0,duration:0.8,ease:'none'},0);
tl.fromTo('#pAtl',{autoAlpha:0,y:12},{autoAlpha:1,y:0,duration:0.3},0.05);
tl.fromTo('.head',{autoAlpha:0,y:-10},{autoAlpha:1,y:0,duration:0.3},0.1);
tl.fromTo('#bar',{opacity:0},{opacity:1,duration:0.15},0.75);
tl.to(['#route','#routeGlow'],{opacity:0.15,duration:0.4},0.95);
tl.fromTo('#salt',{opacity:0},{opacity:0.9,duration:0.8,ease:'power1.in'},1.6);
window.__timelines['cut5'] = tl;`;
  fs.writeFileSync(`${OUT}/cut5-mono-route.html`, doc("cut5", 2.6, css, body, js));
}

// ---------- Cut 6: Mode E, massive climax typography (5.5 s) ----------
{
  const bbox = [-12, 26, 40, 50];
  const g = grid(bbox, 6);
  const c = project(g, 15, 36.5);
  const f0 = project(g, 10, 38.5), f1 = project(g, 15, 37.5);
  const body = `<div class="sky" style="background:linear-gradient(#3a1714,#1e0d0b 60%,rgba(30,13,11,0))"></div><div class="cam"><div class="plane" style="width:${g.width}px;height:${g.height}px">
${tilesHtml(g, IMAGERY)}
<div id="ringE" style="position:absolute;left:${c[0] - 750}px;top:${c[1] - 280}px;width:1500px;height:560px;border-radius:50%;border:6px dashed #fff"></div>
</div></div>
<div class="wash"></div><div class="vig"></div>
<div class="climax"><div class="big" id="big">6 million</div><div class="sub" id="sub">years ago</div>
<div class="tags"><span class="tag" id="t1">The Messinian salinity crisis</span><span class="tag red" id="t2">a desert of salt.</span></div></div>
${SAT_CREDIT}`;
  const css = `.tiles img{filter:grayscale(.5) contrast(1.15) brightness(.85)}
.wash{position:absolute;inset:0;background:rgba(145,42,36,.62);mix-blend-mode:multiply}
.climax{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.big{font-weight:900;font-size:230px;line-height:.92;letter-spacing:-.045em;color:#fff;text-shadow:0 10px 40px rgba(0,0,0,.45);white-space:nowrap}
.sub{font-weight:900;font-size:96px;color:#fff;letter-spacing:-.02em;margin-top:6px;text-shadow:0 8px 30px rgba(0,0,0,.45)}
.tags{display:flex;gap:22px;margin-top:40px}
.tag{background:#111;color:#fff;font-weight:700;font-size:38px;padding:8px 20px;white-space:nowrap;letter-spacing:.01em}
.tag.red{background:#f6f2e8;color:#b52b27;font-weight:900}`;
  const js = CAM_JS.replace("CAM0", `{fx:${f0[0]},fy:${f0[1]},pitch:30,s:0.95}`) + `
tl.to(cam,{fx:${f1[0]},fy:${f1[1]},pitch:42,s:1.1,duration:5.5,ease:'power1.out'},0);
tl.fromTo('#ringE',{opacity:0,scale:1.25},{opacity:1,scale:1,duration:0.6,ease:'power3.out'},0.2);
tl.to('#ringE',{scale:1.05,duration:0.5,yoyo:true,repeat:5,ease:'sine.inOut'},0.8);
tl.fromTo('#big',{autoAlpha:0,scale:1.12},{autoAlpha:1,scale:1,duration:0.45,ease:'power3.out'},1.5);
tl.fromTo('#sub',{autoAlpha:0,y:16},{autoAlpha:1,y:0,duration:0.35},1.9);
tl.fromTo('#t1',{autoAlpha:0,y:12},{autoAlpha:1,y:0,duration:0.3},2.6);
tl.fromTo('#t2',{autoAlpha:0,scale:0.85},{autoAlpha:1,scale:1,duration:0.35,ease:'back.out(2)'},3.75);
window.__timelines['cut6'] = tl;`;
  fs.writeFileSync(`${OUT}/cut6-climax.html`, doc("cut6", 5.5, css, body, js));
}
console.log(fs.readdirSync(OUT).map((f) => f + " " + fs.statSync(`${OUT}/${f}`).size).join("\n"));
