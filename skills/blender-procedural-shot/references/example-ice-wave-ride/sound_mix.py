"""The example's sound design, built from the kit's motion_sound layers and this scene's motion.json.

  tyre hum     knob impacts at the real knob rate (wheel rev/s x 36) plus wet-tyre hiss, at each axle
  chain whir   tooth engagement at crank rev/s x 32, swelling with each pedal stroke, at the bottom bracket
  wind         camera speed and height
  whoosh       when the camera skims the basalt (distance under 1.6 m)
  ice          drips, creaks, groans and cracks only while ice is overhead, through a long ice-cave reverb
  sea wash     swelling surf on the open side, muffled while the wave is in the way
Mastered to -16 LUFS integrated with peaks under -1 dBFS.

python3 sound_mix.py --motion work/motion.json --speed 1.5 --out work/sound_20s.wav
(--speed 1.5 matches 720 frames played at 36 fps, a 20 second cut)
"""
import argparse
import json
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "kit"))
from motion_sound import (Motion, rolling, periodic, wind, proximity_whoosh, ambience, scatter_events,  # noqa: E402
                          reverb, master, write_wav, report)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--motion", default="work/motion.json")
    ap.add_argument("--speed", type=float, default=1.0)
    ap.add_argument("--out", default="work/sound.wav")
    a = ap.parse_args()
    rng = np.random.default_rng(20261208)
    m = Motion(a.motion, a.speed)
    knobs = m.meta.get("knobs_per_rev", 36)
    teeth = m.meta.get("chainring", 32)
    layers = {
        "tyre_rear": rolling(m, rng, "wheel_omega", knobs, "rear_axle") * 1.1,
        "tyre_front": rolling(m, rng, "wheel_omega", knobs, "front_axle") * 0.9,
        "chain": periodic(m, rng, "crank_angle", teeth, "bb") * 1.6,
        "wind": wind(m, rng, ground_key="cam_ground") * 0.7,
    }
    # the rock sits on the cliff side, opposite the sea point
    sea = m.get("sea_point")
    flat = (sea - m.cam) * np.array([1, 1, 0])
    cliff = m.cam - flat / np.maximum(np.linalg.norm(flat[:, :2], axis=1, keepdims=True), 1e-3) * 2.0
    layers["whoosh"] = proximity_whoosh(m, rng, "rock_dist", cliff) * 0.6
    ice_pts = np.array(m.meta["ice_points"])
    s_track = m.get("s")

    def on_the_barrel(fi, rng):
        near = ice_pts[np.abs(ice_pts[:, 3] - s_track[fi] + 4) < 14]
        return None if len(near) == 0 else near[rng.integers(len(near))][:3]

    dry, counts = scatter_events(m, rng, {"drip": 3.5, "creak": 0.45, "groan": 0.18, "crack": 0.22},
                                 active_key="ice_overhead", position=on_the_barrel)
    layers["ice_dry"] = dry * 0.5
    layers["ice_verb"] = reverb(dry, rng, rt60=3.8) * 0.1
    layers["sea"] = ambience(m, rng, "sea_point", muffle_key="ice_overhead") * 0.3
    mix = master(sum(layers.values()), lufs_target=-16.0)
    write_wav(a.out, mix)
    print(json.dumps(report(a.out, mix, layers, {"ice_events": counts})))


if __name__ == "__main__":
    main()
