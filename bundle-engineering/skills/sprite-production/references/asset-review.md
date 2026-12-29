# 2D asset handoff

Use the fields that apply; mark unknown or unverified rather than inventing values.

- Identity and art direction: subject, fixed traits, variable states, palette, perspective, source permissions.
- Geometry: image dimensions, cell or individual frame rectangles, frame count and order, transparent padding, pivot and intentional movement.
- Playback: animation names, FPS or individual durations, loop/hold behavior and engine-specific metadata only if known.
- Checks: alpha and empty frames, clipped pixels, seams for tiles, palette and character consistency, native-size preview and game integration. A duplicate may be an intentional hold frame.
- Output and provenance: path and format, tool/model where used, request ID and actual or estimated cost if known; note unavailable verification.

For pixel art prefer integer scaling with nearest-neighbor when appropriate; verify visual output and don't resize without a reason. Irregular frame geometry needs explicit rectangles rather than assumed grid positions.

## Animation and scene review

- Inspect each requested view through the full clip, especially contact and extremes: feet slipping, grips, intersecting limbs, weight shifts, visual flicker and loop transitions. Compare adjacent poses and motion at native and integer-enlarged scale. Do not present a successful export as visual approval.
- If a composed preview is requested, check relative scale, anchor, overlap, depth order, facing and each clip's own timing against the intended scene. Report whether it was a disposable preview or tested in the actual game.
- Distinguish root travel from in-place motion. Keep intentional vertical movement, holds and per-frame offsets; do not silently align, crop or remove frames to correct a suspected issue. Recommend a specific correction only when supported by the observed animation.

Concepts informed by [SpriteForge animation guidance](https://github.com/luan/spriteforge/blob/2666fe1279972f79df9417f0428b2708c57f0c1a/skills/spriteforge/references/animation.md), independently written after static review; no upstream code or assets are included.
