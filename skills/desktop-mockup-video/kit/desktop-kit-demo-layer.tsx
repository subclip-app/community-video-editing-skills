// Desktop kit for Subclip: a Mac desktop rebuilt in code, as ONE Remotion layer source.
// Adapted from kelano86/desktop-kit (MIT, Copyright (c) 2026 FreshStack). See LICENSE.
// Join in this order: 00-core.tsx, the app parts you use (app-*.tsx), then your scene with its
// `export default function`. Everything runs on absolute frames at 30 fps.
import React, { useMemo } from 'react';
import { AbsoluteFill, Easing, Img, useCurrentFrame, useVideoConfig } from 'remotion';
import { loadFont as loadInter } from '@remotion/google-fonts/Inter';
import { loadFont as loadMono } from '@remotion/google-fonts/JetBrainsMono';

// ---- lib/ease.ts ----
// The easing curves the kit uses. Each maps progress 0..1 to eased progress 0..1.
type Ease = (t: number) => number;

const clamp = (x: number, a = 0, b = 1) => (x < a ? a : x > b ? b : x);
const lerp = (a: number, b: number, t: number) => a + (b - a) * t;

const linear: Ease = (t) => t;
const quadIn: Ease = (t) => t * t;
const quadOut: Ease = (t) => 1 - (1 - t) * (1 - t);
const cubicIn: Ease = (t) => t * t * t;
const cubicOut: Ease = (t) => 1 - Math.pow(1 - t, 3);
const cubicInOut: Ease = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);

// ---- time.ts ----
// Timing helpers for the desktop kit. Every component takes absolute frames ("at") so a scene reads
// as one timeline; nothing here depends on Sequence offsets.

type Key<T> = { f: number; v: T; ease?: Ease };

/** Value of a keyed track at frame f. Each key's ease shapes the segment that arrives at it. */
function track(f: number, keys: Key<number>[], fallbackEase: Ease = cubicInOut): number {
  if (!keys.length) return 0;
  if (f <= keys[0].f) return keys[0].v;
  for (let i = 1; i < keys.length; i++) {
    const a = keys[i - 1];
    const b = keys[i];
    if (f <= b.f) {
      const t = b.f === a.f ? 1 : clamp((f - a.f) / (b.f - a.f));
      return lerp(a.v, b.v, (b.ease ?? fallbackEase)(t));
    }
  }
  return keys[keys.length - 1].v;
}

/** 0..1 between frames a and b, eased. */
const prog = (f: number, a: number, b: number, ease: Ease = (t) => t) => ease(clamp((f - a) / Math.max(1e-6, b - a)));

/** A well-damped spring step, 0 -> 1, settling by about `dur` frames, overshooting about 4%. */
const settle = (f: number, at: number, dur = 18) => {
  const t = (f - at) / dur;
  if (t <= 0) return 0;
  if (t >= 1.6) return 1;
  const w = 7.2;
  const z = 0.72;
  const wd = w * Math.sqrt(1 - z * z);
  return 1 - Math.exp(-z * w * t) * (Math.cos(wd * t) + ((z * w) / wd) * Math.sin(wd * t));
};

