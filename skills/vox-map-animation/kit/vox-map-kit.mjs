#!/usr/bin/env node
// Vox map animation kit: prepares static map markup for Subclip HyperFrames layers.
// HyperFrames layers cannot load map libraries or build DOM at run time, so this
// helper writes the tile grid and the country shapes as plain HTML/SVG once.
// Zero dependencies, Node 18 or newer. It only reads public map data; it never
// writes outside the --out file you give it.
//
//   node kit/vox-map-kit.mjs tiles  [--source s2cloudless-2016] --z 7 --bbox -14,28,12,46 [--out tiles.html]
//   node kit/vox-map-kit.mjs sea    --z 7 --bbox -14,28,12,46 [--names Spain,Morocco] [--color #0b2236] [--opacity 0.8] [--bleed 256] [--out sea.svg]
//   node kit/vox-map-kit.mjs sources
//   node kit/vox-map-kit.mjs shapes --z 7 --bbox -14,28,12,46 [--names Spain,Morocco] [--tol 3] [--out shapes.svg]
//   node kit/vox-map-kit.mjs point  --z 7 --bbox -14,28,12,46 -5.60 36.01
//
// Every command uses the same pixel space: Web Mercator at zoom z, with (0,0) at the
// top-left corner of the first tile that covers the bbox. Pins, routes and shapes
// placed with `point` and `shapes` sit exactly on the tiles from `tiles`.

import fs from "node:fs";

const TILE = 256;
const ATLAS_URL = "https://cdn.jsdelivr.net/npm/world-atlas@2.0.2/countries-50m.json";
// Open tile sources (default) and optional ones the user must license first.
// {z} {y} {x} are filled per tile. maxZoom is the deepest level the source serves.
export const SOURCES = {
  // Sentinel-2 cloudless 2016 by EOX, CC BY 4.0 (only the 2016 and 2017 layers are CC BY; later years are non-commercial).
  "s2cloudless-2016": { url: "https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless_3857/default/g/{z}/{y}/{x}.jpg", maxZoom: 14,
    credit: "Imagery: Sentinel-2 cloudless 2016 by EOX, CC BY 4.0 (contains modified Copernicus Sentinel data 2016)" },
  "s2cloudless-2017": { url: "https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless-2017_3857/default/g/{z}/{y}/{x}.jpg", maxZoom: 14,
    credit: "Imagery: Sentinel-2 cloudless 2017 by EOX, CC BY 4.0 (contains modified Copernicus Sentinel data 2017)" },
  // NASA GIBS, NASA Earthdata data use policy (no restrictions; credit NASA).
  "aster-relief": { url: "https://gibs.earthdata.nasa.gov/wmts/epsg3857/best/ASTER_GDEM_Greyscale_Shaded_Relief/default/GoogleMapsCompatible_Level12/{z}/{y}/{x}.jpg", maxZoom: 12,
    credit: "Relief: ASTER GDEM (METI and NASA) via NASA GIBS" },
  "bluemarble-relief": { url: "https://gibs.earthdata.nasa.gov/wmts/epsg3857/best/BlueMarble_ShadedRelief/default/GoogleMapsCompatible_Level8/{z}/{y}/{x}.jpeg", maxZoom: 8,
    credit: "Relief: NASA Blue Marble via NASA GIBS" },
  "bluemarble": { url: "https://gibs.earthdata.nasa.gov/wmts/epsg3857/best/BlueMarble_NextGeneration/default/GoogleMapsCompatible_Level8/{z}/{y}/{x}.jpeg", maxZoom: 8,
    credit: "Imagery: NASA Blue Marble via NASA GIBS" },
  // Optional, NOT open: Esri basemaps need an ArcGIS account and Esri's terms for commercial use. License them yourself.
  "esri-imagery": { url: "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}", maxZoom: 18, licensed: true,
    credit: "Imagery: Esri, Maxar, Earthstar Geographics" },
  "esri-relief": { url: "https://server.arcgisonline.com/ArcGIS/rest/services/World_Shaded_Relief/MapServer/tile/{z}/{y}/{x}", maxZoom: 13, licensed: true,
    credit: "Relief: Esri" },
};
export const DEFAULT_IMAGERY = "s2cloudless-2016";
export const DEFAULT_RELIEF = "aster-relief";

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

export function tilesHtml(g, source = DEFAULT_IMAGERY, cls = "tiles") {
  // One CSS grid of tile images, row by row. Style .tiles img {width:256px;height:256px;display:block}.
  const src = SOURCES[source];
  if (!src) throw new Error(`Unknown source ${source}. Use one of: ${Object.keys(SOURCES).join(", ")}`);
  if (g.z > src.maxZoom) throw new Error(`${source} stops at zoom ${src.maxZoom}`);
  if (src.licensed) console.error(`Note: ${source} is not openly licensed. Use it only with your own license.`);
  const n = 2 ** g.z, out = [];
  for (let r = 0; r < g.rows; r++) {
    for (let c = 0; c < g.cols; c++) {
      out.push(`<img alt="" src="${src.url.replace("{z}", g.z).replace("{y}", g.y0 + r).replace("{x}", (g.x0 + c) % n)}">`);
    }
  }
  return `<div class="${cls}" style="position:absolute;left:0;top:0;display:grid;grid-template-columns:repeat(${g.cols},256px)">\n${out.join("\n")}\n</div>`;
}

export function seaSvg(g, land, color = "#0b2236", opacity = 0.8, id = "sea", bleed = 0) {
  // A flat sea colour over the water only (land shapes cut out, edge softened). It hides the
  // seams between deep-water and coastal mosaics in open imagery and gives the dark Vox sea.
  // bleed: extra tiles you added left of and above the plane (in pixels), so they get sea too.
  const x = -bleed, y = -bleed, w = g.width + bleed, h = g.height + bleed;
  return `<svg class="ov" width="${g.width}" height="${g.height}" style="overflow:visible"><defs><filter id="${id}Blur" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="3"/></filter>` +
    `<mask id="${id}Mask" maskUnits="userSpaceOnUse" x="${x}" y="${y}" width="${w}" height="${h}"><rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#fff"/>` +
    `<g fill="#000" filter="url(#${id}Blur)">${land.replace(/ class="land" data-name="[^"]*"/g, "")}</g></mask></defs>` +
    `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${color}" opacity="${opacity}" mask="url(#${id}Mask)"/></svg>`;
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
        const m = 520; // keep a margin past the plane so bleed tiles and strokes stay covered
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
  if (cmd === "sources") {
    for (const [k, v] of Object.entries(SOURCES)) console.log(`${k}${v.licensed ? " (needs your own license)" : ""}: max zoom ${v.maxZoom}. ${v.credit}`);
    process.exit(0);
  }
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
    write(tilesHtml(g, a.source || DEFAULT_IMAGERY));
    console.error("On-screen credit: " + SOURCES[a.source || DEFAULT_IMAGERY].credit);
  } else if (cmd === "shapes") {
    write(await shapesSvg(g, bbox, a.names ? a.names.split(",") : null, Number(a.tol || 3)));
  } else if (cmd === "sea") {
    write(seaSvg(g, await shapesSvg(g, bbox, a.names ? a.names.split(",") : null, Number(a.tol || 4)), a.color || "#0b2236", Number(a.opacity || 0.8), "sea", Number(a.bleed || 0)));
  } else if (cmd === "point") {
    console.log(JSON.stringify(project(g, Number(a._[0]), Number(a._[1]))));
  } else {
    console.error("Commands: sources, tiles, shapes, sea, point");
    process.exit(1);
  }
}
