# Dolly zoom blockout as a three.js layer

Written by Subclip. This is the layer we used for our own test: Melika Zaghari's dolly zoom numbers (camera 3.12 m to 1.26 m, lens 74 mm to 29 mm) rebuilt as a grey three.js scene. Paste it into a Subclip Remotion layer with `add_runtime_layer` (`kind: "remotion"`, full frame, `intrinsicWidth` 1080, `intrinsicHeight` 1920), then check frames with `view_frame`.

## Props

| Prop | Default | What it does |
| --- | --- | --- |
| `mode` | `pov` | `pov` renders through the shot camera (the motion reference). `rig` renders a side view with the camera body, its frustum and the cyan path, like a Blender viewport. |
| `moveSeconds` | 5 | Length of the move. |
| `startDistance`, `endDistance` | 3.12, 1.26 | Camera distance to her in meters. |
| `startLens`, `endLens` | 74, 29 | Focal length in mm. |
| `sensorMm` | 36 | Sensor width. The lens is applied to the long side of the frame, like Blender's default sensor fit. |
| `showReadout` | true | Seconds counter and lens readout. Turn it off for the file you give to the video model. |

## The math

- Field of view from a focal length: `fov = 2 * atan(sensorMm / 2 / lens)` on the long side of the frame. On a 9:16 frame that is the vertical field of view three.js wants.
- Dolly zoom: the subject keeps its size when `distance / lens` stays the same. Her numbers give 3.12 / 74 = 0.0422 and 1.26 / 29 = 0.0434, nearly constant, so the layer moves the distance with an ease and derives the lens from it.
- Everything is driven by `useCurrentFrame()`, so every frame renders the same way in preview and export.

## Source

