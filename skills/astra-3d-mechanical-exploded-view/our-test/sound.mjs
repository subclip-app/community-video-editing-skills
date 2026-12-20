// Sound for our mechanical watch exploded-view test, made in code: escapement ticks on every beat while the train runs,
// a glass ring as the crystal lifts, screw clicks with real turns, air as the layers part and the camera moves,
// the wheels re-engaging, seating taps on reassembly and a low studio tone. 48 kHz stereo, 14 s.
import { writeFileSync } from 'node:fs';
const SR = 48000, DUR = 14, N = SR * DUR;
const L = new Float32Array(N), R = new Float32Array(N);
let s = 4242; const rnd = () => ((s = (s * 16807) % 2147483647) / 2147483647) * 2 - 1;
const env = (t, a, b, fi = .3, fo = .3) => t < a || t > b ? 0 : Math.min(1, (t - a) / fi, (b - t) / fo);
const lp = k => { let y = 0; return x => (y += k * (x - y)); };
const add = (i, x, pan = .5) => { if (i >= 0 && i < N) { L[i] += x * (1 - pan) * 1.4; R[i] += x * pan * 1.4; } };
// a short metallic event: a noise click plus a few decaying partials
function hit(t0, f, a, dec = .03, pan = .5, noise = .5) {
  const i0 = Math.round(t0 * SR), hp = lp(.5);
  for (let j = 0; j < SR * dec * 6; j++) { const t = j / SR, e = Math.exp(-t / dec);
    const n = rnd(); const click = (n - hp(n)) * noise * Math.exp(-t / .002);
    const tone = Math.sin(2 * Math.PI * f * t) + .5 * Math.sin(2 * Math.PI * f * 2.41 * t) * Math.exp(-t / (dec * .5)) + .3 * Math.sin(2 * Math.PI * f * 3.93 * t) * Math.exp(-t / (dec * .3));
    add(i0 + j, a * (click + tone * e * .5), pan); }
}
// the same clock as scene.html: balance 1.5 Hz, the train stops from 2.0 to 6.4 s
const F = 1.5, P0 = 2.0, P1 = 6.4;
for (let k = 0; k < 60; k++) { const tau = (k + .5) / (2 * F) + .03; const t = tau < P0 ? tau : tau + (P1 - P0); if (t > DUR - .05) break;
  hit(t, 3400 + (k % 2) * 380, .22, .012, k % 2 ? .62 : .38, .9);          // tick: pallet on escape tooth
  hit(t + .012, 1900, .07, .02, .5, .2); }                                   // case answer
// glass ring as the crystal lifts, and again as it seats
for (const [t0, a] of [[.6, .07], [13.55, .06]]) for (const f of [2093, 2637, 3136]) hit(t0, f, a, .45, .5, .05);
// screws: a click every quarter turn, three turns each, while they back out (1.4 to 3.2 s) and drive in (11.3 to 12.9 s)
const screws = [[1.4, 3.0, .3], [1.45, 3.05, .7], [1.5, 3.1, .45], [1.55, 3.15, .6], [1.5, 3.1, .25], [1.6, 3.2, .75]];
for (const [a, b, pan] of screws) for (let q = 0; q < 12; q++) { const u = q / 12; const ease = u * u * (3 - 2 * u);
  hit(a + (b - a) * .7 * ease, 5200 + rnd() * 600, .035, .006, pan, 1); hit(11.3 + (b - a) * .7 * ease + (a - 1.4), 5000 + rnd() * 600, .03, .006, pan, 1); }
// re-engagement as the wheels seat on the plate (5.2 to 6.4 s), then the train starts
[5.95, 6.05, 6.12, 6.2, 6.28, 6.36].forEach((t, k) => hit(t, 900 + k * 140, .12, .05, .3 + k * .08, .4));
// reassembly: bridges, plate, dial, hands, case, bezel, crystal seat in order
[12.7, 12.75, 12.8, 12.9, 13.1, 13.2, 13.25, 13.3, 13.4, 13.5, 13.6].forEach((t, k) => hit(t, 700 + k * 90, .14, .06, .35 + (k % 3) * .15, .35));
// air: layers parting, camera moves (whoosh shaped by the camera's speed peaks)
const wa = lp(.05), wb = lp(.012), room = lp(.004), roomHp = lp(.0006);
const whooshes = [[1.3, .9], [2.6, .8], [4.9, .9], [7.2, .7], [8.6, .5], [9.7, .6], [12.0, .9]];
for (let i = 0; i < N; i++) {
  const t = i / SR, n = rnd(); let v = 0;
  for (const [c, a] of whooshes) { const d = t - c; if (d > -.8 && d < .8) v += (wa(n) - wb(n)) * 4.2 * a * Math.exp(-(d * d) / .09); }
  v += (room(n) - roomHp(n)) * 3.2;                                         // studio air
  // low tone: two soft sines that open up inside the movement
  const inside = env(t, 4.4, 11.6, 1.2, 1.0);
  v += (Math.sin(2 * Math.PI * 55 * t) * .5 + Math.sin(2 * Math.PI * 82.5 * t) * .3 + Math.sin(2 * Math.PI * 110 * t) * .12) * (.03 + .05 * inside) * env(t, 0, DUR, .4, .6);
  const pan = .5 + .15 * Math.sin(t * .8); add(i, v, pan);
}
let peak = 0; for (let i = 0; i < N; i++) peak = Math.max(peak, Math.abs(L[i]), Math.abs(R[i]));
const g = .89 / peak; const buf = Buffer.alloc(44 + N * 4);
buf.write('RIFF', 0); buf.writeUInt32LE(36 + N * 4, 4); buf.write('WAVEfmt ', 8); buf.writeUInt32LE(16, 16); buf.writeUInt16LE(1, 20); buf.writeUInt16LE(2, 22); buf.writeUInt32LE(SR, 24); buf.writeUInt32LE(SR * 4, 28); buf.writeUInt16LE(4, 32); buf.writeUInt16LE(16, 34); buf.write('data', 36); buf.writeUInt32LE(N * 4, 40);
for (let i = 0; i < N; i++) { buf.writeInt16LE(Math.round(L[i] * g * 32767), 44 + i * 4); buf.writeInt16LE(Math.round(R[i] * g * 32767), 46 + i * 4); }
writeFileSync(process.argv[2] ?? 'sound.wav', buf); console.log('wav written');
