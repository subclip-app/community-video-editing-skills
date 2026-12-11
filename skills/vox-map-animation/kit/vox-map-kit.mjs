#!/usr/bin/env node
// Vox map animation kit: prepares static map markup for Subclip HyperFrames layers.
// HyperFrames layers cannot load map libraries or build DOM at run time, so this
// helper writes the tile grid and the country shapes as plain HTML/SVG once.
// Zero dependencies, Node 18 or newer. It only reads public map data; it never
// writes outside the --out file you give it.
//
//   node kit/vox-map-kit.mjs tiles  --service World_Imagery --z 7 --bbox -14,28,12,46 [--out tiles.html]
//   node kit/vox-map-kit.mjs shapes --z 7 --bbox -14,28,12,46 [--names Spain,Morocco] [--tol 3] [--out shapes.svg]
//   node kit/vox-map-kit.mjs point  --z 7 --bbox -14,28,12,46 -5.60 36.01
//
// Every command uses the same pixel space: Web Mercator at zoom z, with (0,0) at the
// top-left corner of the first tile that covers the bbox. Pins, routes and shapes
// placed with `point` and `shapes` sit exactly on the tiles from `tiles`.

import fs from "node:fs";

const TILE = 256;
const ATLAS_URL = "https://cdn.jsdelivr.net/npm/world-atlas@2.0.2/countries-50m.json";
const SERVICES = new Set(["World_Imagery", "World_Shaded_Relief", "World_Physical_Map", "World_Terrain_Base"]);

export function lonLatToWorld(lon, lat, z) {
  const n = 2 ** z;
  const latR = (Math.max(-85.05, Math.min(85.05, lat)) * Math.PI) / 180;
  const x = ((lon + 180) / 360) * n * TILE;
  const y = ((1 - Math.log(Math.tan(latR) + 1 / Math.cos(latR)) / Math.PI) / 2) * n * TILE;
  return [x, y];
}

export function grid(bbox, z) {
  const [lonMin, latMin, lonMax, latMax] = bbox;
  const [wx0, wy0] = lonLatToWorld(lonMin, latMax, z);
  const [wx1, wy1] = lonLatToWorld(lonMax, latMin, z);
  const x0 = Math.floor(wx0 / TILE), y0 = Math.floor(wy0 / TILE);
  const x1 = Math.floor(wx1 / TILE), y1 = Math.floor(wy1 / TILE);
  return { z, x0, y0, cols: x1 - x0 + 1, rows: y1 - y0 + 1, width: (x1 - x0 + 1) * TILE, height: (y1 - y0 + 1) * TILE };
}

export function project(g, lon, lat) {
  const [x, y] = lonLatToWorld(lon, lat, g.z);
  return [+(x - g.x0 * TILE).toFixed(1), +(y - g.y0 * TILE).toFixed(1)];
}

export function tilesHtml(g, service, cls = "tiles") {
  // One CSS grid of tile images, row by row. Style .tiles img {width:256px;height:256px;display:block}.
  if (!SERVICES.has(service)) throw new Error(`Unknown service ${service}`);
  const n = 2 ** g.z, out = [];
  for (let r = 0; r < g.rows; r++) {
    for (let c = 0; c < g.cols; c++) {
      out.push(`<img alt="" src="https://server.arcgisonline.com/ArcGIS/rest/services/${service}/MapServer/tile/${g.z}/${g.y0 + r}/${(g.x0 + c) % n}">`);
    }
  }
  return `<div class="${cls}" style="position:absolute;left:0;top:0;display:grid;grid-template-columns:repeat(${g.cols},256px)">\n${out.join("\n")}\n</div>`;
}

function decodeArcs(topo) {
  const [sx, sy] = topo.transform.scale, [tx, ty] = topo.transform.translate;
  return topo.arcs.map((arc) => {
    let x = 0, y = 0;
    return arc.map(([dx, dy]) => { x += dx; y += dy; return [x * sx + tx, y * sy + ty]; });
  });
}

function ringCoords(arcs, idxs) {
  const pts = [];
  for (const i of idxs) {
    const a = i >= 0 ? arcs[i] : arcs[~i].slice().reverse();
    pts.push(...(pts.length ? a.slice(1) : a));
  }
  return pts;
}

function simplify(pts, tol) {
  // Drop points closer than tol pixels to the last kept point (keeps the shape, cuts the bytes).
  const out = [pts[0]];
  for (let i = 1; i < pts.length; i++) {
    const [x, y] = pts[i], [px, py] = out[out.length - 1];
    if (Math.abs(x - px) + Math.abs(y - py) >= tol || i === pts.length - 1) out.push(pts[i]);
  }
  return out;
}

