// Subclip adapter for Deser's anime anatomy engine. Written by Subclip, not by Deser.
// It lets scripts/anatomy.js and scripts/film.js run inside one Subclip HyperFrames
// layer, with no Node, Chrome install or FFmpeg. See ../SUBCLIP.md for the full steps.
//
// The layer (subclip/layer-shell.html) has three <script> blocks, in this order:
//   1. scripts/anatomy.js, pasted unchanged
//   2. scripts/film.js, pasted unchanged
//   3. PART A, the first plan piece, PART B, the second plan piece, PART C
// The plan code is two pieces of scripts/render.mjs: from "const KEYS = {" to
// "const words = beats.flatMap(...)", then from "for (const b of beats) b.start" to
// the console.log line. PART B goes between the two pieces.
// The timing block in between needs Node and is replaced by Subclip word times.
//
// Layer variables (Subclip stores them as strings):
//   plan  : the episode JSON, for example examples/shoulders.json
//   words : JSON [[start, end], ...] in seconds, one pair per plan word, in order

// ===== PART A: put this first in script block 3 =====
const __V = window.__hfVariables || {};
const __film = (() => {
const plan = JSON.parse(__V.plan);
const o = {}, name = 'episode', mode = 'Subclip transcription';
let voiceTrack = null;
const __times = JSON.parse(__V.words);
// ... render.mjs: "const KEYS = {" through "const words = beats.flatMap(...)" ...

// ===== PART B: between the two render.mjs pieces =====
__times.forEach((w, i) => { if (words[i]) { words[i].start = w[0]; words[i].end = w[1]; } });
// ... render.mjs: "for (const b of beats) b.start = ..." through the console.log line.
// Replace the line "const end = Math.min(duration, +(o.limit || duration));" with:
// const end = duration;

// ===== PART C: end of script block 3 =====
return film;
})();
document.getElementById('scene').appendChild(canvas);
const __clock = { t: 0 };
const __tl = gsap.timeline({ paused: true });
__tl.to(__clock, { t: __film.duration, duration: __film.duration, ease: 'none', onUpdate: () => { if (window.__ready) window.paint(__clock.t, 1920); } });
window.__timelines = window.__timelines || {};
window.__timelines['scene'] = __tl;
window.setup(__film, null).then(() => { window.__ready = true; window.paint(__tl.time(), 1920); });
