# ツキ — rigged snowy owl

## Space motion edition

Import [`tsuki-space.glb`](tsuki-space.glb) (3.42 MB) for five new named clips
plus the original turn/tilt/blink demo. This edition starts from the delivered
rig and keeps the white, dark-spotted plumage, amber iris textures, and
dark beak. Each new clip starts and settles in the neutral pose.

The space edition recesses the eyes under the upper lids and embeds the iris
catchlights in the GLB. Compare the [eye close-up](preview/eyes/compare-eye-closeup.png),
[three-quarter view](preview/eyes/compare-three-quarter.png), and
[side profile](preview/eyes/compare-side-profile.png).

| GLB clip | Preview clip | Stills |
| --- | --- | --- |
| Tilt small · 首のかしげ（小） | [MP4](preview/motions/tilt-small.mp4) | [−12°](preview/motions/tilt-small.png) |
| Tilt large · 首のかしげ（大） | [MP4](preview/motions/tilt-large.mp4) | [+27°](preview/motions/tilt-large.png) |
| Tilt curious double · 首のかしげ（左右） | [MP4](preview/motions/tilt-curious.mp4) | [First tilt](preview/motions/tilt-curious-first.png) · [Second tilt](preview/motions/tilt-curious-second.png) |
| Feather puff · 羽をふわっと膨らませる | [MP4](preview/motions/feather-puff.mp4) | [Neutral](preview/motions/puff-neutral.png) · [Puffed](preview/motions/puff-raised.png) |
| Turn +/-90 · 振り向き ±90° | [MP4](preview/motions/turn-90.mp4) | [+90°](preview/motions/turn-plus-90.png) · [−90°](preview/motions/turn-minus-90.png) |

The puff blends a contour-feather morph with a small opening of both wings.
The turn distributes yaw over the three neck joints and the head. On re-import,
the head held +90° at frames 21–33 and −90° at frames 69–81 (24 fps), and
duplicate vertices stayed coincident through the turn. There is local plumage
stretch around the neck at the extreme poses. No Muse space was changed, and
playback in the target space has not been tested.

To export and review this edition, use Blender 4.5 LTS with
`requirements-build.txt` installed (and FFmpeg with `libx264` for the clips).
Run from this directory:

```sh
blender -b --python-exit-code 1 --python build_motions.py
blender -b --python-exit-code 1 --python review_motions.py
```

Use `-- --check-only` with the review script to verify without rendering.
Use `-- --save-master` with the export script to also save the editable Blender
scene under ignored `work/`. Neither script updates the original ZIP.

## Original rig delivery

Unzip [Tsuki_Rigged_Owl_2026-11-28.zip](Tsuki_Rigged_Owl_2026-11-28.zip)
and import `models/tsuki.glb`. The self-contained GLB includes plumage and iris
textures and one 3-second clip, **Tsuki • head turn, tilt & blink**. At 24 fps,
frame 23 shows the eyes open with the head turned; frame 27 shows both eyes
closed while the head is turned and tilted.

- Three-view comparisons: [front](preview/front-comparison.png),
  [side](preview/side-comparison.png), [back](preview/back-comparison.png)
- [Face close-up against the reference](preview/face-comparison.png)
- [Face close-up against the supplied owl photo](preview/face-photo-comparison.png)
- [Turned beak close-up against the reference profile](preview/beak-comparison.png)
- Rig demo stills: [turned, open vs. closed](preview/head-turn-blink.png)
- Scale: [ツキ next to むーさん, with the supplied portrait](preview/scale-comparison.png)
- Integrity: [per-file manifest](manifest.json) · [ZIP checksum](SHA256SUMS)

## Model and rig

The mesh is a continuous sculpt derived from the supplied front and profile
silhouettes, with separate flight feathers, toes, talons, beak, eyes and lids.
Feather markings and color were baked from the supplied three-view, keeping the
face light and the wings and back more heavily spotted. No paid image-to-3D
service was used. The layering and feather detail are simplified for real-time use.
The revision recesses the smaller eyes under a feathered brow and shades the
sockets, facial disc and bill base. The amber iris uses a dark inner gradient,
radial fibers, and a subdued catchlight beneath a glTF clearcoat. The toes
are wider, fuller, and feathered with dark claws. The slate bill has a darker
hooked tip below a raised V of facial bristle feathers that conceals its base.
Raised upper eyelids and thin dark rims frame the round amber irises. The manifest compares visible
bill width and height relative to the head in the reference and exported GLB.

The rig has 18 deform joints: `Body`, `Neck_01`, `Neck_02`, `Neck_03`, `Head`,
`Tail`, and left/right pairs of `Wing`, `Leg`, `Ankle`, `Toes`, `LidUpper`
and `LidLower`. The diagram lists a ROOT in addition to those 18 joints;
`Tsuki_ROOT` is the armature object, so it moves the entire owl without counting
as a nineteenth joint. GLB playback uses sampled FK rotations; the leg chains
do not ship with Blender IK controls. No changes were made to any Muse space.

The review script renders the **re-imported GLB** and verifies the hierarchy and
eye closure at the turned pose. It measures the exposed eyes from the front
and compares their placement and width, and the foot span, against landmarks
on the supplied sheet. The ZIP includes those measurements in
`verification.json`. Muse/player or mobile performance has not been tested.

## Scale next to むーさん

The exported GLBs measure **0.482503 m (ツキ)** and **1.005214 m (むーさん v12)**
from the bottom to the top of their neutral-pose meshes. ツキ is **48%** of
むーさん's height. In the supplied portrait, ツキ's crown is level with his jacket
pocket, but the photo cuts off both characters' feet, so 48% is an estimate
rather than an exact measurement of the photo. The scale render places both
models on the same floor without independently normalizing their sizes.

## Rebuild

Use Blender 4.5 LTS and a Python environment with `requirements-build.txt`
installed. Run from this directory (or the ZIP's `source/` directory):

```sh
python3 -m pip install -r requirements-build.txt
python3 feathers.py
blender -b --python-exit-code 1 --python build_tsuki.py
blender -b --python-exit-code 1 --python render_review.py
python3 package_delivery.py
sha256sum -c SHA256SUMS
```

The inputs are [the three-view sheet](references/three-view.webp) and
[the rig diagram](references/rig-diagram.webp) plus the
[scale portrait](references/musan-tsuki-scale.png); intermediate files go to `work/`.
The scale render loads `Musan_Current_Summary_2026-11-27.zip` from the adjacent
`musan/` directory. When rebuilding outside the repository, pass
`-- --musan-archive /path/to/Musan_Current_Summary_2026-11-27.zip` to the review command.
Use `blender -b --python-exit-code 1 --python render_review.py -- --check-only`
to verify an existing `work/tsuki.glb` without rendering.
