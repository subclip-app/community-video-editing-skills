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