```tsx
import React, {useMemo} from 'react';
import {AbsoluteFill, Easing, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import * as THREE from 'three';

type Props = {
  mode?: 'pov' | 'rig';
  moveSeconds?: number;
  startDistance?: number;
  endDistance?: number;
  startLens?: number;
  endLens?: number;
  sensorMm?: number;
  showReadout?: boolean;
  label?: string;
  layerWidth?: number;
  layerHeight?: number;
};

// Deterministic pseudo random from an index.
const rnd = (i: number) => {
  const x = Math.sin(i * 12.9898 + 78.233) * 43758.5453;
  return x - Math.floor(x);
};

const EYE = 1.22;

export default function DollyZoomBlockout({
  mode = 'pov',
  moveSeconds = 5,
  startDistance = 3.12,
  endDistance = 1.26,
  startLens = 74,
  endLens = 29,
  sensorMm = 36,
  showReadout = true,
  label = '',
  layerWidth = 1080,
  layerHeight = 1920,
}: Props) {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps;
  const p = interpolate(t, [0, moveSeconds], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: Easing.inOut(Easing.cubic),
  });
  const distance = startDistance + (endDistance - startDistance) * p;
  // Keep the subject the same size: lens follows distance (her numbers give a near constant ratio).
  const k0 = startLens / startDistance;
  const k1 = endLens / endDistance;
  const lens = distance * (k0 + (k1 - k0) * p);
  const w = layerWidth;
  const h = layerHeight;
  const aspect = w / h;
  // Blender sensor fit Auto: the 36 mm sensor spans the longer side (height on 9:16).
  const longSideFov = 2 * Math.atan(sensorMm / 2 / lens);
  const vFov = aspect < 1 ? longSideFov : 2 * Math.atan(Math.tan(longSideFov / 2) / aspect);

  const shotCam = useMemo(() => new THREE.PerspectiveCamera(30, aspect, 0.01, 200), []);
  const rigCam = useMemo(() => new THREE.PerspectiveCamera(32, aspect, 0.01, 200), []);
  shotCam.fov = THREE.MathUtils.radToDeg(vFov);
  shotCam.aspect = aspect;
  shotCam.position.set(0, EYE, distance);
  // Aim a little below the eyes so the head sits in the upper third, like her shot.
  shotCam.lookAt(0, EYE - 0.28, 0);
  shotCam.updateProjectionMatrix();
  rigCam.aspect = aspect;
  rigCam.fov = 40;
  rigCam.position.set(5.6, 3.8, 1.9);
  rigCam.lookAt(0, 0.7, 1.5);
  rigCam.updateProjectionMatrix();
  const cam = mode === 'rig' ? rigCam : shotCam;

  const flowers = useMemo(() => {
    const out: {x: number; z: number; hgt: number; r: number}[] = [];
    let i = 0;
    // Two banks behind her, rows from 0.8 m to 7 m back, plus a few at her sides.
    for (let row = 0; row < 26; row++) {
      const z = -0.6 - row * 0.26;
      const spread = 0.9 + row * 0.33;
      const count = 8 + row * 2;
      for (let c = 0; c < count; c++) {
        i++;
        const side = c % 2 === 0 ? -1 : 1;
        const x = side * (0.28 + rnd(i) * spread);
        out.push({x, z: z + (rnd(i + 99) - 0.5) * 0.2, hgt: 0.55 + rnd(i + 7) * 0.45, r: 0.045 + rnd(i + 3) * 0.03});
      }
    }
    for (let s = 0; s < 18; s++) {
      i++;
      const side = s % 2 === 0 ? -1 : 1;
      out.push({x: side * (0.55 + rnd(i) * 1.6), z: -0.4 + rnd(i + 5) * 1.0, hgt: 0.35 + rnd(i + 2) * 0.3, r: 0.045});
    }
    return out;
  }, []);

  const grey = '#b9bcc2';
  const dark = '#8d9097';
  const camGizmoZ = distance;
  const secs = (Math.floor(t * 10) / 10).toFixed(1);

  return (
    <AbsoluteFill style={{backgroundColor: '#d9dbe0'}}>
      <ThreeCanvas width={w} height={h} camera={cam} gl={{preserveDrawingBuffer: true, antialias: true}}>
        <color attach="background" args={['#d9dbe0']} />
        <hemisphereLight args={['#ffffff', '#7d8088', 1.4]} />
        <directionalLight position={[3, 6, 4]} intensity={1.6} />
        {/* ground */}
        <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, -2]}>
          <planeGeometry args={[40, 40]} />
          <meshStandardMaterial color={dark} />
        </mesh>
        {/* seated woman: stool, legs, body, head */}
        <mesh position={[0, 0.22, -0.05]}>
          <boxGeometry args={[0.5, 0.44, 0.5]} />
          <meshStandardMaterial color={dark} />
        </mesh>
        <mesh position={[0, 0.5, 0.12]}>
          <boxGeometry args={[0.36, 0.14, 0.5]} />
          <meshStandardMaterial color={grey} />
        </mesh>
        <mesh position={[0, 0.82, -0.05]}>
          <cylinderGeometry args={[0.15, 0.2, 0.62, 24]} />
          <meshStandardMaterial color={grey} />
        </mesh>
        <mesh position={[0, EYE, -0.03]}>
          <sphereGeometry args={[0.115, 32, 24]} />
          <meshStandardMaterial color={'#c9ccd1'} />
        </mesh>
        <mesh position={[0, EYE + 0.005, 0.085]}>
          <boxGeometry args={[0.06, 0.02, 0.02]} />
          <meshStandardMaterial color={'#5b5e66'} />
        </mesh>
        {/* white flowers: stem plus head */}
        {flowers.map((f, idx) => (
          <group key={idx} position={[f.x, 0, f.z]}>
            <mesh position={[0, f.hgt / 2, 0]}>
              <cylinderGeometry args={[0.008, 0.008, f.hgt, 5]} />
              <meshStandardMaterial color={'#7e8a7e'} />
            </mesh>
            <mesh position={[0, f.hgt, 0]}>
              <sphereGeometry args={[f.r, 10, 8]} />
              <meshStandardMaterial color={'#f4f4f2'} />
            </mesh>
          </group>
        ))}
        {/* the one red poppy close to the lens on the right */}
        <group position={[0.15, 0, 0.88]}>
          <mesh position={[0, 0.5, 0]}>
            <cylinderGeometry args={[0.01, 0.01, 1.0, 6]} />
            <meshStandardMaterial color={'#6f7a6f'} />
          </mesh>
          <mesh position={[0, 1.02, 0]}>
            <sphereGeometry args={[0.07, 20, 14]} />
            <meshStandardMaterial color={'#d8262b'} />
          </mesh>
        </group>
        {mode === 'rig' ? (
          <group>
            {/* camera path */}
            <mesh position={[0, EYE, (startDistance + endDistance) / 2]} rotation={[Math.PI / 2, 0, 0]}>
              <cylinderGeometry args={[0.012, 0.012, startDistance - endDistance, 8]} />
              <meshBasicMaterial color={'#26c9d5'} />
            </mesh>
            {/* camera body and a frustum that widens as the lens gets shorter */}
            <group position={[0, EYE, camGizmoZ]}>
              <mesh position={[0, 0, 0.14]}>
                <boxGeometry args={[0.18, 0.16, 0.24]} />
                <meshStandardMaterial color={'#2b2d33'} />
              </mesh>
              <mesh position={[0, 0, -0.3]} rotation={[Math.PI / 2, Math.PI / 4, 0]}>
                <coneGeometry args={[Math.tan(longSideFov / 2) * 0.6 * 1.414, 0.6, 4, 1, true]} />
                <meshBasicMaterial color={'#f29a1f'} transparent opacity={0.35} side={THREE.DoubleSide} />
              </mesh>
            </group>
          </group>
        ) : null}
      </ThreeCanvas>
      {showReadout ? (
        <div style={{position: 'absolute', left: 48, top: 56, display: 'flex', flexDirection: 'column', gap: 14}}>
          <div style={{background: '#fff', color: '#111', borderRadius: 10, padding: '8px 18px', fontSize: 40, fontFamily: 'Menlo, monospace', width: 'max-content', whiteSpace: 'nowrap'}}>{secs} s</div>
          <div style={{background: '#fff', color: '#111', borderRadius: 10, padding: '8px 18px', fontSize: 30, fontFamily: 'Menlo, monospace', width: 'max-content', whiteSpace: 'nowrap'}}>{lens.toFixed(0)} mm  {distance.toFixed(2)} m</div>
        </div>
      ) : null}
      {label ? (
        <div style={{position: 'absolute', left: 48, bottom: 56, background: '#fff', color: '#111', borderRadius: 10, padding: '8px 18px', fontSize: 38, fontFamily: '-apple-system, Helvetica, Arial, sans-serif', fontWeight: 700, width: 'max-content', whiteSpace: 'nowrap'}}>{label}</div>
      ) : null}
    </AbsoluteFill>
  );
}
```
