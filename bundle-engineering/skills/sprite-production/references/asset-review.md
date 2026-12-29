# 2D asset handoff

Use the fields that apply; mark unknown or unverified rather than inventing values.

- Identity and art direction: subject, fixed traits, variable states, palette, perspective, source permissions.
- Geometry: image dimensions, cell or individual frame rectangles, frame count and order, transparent padding, pivot and intentional movement.
- Playback: animation names, FPS or individual durations, loop/hold behavior and engine-specific metadata only if known.
- Checks: alpha and empty frames, clipped pixels, seams for tiles, palette and character consistency, native-size preview and game integration. A duplicate may be an intentional hold frame.
- Output and provenance: path and format, tool/model where used, request ID and actual or estimated cost if known; note unavailable verification.

For pixel art prefer integer scaling with nearest-neighbor when appropriate; verify visual output and don't resize without a reason. Irregular frame geometry needs explicit rectangles rather than assumed grid positions.