function clipRect(pts, x0, y0, x1, y1) {
  // Sutherland-Hodgman clip of one closed ring to a rectangle, so far-away coast costs no bytes.
  const edges = [
    [(p) => p[0] >= x0, (a, b) => [x0, a[1] + ((b[1] - a[1]) * (x0 - a[0])) / (b[0] - a[0])]],
    [(p) => p[0] <= x1, (a, b) => [x1, a[1] + ((b[1] - a[1]) * (x1 - a[0])) / (b[0] - a[0])]],
    [(p) => p[1] >= y0, (a, b) => [a[0] + ((b[0] - a[0]) * (y0 - a[1])) / (b[1] - a[1]), y0]],
    [(p) => p[1] <= y1, (a, b) => [a[0] + ((b[0] - a[0]) * (y1 - a[1])) / (b[1] - a[1]), y1]],
  ];
  let out = pts;
  for (const [inside, cut] of edges) {
    const input = out;
    out = [];
    for (let i = 0; i < input.length; i++) {
      const cur = input[i], prev = input[(i + input.length - 1) % input.length];
      if (inside(cur)) {
        if (!inside(prev)) out.push(cut(prev, cur));
        out.push(cur);
      } else if (inside(prev)) out.push(cut(prev, cur));
    }
    if (!out.length) break;
  }
  return out;
}

export async function shapesSvg(g, bbox, names, tol = 3) {
  const res = await fetch(ATLAS_URL);
  if (!res.ok) throw new Error(`Could not load ${ATLAS_URL}: ${res.status}`);
  const topo = await res.json();
  const arcs = decodeArcs(topo);
  const [lonMin, latMin, lonMax, latMax] = bbox;
  const pad = 2;
  const out = [];
  for (const geom of topo.objects.countries.geometries) {
    const name = geom.properties?.name || "";
    if (names && !names.includes(name)) continue;
    const polys = geom.type === "Polygon" ? [geom.arcs] : geom.type === "MultiPolygon" ? geom.arcs : [];
    let d = "";
    for (const poly of polys) {
      for (const ring of poly) {
        const pts = ringCoords(arcs, ring);
        if (!pts.some(([lo, la]) => lo > lonMin - pad && lo < lonMax + pad && la > latMin - pad && la < latMax + pad)) continue;
        const m = 64; // keep a margin so strokes at the edge stay hidden
        const clipped = clipRect(pts.map(([lo, la]) => project(g, lo, la)), -m, -m, g.width + m, g.height + m);
        if (clipped.length < 3) continue;
        const px = simplify(clipped.map((p) => p.map(Math.round)), tol);
        if (px.length < 3) continue;
        d += "M" + px.map((p) => p.join(" ")).join("L") + "Z";
      }
    }
    if (d) out.push(`<path class="land" data-name="${name.replace(/"/g, "")}" d="${d}"/>`);
  }
  return out.join("\n");
}

function args(argv) {
  const o = { _: [] };
  for (let i = 0; i < argv.length; i++) {
    if (argv[i].startsWith("--")) o[argv[i].slice(2)] = argv[++i];
    else o._.push(argv[i]);
  }
  return o;
}

if (process.argv[1] && import.meta.url.endsWith(process.argv[1].split("/").pop())) {
  const [cmd, ...rest] = process.argv.slice(2);
  const a = args(rest);
  const bbox = (a.bbox || "").split(",").map(Number);
  const z = Number(a.z || 7);
  if (bbox.length !== 4 || bbox.some(Number.isNaN)) {
    console.error("Give --bbox lonMin,latMin,lonMax,latMax");
    process.exit(1);
  }
  const g = grid(bbox, z);
  const write = (text) => (a.out ? fs.writeFileSync(a.out, text) : process.stdout.write(text + "\n"));
  if (cmd === "tiles") {
    console.error(JSON.stringify(g));
    write(tilesHtml(g, a.service || "World_Imagery"));
  } else if (cmd === "shapes") {
    write(await shapesSvg(g, bbox, a.names ? a.names.split(",") : null, Number(a.tol || 3)));
  } else if (cmd === "point") {
    console.log(JSON.stringify(project(g, Number(a._[0]), Number(a._[1]))));
  } else {
    console.error("Commands: tiles, shapes, point");
    process.exit(1);
  }
}
