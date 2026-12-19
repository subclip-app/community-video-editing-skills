// Sound for our cruise ship cutaway test, made in code: sea and wind, the facade moving, whooshes on camera moves,
// atrium chimes, dining clinks, a galley sizzle and the engine hall hum. 48 kHz stereo.
import { writeFileSync } from 'node:fs';
const SR = 48000, DUR = 24, N = SR * DUR;
const L = new Float32Array(N), R = new Float32Array(N);
let s = 1234; const rnd = () => ((s = (s * 16807) % 2147483647) / 2147483647) * 2 - 1;
const env = (t, a, b, fi = .3, fo = .3) => t < a || t > b ? 0 : Math.min(1, (t - a) / fi, (b - t) / fo);
const lp = k => { let y = 0; return x => (y += k * (x - y)); };
const seaA = lp(.012), seaB = lp(.08), wind = lp(.03), rum = lp(.003), wh = lp(.06), wh2 = lp(.02), siz = lp(.6), sizHp = lp(.25), mur = lp(.05), murHp = lp(.01);
const whooshes = [3.3, 8.0, 9.7, 11.3, 13.0, 15.0, 17.2, 20.6];
for (let i = 0; i < N; i++) {
  const t = i / SR, n = rnd();
  const outside = Math.max(env(t, 0, 8.4, .01, .8), env(t, 20.3, 24, .8, .3));
  const swell = .6 + .4 * Math.sin(t * 1.3) * Math.sin(t * .37 + 1);
  let v = (seaA(n) * 2.2 + (seaB(n) - seaA(n)) * .9 * swell) * (.25 + .75 * outside);   // sea, quieter inside
  v += wind(n) * .5 * outside;
  // facade: low rumble while it moves, a soft servo tone while it slides
  const move = Math.max(env(t, 3.4, 6.0, .3, .5), env(t, 20.5, 23.0, .3, .4));
  v += rum(n) * 14 * move + Math.sin(2 * Math.PI * (70 + 8 * Math.sin(t * 3)) * t) * .04 * move;
  for (const c of whooshes) { const d = t - c; if (d > -.5 && d < .7) { const e = Math.exp(-((d - .05) ** 2) / .05); v += (wh(n) - wh2(n) * .6) * 3.4 * e; } }
  // thunk as the facade closes
  { const d = t - 22.95; if (d > 0 && d < .6) v += Math.sin(2 * Math.PI * 55 * d) * Math.exp(-d * 9) * .5; }
  // atrium murmur, dining room murmur
  const room = env(t, 9.4, 13.0, .4, .5); v += (mur(n) - murHp(n)) * 1.1 * room;
  // galley sizzle
  const gal = env(t, 15.0, 17.3, .3, .4); v += (siz(n) - sizHp(n)) * .35 * gal * (.7 + .3 * Math.sin(t * 23));
  // engine hall: hum with harmonics and a rough low rumble
  const eng = env(t, 16.9, 20.8, .5, .7);
  v += (Math.sin(2 * Math.PI * 48 * t) * .5 + Math.sin(2 * Math.PI * 96 * t) * .3 + Math.sin(2 * Math.PI * 144 * t) * .15 + Math.sin(2 * Math.PI * 300 * t) * .03) * .18 * eng + rum(n) * 10 * eng;
  const pan = .5 + .12 * Math.sin(t * .6);
  L[i] += v * (1 - pan) * 1.4; R[i] += v * pan * 1.4;
}
const ping = (t0, f, a, dec = .5, pan = .5) => { for (let j = 0; j < SR * dec * 4; j++) { const i = Math.round(t0 * SR) + j; if (i >= N) break; const x = a * Math.exp(-j / (SR * dec)) * (Math.sin(2 * Math.PI * f * j / SR) + .3 * Math.sin(2 * Math.PI * f * 2.76 * j / SR) * Math.exp(-j / (SR * dec * .3))); L[i] += x * (1 - pan); R[i] += x * pan; } };
// atrium chimes, a slow rising figure
[[9.8, 784], [10.15, 988], [10.5, 1175], [10.85, 1319]].forEach(([t, f], k) => ping(t, f, .09, .7, .3 + k * .12));
// dining clinks
for (let k = 0; k < 7; k++) ping(11.6 + k * .21 + rnd() * .05, 2400 + rnd() * 900, .035, .06, .5 + rnd() * .3);
// galley: two pan taps
ping(15.3, 520, .06, .08, .6); ping(16.1, 610, .05, .08, .4);
let peak = 0; for (let i = 0; i < N; i++) peak = Math.max(peak, Math.abs(L[i]), Math.abs(R[i]));
const g = .85 / peak; const buf = Buffer.alloc(44 + N * 4);
buf.write('RIFF', 0); buf.writeUInt32LE(36 + N * 4, 4); buf.write('WAVEfmt ', 8); buf.writeUInt32LE(16, 16); buf.writeUInt16LE(1, 20); buf.writeUInt16LE(2, 22); buf.writeUInt32LE(SR, 24); buf.writeUInt32LE(SR * 4, 28); buf.writeUInt16LE(4, 32); buf.writeUInt16LE(16, 34); buf.write('data', 36); buf.writeUInt32LE(N * 4, 40);
for (let i = 0; i < N; i++) { buf.writeInt16LE(Math.round(L[i] * g * 32767), 44 + i * 4); buf.writeInt16LE(Math.round(R[i] * g * 32767), 46 + i * 4); }
writeFileSync(process.argv[2] ?? 'sound.wav', buf); console.log('wav written');