/** Seeded random in [0, 1). Same seed, same sequence, so renders are stable. */
function rng(seed: number) {
  let s = seed >>> 0 || 1;
  return () => {
    s = (s + 0x6d2b79f5) >>> 0;
    let t = s;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

const hash = (s: string) => {
  let h = 2166136261;
  for (let i = 0; i < s.length; i++) h = Math.imul(h ^ s.charCodeAt(i), 16777619);
  return h >>> 0;
};

// ---- theme.ts ----
// The desktop kit's look: a dark-mode Mac, rebuilt in code. Everything is drawn on a virtual
// screen of SCREEN.w x SCREEN.h units; the Camera frames that screen into any output size, so text
// stays sharp however far it zooms (it's DOM, re-rasterised every frame).

const SCREEN = { w: 1920, h: 1080 } as const;

// The apps' own type: inside a window the app's look rules. Apple's SF fonts can't be shipped, so
// Inter stands in for SF Pro and Cascadia Mono for SF Mono / Menlo. Both are OFL and vendored.
// In Subclip the fonts come from Remotion's Google Fonts loader (Inter for SF Pro, JetBrains Mono for SF Mono).
const interFont = loadInter('normal', { weights: ['400', '500', '600', '700'], subsets: ['latin'] });
const monoFont = loadMono('normal', { weights: ['400', '700'], subsets: ['latin'] });
const SANS = `${interFont.fontFamily}, -apple-system, 'Segoe UI', sans-serif`;
const MONO = `${monoFont.fontFamily}, Menlo, monospace`;
/** Advance width of one mono character, as a fraction of the font size (JetBrains Mono: 600/1000). */
const MONO_ADVANCE = 0.6;

/** Project media by name, filled by the scene from props (Subclip library URLs). */
const DESK_MEDIA: Record<string, string> = {};
const DESK_ICONS: Record<string, string> = {};
const asset = (p: string): string => DESK_MEDIA[p] ?? '';

/** A hairline drawn inside the box: Subclip's exporter cannot draw inset box-shadows. */
const ring = (w: number, color: string): React.CSSProperties => ({ border: `${w}px solid ${color}`, boxSizing: 'border-box' });

/** An image, or a quiet placeholder when the scene gave no picture. */
const Pic: React.FC<{ src?: string; style?: React.CSSProperties }> = ({ src, style }) =>
  src ? <Img src={src} style={style} /> : <div style={{ ...style, background: 'linear-gradient(135deg,#3A3F4A,#1D2026)' }} />;

/** macOS dark mode. */
const MAC = {
  windowBg: '#1E1E1E',
  titlebar: '#2A2A2A',
  titlebarInactive: '#242424',
  sidebar: '#262626',
  line: 'rgba(255,255,255,0.09)',
  edge: 'rgba(255,255,255,0.14)',
  text: '#ECECEC',
  textDim: '#A1A1A1',
  textFaint: '#6E6E6E',
  accent: '#0A84FF',
  red: '#FF5F57',
  yellow: '#FEBC2E',
  green: '#28C840',
  lightOff: '#4B4B4B',
  shadow: '0 38px 90px rgba(0,0,0,0.55), 0 12px 30px rgba(0,0,0,0.38), 0 0 0 0.5px rgba(0,0,0,0.9)',
} as const;

type Rect = { x: number; y: number; w: number; h: number };

// ---- typing.ts ----
// Human typing. Typing at a fixed rate (say 40 characters a second, 4 every 3 frames) reads as a
// machine once you look. Here each key gets its own interval: a little jitter on every
// key, a beat after each word, a longer one after punctuation, and the odd quick burst.

type TypeOpts = {
  /** Average characters a second while typing. 14 is a quick typist; 20+ reads as sped up. */
  cps?: number;
  /** Extra seed so two identical strings don't type identically. */
  seed?: number;
};

const cache = new Map<string, number[]>();

/** Frame offsets (from the start, at 30 fps) at which each character appears. */
function schedule(text: string, opts: TypeOpts = {}, fps = 30): number[] {
  const cps = opts.cps ?? 15;
  const key = `${text}|${cps}|${opts.seed ?? 0}|${fps}`;
  const hit = cache.get(key);
  if (hit) return hit;
  const r = rng(hash(text) ^ (opts.seed ?? 0));
  const base = fps / cps;
  const out: number[] = [];
  let t = 0;
  for (let i = 0; i < text.length; i++) {
    const ch = text[i];
    const prev = text[i - 1] ?? '';
    // log-normal-ish jitter around the base interval
    let dt = base * Math.exp((r() - 0.5) * 0.9);
    if (prev === ' ') dt *= 1.35;
    if (/[.,!?;:]/.test(prev)) dt *= 2.1;
    if (ch === ' ' && r() < 0.18) dt *= 1.8; // a small think between words
    if (r() < 0.12) dt *= 0.45; // a burst: two keys nearly together
    t += i === 0 ? 0 : dt;
    out.push(t);
  }
  cache.set(key, out);
  return out;
}

/** How long the text takes to type, in frames. */
const typeFrames = (text: string, opts: TypeOpts = {}) => {
  const s = schedule(text, opts);
  return s.length ? Math.ceil(s[s.length - 1]) + 1 : 0;
};

/** The part of `text` showing at frame f when typing starts at `at`. */
function typed(text: string, f: number, at: number, opts: TypeOpts = {}): { shown: string; typing: boolean; done: boolean } {
  if (f < at) return { shown: '', typing: false, done: false };
  const s = schedule(text, opts);
  let n = 0;
  while (n < s.length && s[n] <= f - at) n++;
  return { shown: text.slice(0, n), typing: n > 0 && n < text.length, done: n >= text.length };
}

/** Text that streams in word by word (an AI reply), at `wps` words a second. */
function streamed(text: string, f: number, at: number, wps = 24, fps = 30): { shown: string; done: boolean } {
  if (f < at) return { shown: '', done: false };
  const parts = text.split(/(\s+)/);
  const words = Math.floor(((f - at) / fps) * wps) + 1;
  let count = 0;
  let out = '';
  for (const p of parts) {
    if (!/\s+/.test(p)) {
      if (count >= words) return { shown: out, done: false };
      count++;
    }
    out += p;
  }
  return { shown: out, done: true };
}

/** A caret that blinks when idle (macOS: about 0.5 s on, 0.5 s off) and holds solid while typing. */
const caretOn = (f: number, typing: boolean, fps = 30) => typing || Math.floor(f / (fps * 0.53)) % 2 === 0;

// ---- icons.tsx ----
// App icons for the Dock and windows. The kit ships no logos: every app has a plain drawn stand-in,
// and your own icons take over when you drop them in public/desktop/icons/ (see the README there):
//   <id>.png       the app's whole icon as macOS draws it, shape and margin included
//   <id>-logo.png  a bare logo (or .svg), set on a light tile like a Mac icon
//   apple.svg      the mark at the left of the menu bar
// Terminal and Trash are drawn. Every icon fills its box as a macOS squircle.

/** Your own icon for `name` (e.g. "chrome", "chrome-logo", "apple"), from the scene's icons prop. */
function iconFile(name: string): string | null {
  return DESK_ICONS[name] ?? null;
}

/** A whole macOS icon has a margin round its shape (824 of 1024): this scale makes the shape fill the box. */
const MAC_ICON_SCALE = 1024 / 824;

/** A superellipse (n = 5), the macOS icon shape, as an SVG path in a size x size box. */
const squircle = (size: number, inset = 0) => {
  const r = size / 2 - inset;
  const c = size / 2;
  const n = 5;
  const pts: string[] = [];
  for (let i = 0; i < 96; i++) {
    const t = (i / 96) * Math.PI * 2;
    const ct = Math.cos(t);
    const st = Math.sin(t);
    const x = c + r * Math.sign(ct) * Math.pow(Math.abs(ct), 2 / n);
    const y = c + r * Math.sign(st) * Math.pow(Math.abs(st), 2 / n);
    pts.push(`${x.toFixed(2)},${y.toFixed(2)}`);
  }
  return `M${pts.join(' L')} Z`;
};

const Tile: React.FC<{ size: number; bg: string; children?: React.ReactNode; edge?: string }> = ({ size, bg, children, edge = 'rgba(0,0,0,0.12)' }) => (
  <div style={{ position: 'relative', width: size, height: size }}>
    <div style={{ position: 'absolute', inset: 0, clipPath: `path('${squircle(size)}')`, background: bg }} />
    <svg width={size} height={size} style={{ position: 'absolute', inset: 0 }}>
      <path d={squircle(size, 0.5)} fill="none" stroke={edge} strokeWidth={1} />
    </svg>
    <div style={{ position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>{children}</div>
  </div>
);

const ImgTile: React.FC<{ size: number; bg: string; src: string; scale: number; dy?: number }> = ({ size, bg, src, scale, dy = 0 }) => (
  <Tile size={size} bg={bg}>
    <Pic src={src} style={{ width: size * scale, height: size * scale, objectFit: 'contain', transform: `translateY(${dy * size}px)` }} />
  </Tile>
);

const Terminal: React.FC<{ size: number }> = ({ size }) => (
  <svg width={size} height={size} viewBox="0 0 100 100">
    <defs>
      <linearGradient id="tm-b" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#F1F1F1" />
        <stop offset="1" stopColor="#BDBDBD" />
      </linearGradient>
      <linearGradient id="tm-s" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#2E2E2E" />
        <stop offset="1" stopColor="#0E0E0E" />
      </linearGradient>
    </defs>
    <path d={squircle(100)} fill="url(#tm-b)" />
    <rect x="9" y="11" width="82" height="76" rx="9" fill="url(#tm-s)" />
    <text x="19" y="44" fill="#EDEDED" fontFamily={MONO} fontSize="25" fontWeight="600">&gt;_</text>
    <path d={squircle(100, 0.4)} fill="none" stroke="rgba(0,0,0,0.18)" strokeWidth="0.8" />
  </svg>
);

const Trash: React.FC<{ size: number }> = ({ size }) => (
  <svg width={size} height={size} viewBox="0 0 100 100">
    <defs>
      <linearGradient id="tr-b" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#C9CDD3" stopOpacity="0.85" />
        <stop offset="0.5" stopColor="#F3F5F8" stopOpacity="0.9" />
        <stop offset="1" stopColor="#B9BEC6" stopOpacity="0.85" />
      </linearGradient>
    </defs>
    <path d="M17,17 H83 L77,92 C76.6,95 74.5,97 71.5,97 H28.5 C25.5,97 23.4,95 23,92 Z" fill="url(#tr-b)" stroke="rgba(0,0,0,0.18)" strokeWidth="0.8" />
    {[30, 40, 50, 60, 70].map((x) => (
      <path key={x} d={`M${x},24 L${x + (x - 50) * -0.06},90`} stroke="rgba(60,66,76,0.35)" strokeWidth="2.4" strokeLinecap="round" />
    ))}
    <rect x="13" y="10" width="74" height="9" rx="4.5" fill="#E7EAEE" stroke="rgba(0,0,0,0.2)" strokeWidth="0.8" />
  </svg>
);

// ---- stand-ins: plain drawings in each app's colours, never its logo ----------------------
/** The bare marks, in a 100 x 100 box, for window headers and for the stand-in tiles. */
const MARKS: Record<string, React.FC> = {
  finder: () => (
    <path d="M20 33 A5 5 0 0 1 25 28 H41 L47.5 34.5 H75 A5 5 0 0 1 80 39.5 V69 A5 5 0 0 1 75 74 H25 A5 5 0 0 1 20 69 Z" fill="#FFFFFF" fillOpacity={0.95} />
  ),
  chrome: () => (
    <g fill="none" stroke="#3F6FC4" strokeWidth={5} strokeLinecap="round">
      <circle cx="50" cy="50" r="27" />
      <ellipse cx="50" cy="50" rx="11.5" ry="27" />
      <path d="M23 50 H77 M27.5 36.5 H72.5 M27.5 63.5 H72.5" />
    </g>
  ),
  notion: () => (
    <g fill="none" stroke="#1F1F1F" strokeWidth={4.5} strokeLinejoin="round" strokeLinecap="round">
      <path d="M31 22 H59 L71 34 V78 H31 Z" fill="#FFFFFF" />
      <path d="M59 22 V34 H71 M40 48 H62 M40 58 H62 M40 68 H54" />
    </g>
  ),
  blender: () => (
    <g fill="none" stroke="#F0892A" strokeWidth={4.5} strokeLinejoin="round">
      <path d="M50 22 L74 35.5 V64.5 L50 78 L26 64.5 V35.5 Z" />
      <path d="M26 35.5 L50 49 L74 35.5 M50 49 V78" />
    </g>
  ),
  resolve: () => (
    <g>
      <rect x="20" y="30" width="38" height="10" rx="5" fill="#53B6EA" />
      <rect x="38" y="45" width="42" height="10" rx="5" fill="#EAB653" />
      <rect x="24" y="60" width="32" height="10" rx="5" fill="#A27AEA" />
      <path d="M50 22 V78" stroke="#FF5F57" strokeWidth={3.5} strokeLinecap="round" />
    </g>
  ),
  claude: () => (
    <g stroke="#D97757" strokeWidth={6.5} strokeLinecap="round">
      {Array.from({ length: 12 }, (_, i) => {
        const a = (i / 12) * Math.PI * 2;
        return <path key={i} d={`M${50 + Math.cos(a) * 9} ${50 + Math.sin(a) * 9} L${50 + Math.cos(a) * 30} ${50 + Math.sin(a) * 30}`} />;
      })}
    </g>
  ),
};

const TILE_BG: Record<string, string> = {
  finder: 'linear-gradient(180deg,#6CC4FF,#1C7FE6)',
  chrome: 'linear-gradient(180deg,#FFFFFF,#ECECEC)',
  notion: 'linear-gradient(180deg,#FFFFFF,#EFEFEF)',
  blender: 'linear-gradient(180deg,#3E3E42,#232326)',
  resolve: 'linear-gradient(180deg,#2E2E33,#151518)',
  claude: 'linear-gradient(180deg,#F7F5EE,#EAE6DA)',
};
/** How much of the tile a bare logo fills. */
const LOGO_SCALE: Record<string, number> = { chrome: 0.72, notion: 0.6, blender: 0.74, resolve: 0.7, claude: 0.6, finder: 0.7 };

/**
 * An app's bare mark (no tile), for its own window header or a spinner: your logo or icon if you
 * added one, else the stand-in.
 */
const AppMark: React.FC<{ id: string; size: number; style?: React.CSSProperties }> = ({ id, size, style }) => {
  const src = iconFile(`${id}-logo`) ?? iconFile(id);
  if (src) return <Pic src={src} style={{ width: size, height: size, objectFit: 'contain', display: 'block', ...style }} />;
  const M = MARKS[id];
  return (
    <svg width={size} height={size} viewBox="0 0 100 100" style={{ display: 'block', ...style }}>
      {M ? <M /> : <circle cx="50" cy="50" r="28" fill="#888" />}
    </svg>
  );
};

/** An app's Dock icon: your whole icon, your logo on a tile, or the stand-in on a tile. */
const AppTile: React.FC<{ id: string; size: number }> = ({ id, size }) => {
  const whole = iconFile(id);
  if (whole) {
    const k = MAC_ICON_SCALE;
    return <Pic src={whole} style={{ width: size * k, height: size * k, margin: (-size * (k - 1)) / 2, display: 'block' }} />;
  }
  const bg = TILE_BG[id] ?? '#555';
  const logo = iconFile(`${id}-logo`);
  if (logo) return <ImgTile size={size} bg={bg} src={logo} scale={LOGO_SCALE[id] ?? 0.62} />;
  return (
    <Tile size={size} bg={bg}>
      <AppMark id={id} size={size * 0.86} />
    </Tile>
  );
};

type AppDef = { name: string; menuName?: string; Icon: React.FC<{ size: number }> };

/** The apps the kit knows. Add more here (name, icon) and they work in the Dock and in windows. */
const APPS: Record<string, AppDef> = {
  finder: { name: 'Finder', Icon: ({ size }) => <AppTile id="finder" size={size} /> },
  chrome: { name: 'Google Chrome', menuName: 'Chrome', Icon: ({ size }) => <AppTile id="chrome" size={size} /> },
  notion: { name: 'Notion', Icon: ({ size }) => <AppTile id="notion" size={size} /> },
  blender: { name: 'Blender', Icon: ({ size }) => <AppTile id="blender" size={size} /> },
  resolve: { name: 'DaVinci Resolve', Icon: ({ size }) => <AppTile id="resolve" size={size} /> },
  claude: { name: 'Claude', Icon: ({ size }) => <AppTile id="claude" size={size} /> },
  terminal: { name: 'Terminal', Icon: ({ size }) => (iconFile('terminal') ? <AppTile id="terminal" size={size} /> : <Terminal size={size} />) },
  trash: { name: 'Trash', Icon: Trash },
};

const AppIcon: React.FC<{ id: string; size: number }> = ({ id, size }) => {
  const app = APPS[id];
  if (!app) return <Tile size={size} bg="#555" />;
  return <app.Icon size={size} />;
};

// Small glyphs for toolbars and sidebars, drawn on a 16 x 16 grid in currentColor.
const Glyph: React.FC<{ name: string; size?: number; color?: string; style?: React.CSSProperties }> = ({ name, size = 16, color = 'currentColor', style }) => {
  const s = { fill: 'none', stroke: color, strokeWidth: 1.4, strokeLinecap: 'round' as const, strokeLinejoin: 'round' as const };
  const paths: Record<string, React.ReactNode> = {
    back: <path d="M10 3 L5 8 L10 13" {...s} />,
    forward: <path d="M6 3 L11 8 L6 13" {...s} />,
    reload: <path d="M12.5 6 A5 5 0 1 0 13 9 M12.8 2.8 V6.2 H9.4" {...s} />,
    plus: <path d="M8 3 V13 M3 8 H13" {...s} />,
    close: <path d="M4.5 4.5 L11.5 11.5 M11.5 4.5 L4.5 11.5" {...s} />,
    search: <><circle cx="7" cy="7" r="4.3" {...s} /><path d="M10.2 10.2 L13.5 13.5" {...s} /></>,
    lock: <><rect x="4" y="7" width="8" height="6.5" rx="1.4" {...s} /><path d="M5.8 7 V5.4 A2.2 2.2 0 0 1 10.2 5.4 V7" {...s} /></>,
    tune: <><path d="M3 5 H13 M3 11 H13" {...s} /><circle cx="6" cy="5" r="1.7" fill={color} stroke="none" /><circle cx="10" cy="11" r="1.7" fill={color} stroke="none" /></>,
    star: <path d="M8 2.5 L9.7 6 L13.5 6.4 L10.6 9 L11.5 12.8 L8 10.8 L4.5 12.8 L5.4 9 L2.5 6.4 L6.3 6 Z" {...s} />,
    puzzle: <path d="M4 5 H6.5 A1.5 1.5 0 1 1 9.5 5 H12 V7.5 A1.5 1.5 0 1 1 12 10.5 V13 H4 Z" {...s} />,
    dots: <><circle cx="8" cy="3.5" r="1.1" fill={color} /><circle cx="8" cy="8" r="1.1" fill={color} /><circle cx="8" cy="12.5" r="1.1" fill={color} /></>,
    chevronDown: <path d="M4.5 6.5 L8 10 L11.5 6.5" {...s} />,
    chevronRight: <path d="M6.5 4.5 L10 8 L6.5 11.5" {...s} />,
    sidebar: <><rect x="2.5" y="3" width="11" height="10" rx="2" {...s} /><path d="M6.5 3 V13" {...s} /></>,
    grid: <><rect x="3" y="3" width="4" height="4" rx="0.8" {...s} /><rect x="9" y="3" width="4" height="4" rx="0.8" {...s} /><rect x="3" y="9" width="4" height="4" rx="0.8" {...s} /><rect x="9" y="9" width="4" height="4" rx="0.8" {...s} /></>,
    list: <path d="M3 4.5 H13 M3 8 H13 M3 11.5 H13" {...s} />,
    share: <><path d="M8 2.5 V10 M5 5.5 L8 2.5 L11 5.5" {...s} /><path d="M4.5 8 V13 H11.5 V8" {...s} /></>,
    tag: <><path d="M2.8 8.5 V3 H8.3 L13.2 7.9 L7.9 13.2 Z" {...s} /><circle cx="5.6" cy="5.8" r="0.9" fill={color} stroke="none" /></>,
    folder: <path d="M2.5 4.5 A1 1 0 0 1 3.5 3.5 H6.3 L7.6 5 H12.5 A1 1 0 0 1 13.5 6 V12 A1 1 0 0 1 12.5 13 H3.5 A1 1 0 0 1 2.5 12 Z" {...s} />,
    clock: <><circle cx="8" cy="8" r="5.5" {...s} /><path d="M8 5 V8 L10 9.5" {...s} /></>,
    apps: <path d="M8 2.8 L3.2 13.2 M8 2.8 L12.8 13.2 M5 9.5 H11" {...s} />,
    desktop: <><rect x="2.5" y="3" width="11" height="7.5" rx="1.2" {...s} /><path d="M6 13 H10 M8 10.5 V13" {...s} /></>,
    doc: <><path d="M4 2.5 H9.5 L12 5 V13.5 H4 Z" {...s} /><path d="M9.5 2.5 V5 H12" {...s} /></>,
    download: <><circle cx="8" cy="8" r="5.5" {...s} /><path d="M8 5 V11 M5.5 8.6 L8 11 L10.5 8.6" {...s} /></>,
    cloud: <path d="M5 12.5 H11.5 A2.8 2.8 0 0 0 11.8 6.9 A3.8 3.8 0 0 0 4.5 7.6 A2.5 2.5 0 0 0 5 12.5 Z" {...s} />,
    disk: <><rect x="2.5" y="5" width="11" height="6" rx="1.5" {...s} /><circle cx="11" cy="8" r="0.8" fill={color} stroke="none" /></>,
    airdrop: <><circle cx="8" cy="8" r="1.4" {...s} /><path d="M5 11 A4.2 4.2 0 1 1 11 11 M3.2 12.8 A6.8 6.8 0 1 1 12.8 12.8" {...s} /></>,
    home: <path d="M2.8 7.5 L8 3 L13.2 7.5 M4.5 6.3 V13 H11.5 V6.3" {...s} />,
    inbox: <><path d="M2.8 9 L4.5 3.5 H11.5 L13.2 9 V12.5 H2.8 Z" {...s} /><path d="M2.8 9 H6 L6.8 10.5 H9.2 L10 9 H13.2" {...s} /></>,
    page: <><path d="M4 2.5 H9.5 L12 5 V13.5 H4 Z" {...s} /><path d="M6 7.5 H10 M6 10 H10" {...s} /></>,
    film: <><rect x="2.5" y="3" width="11" height="10" rx="1.4" {...s} /><path d="M5 3 V13 M11 3 V13 M2.5 6.5 H5 M2.5 9.5 H5 M11 6.5 H13.5 M11 9.5 H13.5" {...s} /></>,
    check: <path d="M3.5 8.5 L6.5 11.5 L12.5 4.5" {...s} />,
    arrowUp: <path d="M8 13 V3.5 M4 7.5 L8 3.5 L12 7.5" {...s} />,
    mic: <><rect x="6" y="2.5" width="4" height="7" rx="2" {...s} /><path d="M4 8 A4 4 0 0 0 12 8 M8 12 V13.8" {...s} /></>,
    pencil: <path d="M10.8 2.8 L13.2 5.2 L5.8 12.6 L3 13 L3.4 10.2 Z" {...s} />,
    chat: <path d="M3 4 H13 V10.5 H7 L4.5 13 V10.5 H3 Z" {...s} />,
    project: <><rect x="2.5" y="4.5" width="11" height="8.5" rx="1.2" {...s} /><path d="M5.5 4.5 V3 H10.5 V4.5" {...s} /></>,
    code: <path d="M5.5 4.5 L2.5 8 L5.5 11.5 M10.5 4.5 L13.5 8 L10.5 11.5" {...s} />,
    play: <path d="M5 3.5 L12 8 L5 12.5 Z" fill={color} stroke="none" />,
    wifi: <><path d="M2 6.2 A8.5 8.5 0 0 1 14 6.2" {...s} /><path d="M4.3 8.6 A5.3 5.3 0 0 1 11.7 8.6" {...s} /><circle cx="8" cy="11.6" r="1.3" fill={color} stroke="none" /></>,
    toggles: <><rect x="2.5" y="3.5" width="11" height="3.6" rx="1.8" {...s} /><rect x="2.5" y="9" width="11" height="3.6" rx="1.8" {...s} /><circle cx="11.6" cy="5.3" r="1.2" fill={color} stroke="none" /><circle cx="4.4" cy="10.8" r="1.2" fill={color} stroke="none" /></>,
  };
  return (
    <svg width={size} height={size} viewBox="0 0 16 16" style={{ display: 'block', flex: 'none', color, ...style }}>
      {paths[name] ?? null}
    </svg>
  );
};

/** The menu bar's system mark: your apple.svg (or .png) if you added one, else a plain dot. */
const AppleLogo: React.FC<{ size?: number; color?: string }> = ({ size = 16, color = '#fff' }) => {
  const src = iconFile('apple');
  if (src) return <Pic src={src} style={{ width: size, height: size * 1.18, objectFit: 'contain', display: 'block' }} />;
  return (
    <svg width={size} height={size * 1.18} viewBox="0 0 20 23.6" style={{ display: 'block' }}>
      <circle cx="10" cy="12.6" r="6.2" fill={color} />
    </svg>
  );
};

// ---- Window.tsx ----
// A macOS window: rounded corners, the hairline edge dark mode draws, one big soft shadow, and the
// traffic lights. It opens out of its Dock icon (a heavy thing, so about 16 frames) and
// can close back into it.

const Lights: React.FC<{ active?: boolean; x?: number; y?: number; size?: number }> = ({ active = true, x = 20, y = 20, size = 14 }) => (
  <div style={{ position: 'absolute', left: x, top: y - size / 2, display: 'flex', gap: size * 0.62 }}>
    {[MAC.red, MAC.yellow, MAC.green].map((c) => (
      <div
        key={c}
        style={{
          width: size, height: size, borderRadius: size,
          background: active ? c : MAC.lightOff,
          ...ring(0.6, active ? 'rgba(0,0,0,0.22)' : 'rgba(255,255,255,0.06)'),
        }}
      />
    ))}
  </div>
);

type WindowProps = {
  rect: Rect;
  title?: React.ReactNode;
  active?: boolean;
  /** 'standard' draws a title bar; 'none' leaves the top to the app (Chrome, Notion, Claude draw their own). */
  titlebar?: 'standard' | 'none';
  titleH?: number;
  /** Opens at frame `at`, growing out of `from` (a point on screen, usually the Dock icon). */
  open?: { at: number; from?: { x: number; y: number }; dur?: number };
  /** Closes at frame `at`, shrinking into `to`. */
  close?: { at: number; to?: { x: number; y: number }; dur?: number };
  bg?: string;
  radius?: number;
  children?: React.ReactNode;
  style?: React.CSSProperties;
};

const Window: React.FC<WindowProps> = ({
  rect, title, active = true, titlebar = 'standard', titleH = 40, open, close, bg = MAC.windowBg, radius = 14, children, style,
}) => {
  const f = useCurrentFrame();
  let s = 1;
  let o = 1;
  let origin = { x: rect.w / 2, y: rect.h / 2 };
  if (open) {
    if (f < open.at) return null;
    const dur = open.dur ?? 16;
    const p = settle(f, open.at, dur);
    s = lerp(open.from ? 0.14 : 0.92, 1, p);
    o = prog(f, open.at, open.at + 5);
    if (open.from) origin = { x: open.from.x - rect.x, y: open.from.y - rect.y };
  }
  if (close && f >= close.at) {
    const dur = close.dur ?? 12;
    const p = prog(f, close.at, close.at + dur, (t) => t * t);
    if (p >= 1) return null;
    s *= lerp(1, close.to ? 0.12 : 0.94, p);
    o *= 1 - clamp((p - 0.55) / 0.45);
    if (close.to) origin = { x: close.to.x - rect.x, y: close.to.y - rect.y };
  }
  return (
    <div
      style={{
        position: 'absolute', left: rect.x, top: rect.y, width: rect.w, height: rect.h,
        transform: `scale(${s})`, transformOrigin: `${origin.x}px ${origin.y}px`, opacity: o,
        borderRadius: radius, background: bg, boxShadow: MAC.shadow, overflow: 'hidden', ...style,
      }}
    >
      {titlebar === 'standard' ? (
        <div
          style={{
            position: 'absolute', left: 0, top: 0, right: 0, height: titleH,
            background: active ? MAC.titlebar : MAC.titlebarInactive, borderBottom: `1px solid rgba(0,0,0,0.5)`,
            display: 'flex', alignItems: 'center', justifyContent: 'center',
          }}
        >
          <Lights active={active} y={titleH / 2} />
          <div style={{ font: `600 15px/1 ${SANS}`, color: active ? '#D6D6D6' : '#8A8A8A' }}>{title}</div>
        </div>
      ) : null}
      <div style={{ position: 'absolute', left: 0, right: 0, bottom: 0, top: titlebar === 'standard' ? titleH : 0, overflow: 'hidden' }}>{children}</div>
      {/* dark mode's light hairline round the edge, above the content */}
      <div style={{ position: 'absolute', inset: 0, borderRadius: radius, ...ring(1, MAC.edge), pointerEvents: 'none' }} />
    </div>
  );
};

// ---- Wallpaper.tsx ----
// An original wallpaper: layered silk bands rising from the lower left, lit from the upper right, drawn
// in SVG so it's sharp at any zoom. Not Apple's wallpapers, which can't be
// shipped. Pick a palette per video to carry its main colour; 'ember' is the default.

type Palette = {
  base: [string, string];
  bands: [string, string][]; // back to front, each a left -> right gradient
  glow: string;
  sheen: string;
  /** Darkness of the soft shadow under each band (0.35 when left out; light palettes want less). */
  shade?: number;
};

const WALLPAPERS: Record<string, Palette> = {
  ember: {
    base: ['#120C0A', '#2A1710'],
    bands: [
      ['#3B1A10', '#6E2E16'],
      ['#7A3418', '#B4552A'],
      ['#C0602C', '#E58A4E'],
      ['#E9935A', '#F6C08E'],
      ['#F3C9A0', '#FBEBD7'],
    ],
    glow: 'rgba(255,196,140,0.38)',
    sheen: 'rgba(255,240,220,0.55)',
  },
  midnight: {
    base: ['#04060F', '#0B1033'],
    bands: [
      ['#0B1540', '#13246B'],
      ['#163291', '#2149C9'],
      ['#2D5BFF', '#4C86FF'],
      ['#3FA7FF', '#7FD3FF'],
      ['#BDE7FF', '#EEF8FF'],
    ],
    glow: 'rgba(140,200,255,0.34)',
    sheen: 'rgba(230,245,255,0.55)',
  },
  signal: {
    base: ['#060A05', '#0F1A0B'],
    bands: [
      ['#132510', '#1F3C17'],
      ['#2C5220', '#46782A'],
      ['#6E9E2C', '#9BC935'],
      ['#B7DE3C', '#D6F06A'],
      ['#EAF6C4', '#F8FCE8'],
    ],
    glow: 'rgba(214,240,120,0.30)',
    sheen: 'rgba(245,252,225,0.5)',
  },
  dune: {
    base: ['#1A1210', '#3A2620'],
    bands: [
      ['#5A3426', '#7E4A34'],
      ['#A2623E', '#C9845A'],
      ['#E3A576', '#F2C397'],
      ['#FFC7B0', '#FFD9C4'],
      ['#FFE9D6', '#FFF7EE'],
    ],
    glow: 'rgba(255,215,180,0.36)',
    sheen: 'rgba(255,248,238,0.55)',
  },
  // Light, for videos on a white look: white to pale blue silk with Subclip blue in the front band.
  cloud: {
    base: ['#F7F9FD', '#E9EEF8'],
    bands: [
      ['#EEF2FA', '#E2E9F6'],
      ['#DCE5F5', '#CBD8F0'],
      ['#B9CBEC', '#9FB6E4'],
      ['#6F8FD6', '#4A6DC4'],
      ['#26C9D5', '#153592'],
    ],
    glow: 'rgba(255,255,255,0.55)',
    sheen: 'rgba(255,255,255,0.8)',
    shade: 0.1,
  },
  graphite: {
    base: ['#0A0A0B', '#18181A'],
    bands: [
      ['#1C1C1F', '#26262A'],
      ['#2C2C30', '#3A3A3F'],
      ['#47474D', '#5C5C63'],
      ['#7A7A82', '#9A9AA2'],
      ['#C8C8CE', '#E6E6EA'],
    ],
    glow: 'rgba(220,220,230,0.22)',
    sheen: 'rgba(255,255,255,0.45)',
  },
};

type WallpaperName = keyof typeof WALLPAPERS;

const bandEdge = (i: number, n: number, x: number) => {
  const { w, h } = SCREEN;
  const u = x / w;
  // each band starts lower on the left and rises to the right; front bands sit lower
  const start = h * (0.34 + (i / (n - 1)) * 0.5);
  const rise = h * (0.42 + 0.06 * Math.sin(i * 1.7));
  return (
    start -
    rise * u +
    h * 0.07 * Math.sin(u * Math.PI * (1.15 + i * 0.13) + i * 0.9) +
    h * 0.025 * Math.sin(u * Math.PI * (3.1 + i * 0.4) + i * 2.3)
  );
};

const Wallpaper: React.FC<{ name?: WallpaperName | string; style?: React.CSSProperties }> = ({ name = 'ember', style }) => {
  const p = WALLPAPERS[name] ?? WALLPAPERS.ember;
  const { w, h } = SCREEN;
  const paths = useMemo(() => {
    const n = p.bands.length;
    return p.bands.map((_, i) => {
      const pts: string[] = [];
      for (let x = -40; x <= w + 40; x += 24) pts.push(`${x.toFixed(1)},${bandEdge(i, n, x).toFixed(1)}`);
      const top = pts.join(' L');
      return { fill: `M${top} L${w + 40},${h + 40} L-40,${h + 40} Z`, edge: `M${top}` };
    });
  }, [p, w, h]);
  return (
    <svg width={w} height={h} viewBox={`0 0 ${w} ${h}`} style={{ position: 'absolute', left: 0, top: 0, ...style }}>
      <defs>
        <linearGradient id="wp-base" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stopColor={p.base[0]} />
          <stop offset="1" stopColor={p.base[1]} />
        </linearGradient>
        {p.bands.map(([a, b], i) => (
          <linearGradient key={i} id={`wp-b${i}`} x1="0" y1="1" x2="1" y2="0">
            <stop offset="0" stopColor={a} />
            <stop offset="1" stopColor={b} />
          </linearGradient>
        ))}
        <radialGradient id="wp-glow" cx="0.82" cy="0.08" r="0.75">
          <stop offset="0" stopColor={p.glow} />
          <stop offset="1" stopColor="rgba(0,0,0,0)" />
        </radialGradient>
        <linearGradient id="wp-shade" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="rgba(0,0,0,0)" />
          <stop offset="1" stopColor="rgba(0,0,0,0.28)" />
        </linearGradient>
        <filter id="wp-soft" x="-5%" y="-5%" width="110%" height="110%">
          <feGaussianBlur stdDeviation="10" />
        </filter>
        <filter id="wp-sheen" x="-5%" y="-20%" width="110%" height="140%">
          <feGaussianBlur stdDeviation="3.5" />
        </filter>
        <filter id="wp-grain">
          <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="7" />
          <feColorMatrix values="0 0 0 0 0.5  0 0 0 0 0.5  0 0 0 0 0.5  0 0 0 0.05 0" />
        </filter>
      </defs>
      <rect width={w} height={h} fill="url(#wp-base)" />
      {paths.map((d, i) => (
        <g key={i}>
          {/* a soft shadow under each band gives the layers depth */}
          <path d={d.fill} fill={`rgba(0,0,0,${p.shade ?? 0.35})`} filter="url(#wp-soft)" transform="translate(0,-14)" />
          <path d={d.fill} fill={`url(#wp-b${i})`} />
          <path d={d.edge} fill="none" stroke={p.sheen} strokeWidth={2.2} strokeOpacity={0.28 + i * 0.08} filter="url(#wp-sheen)" />
        </g>
      ))}
      <rect width={w} height={h} fill="url(#wp-glow)" />
      <rect width={w} height={h} fill="url(#wp-shade)" />
      <rect width={w} height={h} filter="url(#wp-grain)" opacity={0.9} />
    </svg>
  );
};

// ---- MenuBar.tsx ----
// The menu bar every real Mac shows. The bold name follows the app in
// front; the menus are that app's own.

const MENU_H = 32;

const MENUS: Record<string, string[]> = {
  Finder: ['File', 'Edit', 'View', 'Go', 'Window', 'Help'],
  Chrome: ['File', 'Edit', 'View', 'History', 'Bookmarks', 'Profiles', 'Tab', 'Window', 'Help'],
  Notion: ['File', 'Edit', 'View', 'History', 'Window', 'Help'],
  Claude: ['File', 'Edit', 'View', 'Window', 'Help'],
  Terminal: ['Shell', 'Edit', 'View', 'Window', 'Help'],
  Blender: ['File', 'Edit', 'Window', 'Help'],
  'DaVinci Resolve': ['File', 'Edit', 'Trim', 'Timeline', 'Clip', 'Mark', 'View', 'Playback', 'Fusion', 'Color', 'Fairlight', 'Workspace', 'Help'],
};

const MenuBar: React.FC<{ app?: string; time?: string }> = ({ app = 'Finder', time = 'Sat 6 Dec  10:42' }) => {
  const menus = MENUS[app] ?? ['File', 'Edit', 'View', 'Window', 'Help'];
  const item: React.CSSProperties = { font: `500 15px/1 ${SANS}`, color: 'rgba(255,255,255,0.92)', letterSpacing: '0.005em' };
  return (
    <div
      style={{
        position: 'absolute', left: 0, top: 0, width: SCREEN.w, height: MENU_H,
        background: 'rgba(18,18,20,0.42)',
        display: 'flex', alignItems: 'center', padding: '0 18px', gap: 22,
        textShadow: '0 1px 2px rgba(0,0,0,0.25)',
      }}
    >
      <div style={{ marginRight: 4, marginTop: -2 }}>
        <AppleLogo size={15} color="rgba(255,255,255,0.95)" />
      </div>
      <span style={{ ...item, fontWeight: 700 }}>{app}</span>
      {menus.map((m) => (
        <span key={m} style={item}>{m}</span>
      ))}
      <div style={{ flex: 1 }} />
      <div style={{ display: 'flex', alignItems: 'center', gap: 18, color: 'rgba(255,255,255,0.92)' }}>
        <svg width="26" height="13" viewBox="0 0 26 13">
          <rect x="0.6" y="0.6" width="22" height="11.8" rx="3.2" fill="none" stroke="rgba(255,255,255,0.55)" strokeWidth="1.1" />
          <rect x="2.4" y="2.4" width="15.5" height="8.2" rx="1.8" fill="rgba(255,255,255,0.92)" />
          <rect x="23.6" y="4.4" width="1.6" height="4.2" rx="0.8" fill="rgba(255,255,255,0.55)" />
        </svg>
        <Glyph name="wifi" size={17} color="rgba(255,255,255,0.92)" />
        <Glyph name="search" size={16} color="rgba(255,255,255,0.92)" />
        <Glyph name="toggles" size={17} color="rgba(255,255,255,0.92)" />
        <span style={{ ...item, fontWeight: 500 }}>{time}</span>
      </div>
    </div>
  );
};

// ---- Dock.tsx ----
// The Dock, laid out the way macOS does it: Finder always first, then the apps, a divider, and the
// Trash always last, as on a real Mac.

const DOCK = { icon: 66, gap: 10, pad: 9, bottom: 7, sep: 22 } as const;

/** Default Dock: the kit's apps, with Terminal for Claude Code. Pass `items` to change it. */
const DEFAULT_DOCK = ['finder', 'chrome', 'notion', 'claude', 'terminal', 'blender', 'resolve', '|', 'trash'];

function dockLayout(items: string[] = DEFAULT_DOCK) {
  const { icon, gap, pad, bottom, sep } = DOCK;
  const widths = items.map((id) => (id === '|' ? sep : icon));
  const inner = widths.reduce((a, b) => a + b, 0) + gap * (items.length - 1);
  const w = inner + pad * 2;
  const h = icon + pad * 2;
  const x = (SCREEN.w - w) / 2;
  const y = SCREEN.h - bottom - h;
  let cx = x + pad;
  const slots = items.map((id, i) => {
    const sw = widths[i];
    const s = { id, x: cx, y: y + pad, w: sw, h: icon, cx: cx + sw / 2, cy: y + pad + icon / 2 };
    cx += sw + gap;
    return s;
  });
  return { x, y, w, h, slots };
}

/** Where an app's icon sits, for cursor targets and windows that open from it. */
function dockIcon(id: string, items: string[] = DEFAULT_DOCK): Rect & { cx: number; cy: number } {
  const s = dockLayout(items).slots.find((t) => t.id === id);
  if (!s) throw new Error(`dockIcon: ${id} is not in the Dock`);
  return s;
}

/** Height a launch bounce lifts the icon at frame f (macOS bounces while the app opens). */
function bounceLift(f: number, at: number, times: number) {
  const per = 15;
  const t = f - at;
  if (t < 0 || t >= per * times) return { lift: 0, squash: 0 };
  const k = t % per;
  const up = 7;
  const lift = k < up ? cubicOut(k / up) : 1 - cubicIn((k - up) / (per - up));
  const squash = k >= per - 2 ? 0.06 : 0;
  return { lift: lift * DOCK.icon * 0.42, squash };
}

type DockProps = {
  items?: string[];
  /** Apps showing the running dot. A frame number means "running from this frame". */
  running?: Record<string, number | boolean>;
  /** Launch bounces: app id -> frame the bounce starts. */
  bounce?: Record<string, number>;
  bounces?: number;
  /** Name tooltips: app id -> [from, to] frames (the cursor hovering). */
  label?: Record<string, [number, number]>;
  /** Press state: app id -> frame of the click. */
  press?: Record<string, number>;
};

const Dock: React.FC<DockProps> = ({ items = DEFAULT_DOCK, running = {}, bounce = {}, bounces = 2, label = {}, press = {} }) => {
  const f = useCurrentFrame();
  const L = dockLayout(items);
  return (
    <div style={{ position: 'absolute', inset: 0, pointerEvents: 'none' }}>
      <div
        style={{
          position: 'absolute', left: L.x, top: L.y, width: L.w, height: L.h, borderRadius: 24,
          background: 'linear-gradient(180deg, rgba(58,58,62,0.62), rgba(36,36,40,0.66))',
          ...ring(1, 'rgba(255,255,255,0.2)'),
          boxShadow: '0 10px 30px rgba(0,0,0,0.28)',
        }}
      />
      {L.slots.map((s) => {
        if (s.id === '|') {
          return <div key="sep" style={{ position: 'absolute', left: s.cx - 0.5, top: s.y + 6, width: 1, height: s.h - 12, background: 'rgba(255,255,255,0.28)' }} />;
        }
        const b = bounce[s.id] !== undefined ? bounceLift(f, bounce[s.id], bounces) : { lift: 0, squash: 0 };
        const p = press[s.id];
        const pressed = p !== undefined && f >= p && f < p + 6 ? 1 - Math.abs((f - p - 3) / 3) : 0;
        const run = running[s.id];
        const isRunning = run === true || (typeof run === 'number' && f >= run);
        const tip = label[s.id];
        const tipO = tip ? Math.min(prog(f, tip[0], tip[0] + 5, quadOut), 1 - prog(f, tip[1] - 4, tip[1])) : 0;
        return (
          <React.Fragment key={s.id}>
            <div
              style={{
                position: 'absolute', left: s.x, top: s.y, width: s.w, height: s.h,
                transform: `translateY(${-b.lift}px) scale(${1 + b.squash - pressed * 0.04}, ${1 - b.squash - pressed * 0.04})`,
                transformOrigin: '50% 100%',
                filter: `brightness(${1 - pressed * 0.25}) drop-shadow(0 3px 5px rgba(0,0,0,0.3))`,
              }}
            >
              <AppIcon id={s.id} size={DOCK.icon} />
            </div>
            {isRunning ? <div style={{ position: 'absolute', left: s.cx - 2.5, top: s.y + s.h + 3.5, width: 5, height: 5, borderRadius: 3, background: 'rgba(240,240,240,0.85)' }} /> : null}
            {tipO > 0 ? (
              <div
                style={{
                  position: 'absolute', left: s.cx, top: s.y - 46 - b.lift, transform: `translateX(-50%) translateY(${(1 - tipO) * 4}px)`, opacity: tipO,
                  padding: '5px 12px', borderRadius: 8, whiteSpace: 'nowrap',
                  background: 'rgba(40,40,42,0.92)', ...ring(1, 'rgba(255,255,255,0.14)'),
                  boxShadow: '0 6px 18px rgba(0,0,0,0.3)',
                  font: `500 15px/1.2 ${SANS}`, color: '#EDEDED',
                }}
              >
                {APPS[s.id]?.name ?? s.id}
              </div>
            ) : null}
          </React.Fragment>
        );
      })}
    </div>
  );
};

// ---- Cursor.tsx ----
// The pointer. It waits where it is until it has to leave, travels on a slight arc, slows into its
// target, and hesitates a few frames before it clicks, the way a hand does. Anything crossing the
// frame travels on a curve, never a ruler line.

type CursorKey = {
  f: number;
  x: number;
  y: number;
  /** Click at this key (the press lands on f). */
  click?: boolean;
  kind?: 'arrow' | 'text';
};

const travelEase = Easing.bezier(0.32, 0, 0.14, 1);
const HESITATE = 5;

function cursorAt(f: number, keys: CursorKey[]) {
  if (!keys.length) return { x: 0, y: 0, kind: 'arrow' as const, press: 0 };
  let x = keys[0].x;
  let y = keys[0].y;
  let kind: CursorKey['kind'] = keys[0].kind ?? 'arrow';
  for (let i = 1; i < keys.length; i++) {
    const a = keys[i - 1];
    const b = keys[i];
    const arrive = b.f - (b.click ? HESITATE : 0);
    const dist = Math.hypot(b.x - a.x, b.y - a.y);
    const dur = Math.min(Math.max(8, 8 + dist / 55), Math.max(1, arrive - a.f));
    const leave = arrive - dur;
    if (f < leave) break;
    if (f <= arrive) {
      const t = travelEase(clamp((f - leave) / dur));
      const side = hash(`${a.f}:${b.f}`) % 2 ? 1 : -1;
      const bow = Math.sin(Math.PI * t) * dist * 0.07 * side;
      const nx = dist ? -(b.y - a.y) / dist : 0;
      const ny = dist ? (b.x - a.x) / dist : 0;
      x = lerp(a.x, b.x, t) + nx * bow;
      y = lerp(a.y, b.y, t) + ny * bow;
      kind = t > 0.5 ? b.kind ?? 'arrow' : a.kind ?? 'arrow';
      break;
    }
    x = b.x;
    y = b.y;
    kind = b.kind ?? 'arrow';
  }
  let press = 0;
  for (const k of keys) {
    if (k.click && f >= k.f - 1 && f < k.f + 6) press = Math.max(press, 1 - Math.abs(f - k.f - 1.5) / 4.5);
  }
  return { x, y, kind, press: clamp(press) };
}

const Cursor: React.FC<{ keys: CursorKey[]; scale?: number; from?: number; to?: number }> = ({ keys, scale = 1.3, from = -Infinity, to = Infinity }) => {
  const f = useCurrentFrame();
  if (f < from || f > to) return null;
  const c = cursorAt(f, keys);
  const s = scale * (1 - c.press * 0.14);
  return (
    <div style={{ position: 'absolute', left: c.x, top: c.y, transform: `scale(${s})`, transformOrigin: '0 0', pointerEvents: 'none', filter: 'drop-shadow(0 2px 3px rgba(0,0,0,0.45))' }}>
      {c.kind === 'text' ? (
        <svg width="12" height="22" viewBox="0 0 12 22" style={{ position: 'absolute', left: -6, top: -11 }}>
          <path d="M2 1.5 H5 C5.6 1.5 6 2 6 2.6 V19.4 C6 20 5.6 20.5 5 20.5 H2 M10 1.5 H7 C6.4 1.5 6 2 6 2.6 M10 20.5 H7 C6.4 20.5 6 20 6 19.4" fill="none" stroke="#fff" strokeWidth="3.2" strokeLinecap="round" />
          <path d="M2 1.5 H5 C5.6 1.5 6 2 6 2.6 V19.4 C6 20 5.6 20.5 5 20.5 H2 M10 1.5 H7 C6.4 1.5 6 2 6 2.6 M10 20.5 H7 C6.4 20.5 6 20 6 19.4" fill="none" stroke="#111" strokeWidth="1.4" strokeLinecap="round" />
        </svg>
      ) : (
        <svg width="22" height="26" viewBox="0 0 22 26" style={{ position: 'absolute', left: -2, top: -2 }}>
          <path d="M2 2 L2 20.6 L6.6 16.3 L9.6 23 L12.8 21.6 L9.9 15.1 L16.2 15.1 Z" fill="#111" stroke="#fff" strokeWidth="1.7" strokeLinejoin="round" />
        </svg>
      )}
    </div>
  );
};

// ---- Camera.tsx ----
// The camera over the virtual screen. Keys name the part of the screen to frame; between keys it
// travels on an ease in-out, zooming geometrically so a push feels even. A key can
// tilt the screen into 3D.

type CamKey = {
  f: number;
  /** The screen area to frame (screen units). h defaults to the output's aspect. */
  x: number;
  y: number;
  w: number;
  h?: number;
  /** 'contain' keeps the whole area in frame; 'cover' fills the frame with it. */
  fit?: 'contain' | 'cover';
  /** Degrees. tiltX > 0 lays the top back; tiltY > 0 turns the right side away. */
  tiltX?: number;
  tiltY?: number;
  /** Ease of the move arriving at this key. */
  ease?: Ease;
};

type Pose = { cx: number; cy: number; s: number; tx: number; ty: number };

function pose(k: CamKey, W: number, H: number): Pose {
  const h = k.h ?? (k.w * H) / W;
  const sx = W / k.w;
  const sy = H / h;
  const s = (k.fit ?? 'contain') === 'cover' ? Math.max(sx, sy) : Math.min(sx, sy);
  return { cx: k.x + k.w / 2, cy: k.y + h / 2, s, tx: k.tiltX ?? 0, ty: k.tiltY ?? 0 };
}

function cameraAt(f: number, keys: CamKey[], W: number, H: number): Pose {
  if (!keys.length) return { cx: SCREEN.w / 2, cy: SCREEN.h / 2, s: Math.min(W / SCREEN.w, H / SCREEN.h), tx: 0, ty: 0 };
  if (f <= keys[0].f) return pose(keys[0], W, H);
  for (let i = 1; i < keys.length; i++) {
    const b = keys[i];
    if (f <= b.f) {
      const a = keys[i - 1];
      const pa = pose(a, W, H);
      const pb = pose(b, W, H);
      const t = (b.ease ?? cubicInOut)(clamp((f - a.f) / Math.max(1, b.f - a.f)));
      return {
        cx: lerp(pa.cx, pb.cx, t),
        cy: lerp(pa.cy, pb.cy, t),
        s: Math.exp(lerp(Math.log(pa.s), Math.log(pb.s), t)),
        tx: lerp(pa.tx, pb.tx, t),
        ty: lerp(pa.ty, pb.ty, t),
      };
    }
  }
  return pose(keys[keys.length - 1], W, H);
}

/** A slow handheld-free drift: tiny, constant, so a held frame never goes dead (secondary action). */
const drift = (f: number) => ({ dx: Math.sin(f / 97) * 3, dy: Math.cos(f / 131) * 2 });

// No depth-of-field blur, on purpose: a rebuilt screen reads best sharp edge to edge.
const Camera: React.FC<{
  keys: CamKey[];
  children: React.ReactNode;
  /** What shows past the screen's edge when the camera pulls wide or tilts. */
  bg?: string;
  drift?: boolean;
  /** The layer's pixel size (pass layerWidth/layerHeight from the layer props). */
  size?: { w: number; h: number };
}> = ({ keys, children, bg = '#060606', drift: useDrift = true, size }) => {
  const f = useCurrentFrame();
  const cfg = useVideoConfig();
  const W = size?.w ?? cfg.width;
  const H = size?.h ?? cfg.height;
  const p = cameraAt(f, keys, W, H);
  const d = useDrift ? drift(f) : { dx: 0, dy: 0 };
  // perspective() as a transform function: the exporter cannot draw the CSS perspective property.
  // Subclip's frame renderer drew blank frames for perspective() with no or near-zero rotation, so
  // the camera stays flat below half a degree of tilt.
  const tilt = Math.max(Math.abs(p.tx), Math.abs(p.ty)) >= 0.5 ? `perspective(2600px) rotateX(${p.tx}deg) rotateY(${p.ty}deg) ` : '';
  const transform = `translate(${W / 2}px, ${H / 2}px) ${tilt}scale(${p.s}) translate(${-p.cx + d.dx}px, ${-p.cy + d.dy}px)`;
  return (
    <AbsoluteFill style={{ background: bg, overflow: 'hidden' }}>
      <AbsoluteFill>
        <div style={{ position: 'absolute', left: 0, top: 0, width: SCREEN.w, height: SCREEN.h, transformOrigin: '0 0', transform }}>{children}</div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// ---- overlays.tsx ----
// Marks laid over the screen, in screen units so they move with the camera. A highlight takes the
// exact rect of the words it marks, so it never misses them.

/** A marker band that sweeps across the words left to right (a third of a second), then holds. */
const Highlight: React.FC<{ rect: Rect; at: number; out?: number; color?: string; pad?: number }> = ({ rect, at, out, color = 'rgba(255,210,63,0.34)', pad = 4 }) => {
  const f = useCurrentFrame();
  if (f < at) return null;
  const p = prog(f, at, at + 10, cubicOut);
  const o = out !== undefined ? 1 - prog(f, out, out + 8) : 1;
  return (
    <div
      style={{
        position: 'absolute', left: rect.x - pad, top: rect.y - pad * 0.6, width: (rect.w + pad * 2) * p, height: rect.h + pad * 1.2,
        background: color, borderRadius: 4, opacity: o, pointerEvents: 'none',
      }}
    />
  );
};

/** Dims everything outside one area, so the eye goes there. */
const Spotlight: React.FC<{ rect: Rect; at: number; out?: number; amount?: number; radius?: number }> = ({ rect, at, out, amount = 0.55, radius = 12 }) => {
  const f = useCurrentFrame();
  const o = prog(f, at, at + 8, quadOut) * (out !== undefined ? 1 - prog(f, out, out + 8) : 1);
  if (o <= 0) return null;
  return (
    <div
      style={{
        // a 4000-unit border instead of a spread shadow, which the exporter cannot draw
        position: 'absolute', left: rect.x - 4000, top: rect.y - 4000, width: rect.w, height: rect.h, borderRadius: radius + 4000,
        border: `4000px solid rgba(0,0,0,${amount * o})`, boxSizing: 'content-box', pointerEvents: 'none',
      }}
    />
  );
};

/** A soft ring where a click lands. */
const ClickRing: React.FC<{ x: number; y: number; at: number; color?: string }> = ({ x, y, at, color = 'rgba(255,255,255,0.9)' }) => {
  const f = useCurrentFrame();
  const t = f - at;
  if (t < 0 || t > 14) return null;
  const p = cubicOut(t / 14);
  const r = 8 + p * 26;
  return <div style={{ position: 'absolute', left: x - r, top: y - r, width: r * 2, height: r * 2, borderRadius: r, border: `2px solid ${color}`, opacity: 1 - p, pointerEvents: 'none' }} />;
};

// ---- Desktop.tsx ----
// The whole Mac: wallpaper, windows, marks, menu bar, Dock and pointer, in that order from back to
// front, on the virtual screen. Wrap it in a Camera to frame it.

type DesktopProps = {
  wallpaper?: WallpaperName | string;
  /** The app in front: names the menu bar. */
  app?: string;
  time?: string;
  menuBar?: boolean;
  dock?: DockProps | false;
  cursor?: CursorKey[];
  /** Highlights, spotlights and click rings: drawn over the windows, under the menu bar and Dock. */
  overlays?: React.ReactNode;
  children?: React.ReactNode;
};

const Desktop: React.FC<DesktopProps> = ({ wallpaper = 'ember', app = 'Finder', time, menuBar = true, dock = {}, cursor, overlays, children }) => (
  <div style={{ position: 'absolute', left: 0, top: 0, width: SCREEN.w, height: SCREEN.h, overflow: 'hidden' }}>
    <Wallpaper name={wallpaper} />
    {children}
    {overlays}
    {menuBar ? <MenuBar app={app} time={time} /> : null}
    {dock !== false ? <Dock {...dock} /> : null}
    {cursor ? <Cursor keys={cursor} /> : null}
  </div>
);

// ---- apps/Chrome.tsx ----
// Google Chrome in dark mode: tab strip with the traffic lights, toolbar, omnibox. The page is a
// real capture of the site (scripts/capture.mjs, 4x for a 4K video) that scrolls, or any
// children. The URL types into the omnibox.

const C = {
  frame: '#1F2023',
  frameInactive: '#2A2B2E',
  tab: '#3A3B3F',
  toolbar: '#3A3B3F',
  omni: '#28292C',
  text: '#E8EAED',
  dim: '#9AA0A6',
  blue: '#8AB4F8',
};

type ChromeTab = { title: string; favicon?: React.ReactNode };

const TAB_H = 46;
const TOOL_H = 50;
const CHROME_TOP = TAB_H + TOOL_H;

type ChromeProps = Omit<WindowProps, 'titlebar' | 'children'> & {
  tabs?: ChromeTab[];
  activeTab?: number;
  /** The address. Shown whole unless `typeUrl` types it in. */
  url?: string;
  typeUrl?: { at: number; opts?: TypeOpts };
  /** Frame Return is pressed: the page loads from here. Without it the page is already there. */
  go?: number;
  /** A captured page: image, its CSS width when captured, and scroll keys in page px. */
  page?: { src: string; width: number; scroll?: Key<number>[] };
  /** The letter on the profile button. */
  profile?: string;
  children?: React.ReactNode;
};

/** A plain favicon: the tab title's first letter. Pass `favicon` on a tab for a real one. */
const Favicon: React.FC<{ letter?: string; color?: string }> = ({ letter = '•', color = '#F2B33D' }) => (
  <div style={{ width: 18, height: 18, borderRadius: 5, background: '#111', color, font: `700 12px/18px ${SANS}`, textAlign: 'center' }}>{letter}</div>
);

const Chrome: React.FC<ChromeProps> = ({ tabs = [{ title: 'New Tab' }], activeTab = 0, url = '', typeUrl, go, page, profile = 'A', children, active = true, ...win }) => {
  const f = useCurrentFrame();
  const r: Rect = win.rect;
  const t = typeUrl ? typed(url, f, typeUrl.at, typeUrl.opts) : { shown: url, typing: false, done: true };
  const editing = typeUrl && f >= typeUrl.at - 6 && (go === undefined || f < go);
  const loading = go !== undefined && f >= go && f < go + 22;
  const loaded = go === undefined || f >= go + 8;
  const pageO = go === undefined ? 1 : prog(f, go + 6, go + 16);
  const [host, ...rest] = (t.shown || '').split('/');
  const path = rest.length ? `/${rest.join('/')}` : '';
  return (
    <Window {...win} active={active} titlebar="none" bg="#FFFFFF">
      {/* tab strip */}
      <div style={{ position: 'absolute', left: 0, right: 0, top: 0, height: TAB_H, background: active ? C.frame : C.frameInactive }}>
        <Lights active={active} y={TAB_H / 2 + 1} />
        <div style={{ position: 'absolute', left: 92, bottom: 0, display: 'flex', alignItems: 'flex-end' }}>
          {tabs.map((tab, i) => {
            const on = i === activeTab;
            return (
              <div
                key={i}
                style={{
                  position: 'relative', width: 250, height: 36, marginRight: 2, padding: '0 12px', display: 'flex', alignItems: 'center', gap: 10,
                  background: on ? C.tab : 'transparent', borderRadius: '10px 10px 0 0',
                  font: `500 14px/1 ${SANS}`, color: on ? C.text : C.dim,
                }}
              >
                {on && loading ? (
                  <svg width="18" height="18" viewBox="0 0 18 18" style={{ transform: `rotate(${f * 24}deg)` }}>
                    <path d="M9 2 A7 7 0 1 1 2 9" fill="none" stroke={C.blue} strokeWidth="2.2" strokeLinecap="round" />
                  </svg>
                ) : (
                  tab.favicon ?? (tab.title === 'New Tab' ? <Glyph name="doc" size={16} color={C.dim} /> : <Favicon letter={tab.title.trim()[0]?.toUpperCase()} />)
                )}
                <span style={{ flex: 1, whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'clip' }}>{tab.title}</span>
                <Glyph name="close" size={14} color={C.dim} />
              </div>
            );
          })}
          <div style={{ height: 36, width: 34, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
            <Glyph name="plus" size={16} color={C.dim} />
          </div>
        </div>
      </div>
      {/* toolbar */}
      <div style={{ position: 'absolute', left: 0, right: 0, top: TAB_H, height: TOOL_H, background: C.toolbar, display: 'flex', alignItems: 'center', gap: 18, padding: '0 16px' }}>
        <Glyph name="back" size={18} color={C.text} />
        <Glyph name="forward" size={18} color={C.dim} />
        <Glyph name="reload" size={18} color={C.text} />
        <div
          style={{
            flex: 1, height: 36, borderRadius: 18, background: editing ? '#1F2023' : C.omni, display: 'flex', alignItems: 'center', gap: 12, padding: '0 16px',
            ...(editing ? ring(2, C.blue) : {}),
          }}
        >
          <Glyph name={editing ? 'search' : 'tune'} size={16} color={C.dim} />
          <span style={{ font: `400 16px/1 ${SANS}`, color: C.text, whiteSpace: 'pre' }}>
            {host}
            <span style={{ color: editing ? C.text : C.dim }}>{path}</span>
            {editing && caretOn(f, t.typing) ? <span style={{ display: 'inline-block', width: 1.6, height: 19, marginLeft: 1, background: C.text, verticalAlign: -4 }} /> : null}
          </span>
          <div style={{ flex: 1 }} />
          <Glyph name="star" size={16} color={C.dim} />
        </div>
        <Glyph name="puzzle" size={18} color={C.dim} />
        <div style={{ width: 26, height: 26, borderRadius: 13, background: 'linear-gradient(135deg,#D67134,#7A3418)', color: '#fff', font: `600 13px/26px ${SANS}`, textAlign: 'center' }}>{profile}</div>
        <Glyph name="dots" size={18} color={C.dim} />
      </div>
      {/* page */}
      <div style={{ position: 'absolute', left: 0, right: 0, top: CHROME_TOP, bottom: 0, overflow: 'hidden', background: '#0A0A0A' }}>
        {/* a new window's New Tab page, cleared when the site starts to paint */}
        {go !== undefined && f < go + 6 ? <NewTabPage /> : null}
        {loaded && page ? (
          <Pic
            src={page.src}
            style={{
              position: 'absolute', left: 0, top: 0, width: r.w,
              transform: `translateY(${-(page.scroll ? track(f, page.scroll) : 0) * (r.w / page.width)}px)`,
              opacity: pageO,
            }}
          />
        ) : null}
        {loaded && !page ? <div style={{ position: 'absolute', inset: 0, opacity: pageO }}>{children}</div> : null}
        {loading ? (
          <div style={{ position: 'absolute', left: 0, top: 0, height: 3, width: `${prog(f, go!, go! + 20, (x) => 1 - Math.pow(1 - x, 3)) * 100}%`, background: C.blue }} />
        ) : null}
      </div>
    </Window>
  );
};

/** Chrome's New Tab page in dark mode: the search box and a row of shortcuts. */
const NewTabPage: React.FC<{ shortcuts?: string[] }> = ({ shortcuts = ['Notion', 'YouTube', 'GitHub', 'Claude', 'Figma'] }) => (
  <div style={{ position: 'absolute', inset: 0, background: '#202124', display: 'flex', flexDirection: 'column', alignItems: 'center', paddingTop: '22%' }}>
    <div style={{ width: 580, height: 48, borderRadius: 24, background: '#303134', display: 'flex', alignItems: 'center', gap: 14, padding: '0 20px', boxSizing: 'border-box', font: `400 16px/1 ${SANS}`, color: C.dim }}>
      <Glyph name="search" size={18} color={C.dim} />
      Search Google or type a URL
      <div style={{ flex: 1 }} />
      <Glyph name="mic" size={18} color={C.dim} />
    </div>
    <div style={{ display: 'flex', gap: 30, marginTop: 36 }}>
      {shortcuts.map((s) => (
        <div key={s} style={{ width: 92, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 10 }}>
          <div style={{ width: 52, height: 52, borderRadius: 26, background: '#303134', display: 'flex', alignItems: 'center', justifyContent: 'center', font: `600 18px/1 ${SANS}`, color: C.text }}>{s[0]}</div>
          <span style={{ font: `400 13px/1.2 ${SANS}`, color: C.text }}>{s}</span>
        </div>
      ))}
    </div>
  </div>
);

/** Where a point of the captured page lands on screen (to aim highlights and the cursor). */
const pageToScreen = (rect: Rect, page: { width: number }, px: number, py: number, scrollY = 0) => {
  const k = rect.w / page.width;
  return { x: rect.x + px * k, y: rect.y + CHROME_TOP + (py - scrollY) * k, k };
};

// ---- apps/ClaudeCode.tsx ----
// Claude Code in a macOS Terminal window. Laid out like the real thing: the header with the mascot
// drawn the way a terminal draws block characters, the transcript flowing down with the input box
// right after it (it only pins to the bottom once the screen is full), tool calls with their ⎿
// results, the spinner with its verb, and the permission-mode line. Wrapping is computed, not
// measured, so the scroll is exact on every frame.

const K = {
  bg: '#161616',
  fg: '#E8E8E8',
  dim: '#8C8C8C',
  faint: '#5C5C5C',
  orange: '#D77757',
  green: '#4EBA65',
  red: '#FF6B80',
  purple: '#AF87FF',
  userBg: 'rgba(255,255,255,0.075)',
};

type CCEntry =
  | { type: 'user'; at: number; text: string }
  | { type: 'say'; at: number; text: string; wps?: number }
  | { type: 'tool'; at: number; name: string; arg: string; result?: string[]; doneAt?: number; error?: boolean }
  | { type: 'todos'; at: number; items: { text: string; doneAt?: number }[] }
  | { type: 'think'; at: number; until: number; verb?: string; tokens?: number };

type CCPrompt = { text: string; at: number; submit?: number; opts?: TypeOpts };

type ClaudeCodeProps = Omit<WindowProps, 'children' | 'titlebar'> & {
  dir?: string;
  model?: string;
  plan?: string;
  version?: string;
  entries?: CCEntry[];
  /** Prompts typed into the input box; each one moves into the transcript when submitted. */
  prompts?: CCPrompt[];
  placeholder?: string;
  mode?: string;
  fontSize?: number;
};

type Seg = { t: string; c?: string; b?: boolean; strike?: boolean };
type Row = { segs: Seg[]; bg?: string; kind?: 'mascot'; mascotRow?: number; bullet?: string; blink?: boolean; elbow?: boolean; box?: 'done' | 'todo'; spinner?: boolean; play?: boolean };

function wrap(text: string, cols: number): string[] {
  const out: string[] = [];
  for (const para of text.split('\n')) {
    let line = '';
    for (const word of para.split(/(\s+)/)) {
      if (!word) continue;
      if ((line + word).length > cols && line.trim()) {
        out.push(line.replace(/\s+$/, ''));
        line = word.trimStart();
      } else line += word;
    }
    out.push(line);
  }
  return out;
}

// The spinner glyph (a dot, ✢ ✳ ✶ ✻ ✽ and back), drawn so no emoji font can swap it in.
const SPIN: [number, number][] = [[4, 0.18], [4, 0.6], [8, 0.62], [6, 0.8], [8, 0.9], [12, 0.95], [8, 0.9], [6, 0.8], [8, 0.62], [4, 0.6]];
const Spinner: React.FC<{ f: number; size: number; color: string }> = ({ f, size, color }) => {
  const [n, len] = SPIN[Math.floor(f / 3) % SPIN.length];
  return (
    <svg width={size} height={size} viewBox="-10 -10 20 20" style={{ position: 'absolute', left: 0, top: '50%', marginTop: -size / 2 }}>
      {Array.from({ length: n }, (_, i) => {
        const a = (i / n) * Math.PI * 2 + Math.PI / 2;
        return <line key={i} x1={0} y1={0} x2={Math.cos(a) * 8 * len} y2={Math.sin(a) * 8 * len} stroke={color} strokeWidth={2.4} strokeLinecap="round" />;
      })}
    </svg>
  );
};

const ClaudeCode: React.FC<ClaudeCodeProps> = ({
  dir = '~/projects/app', model = 'Opus 5.5', plan = 'Claude Max', version = 'v2.1.301', entries = [], prompts = [],
  placeholder = 'Try "write a test for app.ts"', mode = 'accept edits on', fontSize = 17, title, ...win
}) => {
  const f = useCurrentFrame();
  const lineH = Math.round(fontSize * 1.32);
  const charW = fontSize * MONO_ADVANCE;
  const padX = 22;
  const titleH = win.titleH ?? 40;
  const cols = Math.floor((win.rect.w - padX * 2) / charW);
  const viewH = win.rect.h - titleH - 16;

  // the transcript at this frame: given entries, plus each submitted prompt as a user entry
  const all: CCEntry[] = [...entries, ...prompts.filter((p) => p.submit !== undefined).map((p) => ({ type: 'user' as const, at: p.submit!, text: p.text }))]
    .filter((e) => f >= e.at)
    .sort((a, b) => a.at - b.at);

  const rows: Row[] = [];
  const short = dir;
  rows.push({ kind: 'mascot', mascotRow: 0, segs: [{ t: ' '.repeat(11) }, { t: 'Claude Code', b: true, c: K.fg }, { t: ` ${version}`, c: K.dim }] });
  rows.push({ kind: 'mascot', mascotRow: 1, segs: [{ t: ' '.repeat(11) }, { t: `${model} - ${plan}`, c: K.dim }] });
  rows.push({ kind: 'mascot', mascotRow: 2, segs: [{ t: ' '.repeat(11) }, { t: short, c: K.dim }] });
  rows.push({ segs: [] });

  for (const e of all) {
    if (e.type === 'user') {
      wrap(e.text, cols - 4).forEach((l, i) => rows.push({ bg: K.userBg, segs: [{ t: i ? '  ' : '> ', c: K.dim }, { t: l, c: K.fg }] }));
    } else if (e.type === 'say') {
      const s = streamed(e.text, f, e.at, e.wps ?? 26);
      wrap(s.shown, cols - 4).forEach((l, i) => rows.push({ bullet: i ? undefined : K.fg, segs: [{ t: '  ' }, { t: l, c: K.fg }] }));
    } else if (e.type === 'tool') {
      const done = e.doneAt === undefined || f >= e.doneAt;
      rows.push({ bullet: done ? (e.error ? K.red : K.green) : K.fg, blink: !done, segs: [{ t: '  ' }, { t: e.name, b: true, c: K.fg }, { t: `(${e.arg})`, c: K.fg }] });
      if (done && e.result) e.result.forEach((l, i) => rows.push({ elbow: i === 0, segs: [{ t: '     ' }, { t: l, c: e.error ? K.red : K.dim }] }));
      if (!done) rows.push({ elbow: true, segs: [{ t: '     ' }, { t: 'Running...', c: K.dim }] });
    } else if (e.type === 'todos') {
      rows.push({ bullet: K.green, segs: [{ t: '  ' }, { t: 'Update Todos', b: true, c: K.fg }] });
      e.items.forEach((it, i) => {
        const d = it.doneAt !== undefined && f >= it.doneAt;
        rows.push({ elbow: i === 0, box: d ? 'done' : 'todo', segs: [{ t: '       ' }, { t: it.text, c: d ? K.dim : K.fg, strike: d }] });
      });
    } else if (e.type === 'think') {
      if (f >= e.until) continue;
      const secs = Math.max(1, Math.floor((f - e.at) / 30));
      const tok = ((e.tokens ?? 2400) * Math.min(1, (f - e.at) / Math.max(1, e.until - e.at))) / 1000;
      rows.push({ spinner: true, segs: [{ t: '  ' }, { t: `${e.verb ?? 'Cogitating'}...`, c: K.orange }, { t: ` (${secs}s - ${tok.toFixed(1)}k tokens - esc to interrupt)`, c: K.dim }] });
    }
    rows.push({ segs: [] });
  }

  // the input box, right after the transcript
  const live = prompts.find((p) => f >= p.at && (p.submit === undefined || f < p.submit));
  const t = live ? typed(live.text, f, live.at, live.opts) : { shown: '', typing: false, done: false };
  const inputLines = live && t.shown ? wrap(t.shown, cols - 4) : [''];
  rows.push({ segs: [{ t: '─'.repeat(cols), c: K.faint }] });
  inputLines.forEach((l, i) =>
    rows.push({ segs: [{ t: i ? '  ' : '> ', c: K.fg }, ...(live && t.shown ? [{ t: l, c: K.fg }] : [{ t: placeholder, c: K.faint }])] }),
  );
  const caretRow = rows.length - 1;
  const caretCol = 2 + (live && t.shown ? inputLines[inputLines.length - 1].length : 0);
  rows.push({ segs: [{ t: '─'.repeat(cols), c: K.faint }] });
  rows.push({ play: true, segs: [{ t: '     ' }, { t: mode, c: K.purple }, { t: ' (shift+tab to cycle)', c: K.dim }] });

  const total = rows.length * lineH;
  const scroll = Math.max(0, total - viewH);
  const showCaret = caretOn(f, t.typing);

  return (
    <Window {...win} title={title ?? `${dir.split('/').pop()} - claude - ${cols}x${Math.floor(viewH / lineH)}`} titlebar="standard" bg={K.bg}>
      <div style={{ position: 'absolute', left: padX, top: 10 - scroll, right: padX, font: `400 ${fontSize}px/${lineH}px ${MONO}`, color: K.fg, whiteSpace: 'pre' }}>
        {rows.map((r, i) => (
          <div key={i} style={{ position: 'relative', height: lineH, background: r.bg, marginLeft: r.bg ? -6 : 0, paddingLeft: r.bg ? 6 : 0 }}>
            {r.kind === 'mascot' ? <MascotRow row={r.mascotRow!} cw={charW} lh={lineH} /> : null}
            {r.bullet ? (
              <span style={{ position: 'absolute', left: charW * 0.5 - fontSize * 0.27, top: lineH / 2 - fontSize * 0.27, width: fontSize * 0.54, height: fontSize * 0.54, borderRadius: fontSize, background: r.bullet, opacity: r.blink ? (Math.floor(f / 9) % 2 ? 0.25 : 1) : 1 }} />
            ) : null}
            {r.elbow ? (
              <span style={{ position: 'absolute', left: charW * 2.4, top: 0, width: charW * 1.2, height: lineH * 0.55, borderLeft: `1.5px solid ${K.dim}`, borderBottom: `1.5px solid ${K.dim}` }} />
            ) : null}
            {r.box ? (
              <span style={{ position: 'absolute', left: charW * 5.1, top: lineH / 2 - fontSize * 0.38, width: fontSize * 0.76, height: fontSize * 0.76, border: `1.5px solid ${r.box === 'done' ? K.dim : K.fg}`, borderRadius: 2 }}>
                {r.box === 'done' ? <svg viewBox="0 0 10 10" style={{ position: 'absolute', inset: 0 }}><path d="M2 2 L8 8 M8 2 L2 8" stroke={K.dim} strokeWidth="1.4" /></svg> : null}
              </span>
            ) : null}
            {r.spinner ? <Spinner f={f} size={fontSize * 0.95} color={K.orange} /> : null}
            {r.play ? (
              <svg width={charW * 2} height={lineH} viewBox="0 0 20 20" preserveAspectRatio="xMinYMid meet" style={{ position: 'absolute', left: charW * 2, top: 0 }}>
                <path d="M2 6 L8 10 L2 14 Z M10 6 L16 10 L10 14 Z" fill={K.purple} />
              </svg>
            ) : null}
            {r.segs.map((s, j) => (
              <span key={j} style={{ color: s.c, fontWeight: s.b ? 700 : 400, textDecoration: s.strike ? 'line-through' : undefined }}>{s.t}</span>
            ))}
            {i === caretRow && showCaret ? (
              <span style={{ position: 'absolute', left: (r.bg ? 6 : 0) + caretCol * charW, top: 1, width: charW, height: lineH - 2, background: K.fg, opacity: 0.92 }} />
            ) : null}
          </div>
        ))}
      </div>
    </Window>
  );
};

// The mascot as a terminal draws it: block characters filled cell by cell, quadrant by quadrant.
const MASCOT = [' ▐▛███▜▌', '▝▜█████▛▘', '  ▘▘ ▝▝'];
const QUAD: Record<string, [number, number, number, number]> = {
  '█': [1, 1, 1, 1], '▐': [0, 1, 0, 1], '▌': [1, 0, 1, 0], '▛': [1, 1, 1, 0], '▜': [1, 1, 0, 1], '▝': [0, 1, 0, 0], '▘': [1, 0, 0, 0], ' ': [0, 0, 0, 0],
};

const MascotRow: React.FC<{ row: number; cw: number; lh: number }> = ({ row, cw, lh }) => {
  const chars = [...MASCOT[row]];
  return (
    <svg width={cw * 10} height={lh} style={{ position: 'absolute', left: 0, top: 0, overflow: 'visible' }} shapeRendering="crispEdges">
      {chars.flatMap((ch, i) => {
        const q = QUAD[ch] ?? QUAD[' '];
        const hw = cw / 2;
        const hh = lh / 2;
        return q.map((on, k) => (on ? <rect key={`${i}-${k}`} x={i * cw + (k % 2) * hw} y={Math.floor(k / 2) * hh} width={hw + 0.4} height={hh + 0.4} fill={K.orange} /> : null));
      })}
    </svg>
  );
};

// ---- scene: Chrome opens subclip.app, then Claude Code adds captions with Subclip ----
// The worked example for Subclip. Copy it, keep its layout (where, when, pointer, camera, JSX) and
// swap in the user's real page captures, prompts and replies. 16 s at 30 fps = 480 frames.

// ---- where things are (virtual screen, 1920 x 1080 units) ----
const CHR: Rect = { x: 260, y: 70, w: 1400, h: 860 };
const CC: Rect = { x: 360, y: 150, w: 1180, h: 720 };
/** 9:16 only: narrower windows so a 600-unit crop shows whole lines. */
const CHR_P: Rect = { x: 560, y: 60, w: 820, h: 900 };
const CC_P: Rect = { x: 660, y: 190, w: 600, h: 620 };

const PAGE_W = 1440; // the capture's CSS width (capture.mjs prints it)

// ---- when things happen (absolute frames) ----
const URL_TEXT = 'subclip.app';
const PROMPT = 'add captions to my video with Subclip';
const T = { chrome: 24, url: 58, terminal: 236, prompt: 256 };
const GO = T.url + typeFrames(URL_TEXT) + 8;
const SUBMIT = T.prompt + typeFrames(PROMPT, { cps: 17 }) + 8;
const FRONT: [number, string][] = [[0, 'Finder'], [T.chrome, 'Chrome'], [T.terminal, 'Terminal']];
const frontAt = (f: number) => FRONT.filter(([at]) => f >= at).pop()![1];

/** A 9:16 crop that fills the frame: w units wide, centred on (cx, cy), kept on the screen. */
const P = (f: number, cx: number, cy: number, w = 600, extra: Partial<CamKey> = {}): CamKey => {
  const h = (w * 16) / 9;
  const x = Math.max(0, Math.min(1920 - w, cx - w / 2));
  const y = Math.max(0, Math.min(1080 - h, cy - h / 2));
  return { f, x, y, w, h, fit: 'cover', ...extra };
};

type SceneProps = {
  portrait?: boolean;
  /** Library URL of the captured page (list_editor_assets). */
  pageSrc?: string;
  layerWidth?: number;
  layerHeight?: number;
  /** false stops the camera's slow drift. */
  drift?: boolean;
  /** Your own icons by name (chrome, chrome-logo, apple...), as library URLs. */
  icons?: Record<string, string>;
  /** Pictures for Blender and Resolve by name (viewport, clip0 to clip3), as library URLs. */
  media?: Record<string, string>;
};

export default function DesktopKitScene({ portrait = false, pageSrc, layerWidth, layerHeight, drift = true, icons, media }: SceneProps) {
  Object.assign(DESK_ICONS, icons ?? {});
  Object.assign(DESK_MEDIA, media ?? {});
  const f = useCurrentFrame();
  const front = frontAt(f);
  const chr = portrait ? CHR_P : CHR;
  const cc = portrait ? CC_P : CC;
  const dock = { chrome: dockIcon('chrome'), terminal: dockIcon('terminal') };
  const omni = { x: chr.x + 200, y: chr.y + TAB_H + TOOL_H / 2 };
  const head = pageToScreen(chr, { width: PAGE_W }, 70, 190); // the hero headline on the capture
  const k = chr.w / PAGE_W;

  // ---- the pointer: it travels to what gets clicked and arrives before the click ----
  const cursor: CursorKey[] = [
    { f: 0, x: 1300, y: 640 },
    { f: T.chrome, x: dock.chrome.cx, y: dock.chrome.cy - 6, click: true },
    { f: T.url - 4, x: omni.x, y: omni.y, click: true, kind: 'text' },
    { f: GO + 14, x: chr.x + chr.w * 0.72, y: chr.y + chr.h * 0.6 },
    { f: T.terminal, x: dock.terminal.cx, y: dock.terminal.cy - 6, click: true },
    { f: T.prompt - 2, x: cc.x + cc.w * 0.7, y: cc.y + cc.h * 0.55, kind: 'text' },
  ];
  const clicks = cursor.filter((c) => c.click);

  // ---- the camera: one key list per format, one move per beat ----
  const LAND: CamKey[] = [
    { f: 0, x: 160, y: 90, w: 1600, tiltY: 3 },
    { f: T.chrome - 4, x: 0, y: 0, w: 1920 },
    { f: T.chrome + 22, x: 230, y: 40, w: 1460, tiltY: -2 },
    { f: T.url + 6, x: 250, y: 60, w: 900, tiltY: -5, tiltX: 2 },
    { f: GO, x: 250, y: 60, w: 940, tiltY: -4, tiltX: 2 },
    { f: GO + 26, x: 250, y: 120, w: 1100, tiltY: -3 },
    { f: GO + 70, x: 250, y: 120, w: 1100, tiltY: -2 },
    { f: GO + 100, x: 230, y: 40, w: 1460, tiltY: -2 },
    { f: T.terminal - 10, x: 0, y: 0, w: 1920 },
    { f: T.prompt + 4, x: 360, y: 150, w: 1000, tiltY: 3 },
    { f: T.prompt + 24, x: 360, y: 150, w: 760, tiltY: 4, tiltX: 2 },
    { f: SUBMIT, x: 360, y: 150, w: 780, tiltY: 4, tiltX: 2 },
    { f: SUBMIT + 34, x: 360, y: 150, w: 1000, tiltY: 3 },
    { f: 446, x: 350, y: 150, w: 1060, tiltY: 2 },
    { f: 479, x: -40, y: -20, w: 2000, tiltX: 4, tiltY: -5 },
  ];
  const PORT: CamKey[] = [
    P(0, 1100, 560, 640),
    P(T.chrome - 4, dock.chrome.cx, 760),
    P(T.chrome + 22, chr.x + 300, 420),
    P(T.url + 6, omni.x + 60, omni.y + 160, 480),
    P(GO, omni.x + 60, omni.y + 170, 500),
    P(GO + 26, head.x + 230 * k, head.y + 120, 560),
    P(GO + 70, head.x + 230 * k, head.y + 140, 560),
    P(GO + 100, chr.x + 300, 520, 600),
    P(T.terminal - 10, dock.terminal.cx, 760),
    P(T.prompt + 4, cc.x + cc.w / 2, 500, 600),
    P(SUBMIT + 34, cc.x + cc.w / 2, 520, 600),
    P(446, cc.x + cc.w / 2, 520, 600),
    // 9:16 stays flat: in Subclip's renderer any perspective tilt blanked portrait frames.
    P(479, cc.x + cc.w / 2, 500, 560),
  ];

  return (
    <AbsoluteFill style={{ background: '#FFFFFF' }}>
      <Camera keys={portrait ? PORT : LAND} bg="#FFFFFF" drift={drift} size={layerWidth && layerHeight ? { w: layerWidth, h: layerHeight } : undefined}>
        <Desktop
          wallpaper="cloud"
          app={front}
          time="Thu 10 Dec  18:40"
          dock={{
            running: { finder: true, chrome: T.chrome + 4, terminal: T.terminal + 4 },
            bounce: { chrome: T.chrome, terminal: T.terminal },
            bounces: 1,
            label: { chrome: [T.chrome - 18, T.chrome + 2], terminal: [T.terminal - 18, T.terminal + 2] },
            press: { chrome: T.chrome, terminal: T.terminal },
          }}
          cursor={cursor}
          overlays={
            <>
              {clicks.map((c) => <ClickRing key={c.f} x={c.x} y={c.y} at={c.f} color="rgba(21,53,146,0.9)" />)}
              <Highlight rect={{ x: head.x, y: head.y, w: 540 * k, h: 120 * k }} at={GO + 34} out={GO + 92} color="rgba(38,201,213,0.30)" />
            </>
          }
        >
          <Chrome
            rect={chr}
            active={front === 'Chrome'}
            open={{ at: T.chrome + 4, from: { x: dock.chrome.cx, y: dock.chrome.cy } }}
            tabs={[{ title: f < GO + 8 ? 'New Tab' : 'Subclip: AI Video Editor' }]}
            url={URL_TEXT}
            typeUrl={{ at: T.url }}
            go={GO}
            profile="S"
            page={pageSrc ? { src: pageSrc, width: PAGE_W, scroll: [{ f: GO + 96, v: 0 }, { f: GO + 140, v: 900 }, { f: T.terminal - 6, v: 1700 }] } : undefined}
          />
          <ClaudeCode
            rect={cc}
            active={front === 'Terminal'}
            open={{ at: T.terminal + 4, from: { x: dock.terminal.cx, y: dock.terminal.cy } }}
            dir="~/videos/launch"
            fontSize={portrait ? 16 : 17}
            prompts={[{ text: PROMPT, at: T.prompt, submit: SUBMIT, opts: { cps: 17 } }]}
            entries={[
              { type: 'think', at: SUBMIT + 2, until: SUBMIT + 26, verb: 'Thinking', tokens: 900 },
              { type: 'say', at: SUBMIT + 26, text: "I'll transcribe launch.mp4 locally in Subclip, then add the default captions." },
              { type: 'tool', at: SUBMIT + 44, name: 'subclip:transcribe_project', arg: 'launch.mp4, local', result: ['Transcript ready'], doneAt: SUBMIT + 74 },
              { type: 'tool', at: SUBMIT + 80, name: 'subclip:apply_dynamic_caption_preset', arg: 'default', result: ['Captions added to the timeline'], doneAt: SUBMIT + 104 },
              { type: 'say', at: SUBMIT + 110, text: 'Done. Your captions are on the timeline in Subclip, ready to check.' },
            ]}
          />
        </Desktop>
      </Camera>
    </AbsoluteFill>
  );
}
