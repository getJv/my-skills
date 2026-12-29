# Design: 2D sprite production and review

## Problem and decision

The collection lacks a focused 2D sprite workflow. Propose a directly usable capability that coordinates an available image-generation/editing tool and reviews results for game readiness. It is not a model or image provider. The implementing agent should determine the correct current location and avoid imposing a bundle layout or automatically installing an image tool.

Source: [OpenAI sprite-pipeline](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/game-studio/skills/sprite-pipeline/SKILL.md); [reference](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/game-studio/references/sprite-pipeline.md).

## Proposed workflow

1. Establish the authorized source material, game style and engine constraints: frame geometry/count, sprite scale, palette, transparency, direction, timing, pivot and allowed intentional motion. Do not reconstruct protected third-party game assets.
2. Use an approved seed or ask for one; when generation/editing is requested discover an authorized available image tool and explain missing capability/cost. Avoid changing providers without the user's direction.
3. Generate or edit using the approved frame and the requested output format. Review subject identity, palette, facing, slot boundaries, empty frames and alpha. Keep intentionally changing offsets; do not silently flatten jumps or movement.
4. Produce a disposable preview and inspect at native and in-game scale. Report frame count, dimensions, anchor, padding, timing and detected issues. Only overwrite project assets and update manifests when the user's authorized task permits it; otherwise return a proposal with evidence.
5. For pixel art avoid unintended interpolation and non-integer scaling; if a resize is needed, preserve the requested style and verify pixel alignment. Record when exact frame preservation is not possible.

## Script and safety gate

The upstream scripts are candidates for separate review, not approved for import or execution. Static review found possible slot geometry mismatch when the strip does not fill the canvas, loss of intentional motion due to per-frame recropping/alignment, altered pixels under non-integer nearest-neighbor scaling, transparent frames accepted silently, and output paths that can overwrite files. Exact first-frame replacement depends on matching dimensions. Verify each claim against the pinned source before remediation.

If adopting any script, first verify license/third-party rights, inspect all reads/writes, enforce bounded image dimensions and explicit overwrite behavior, and test with synthetic fixtures: centered underfilled strips; transparent frames; a jumping sprite; noninteger scales; identical and differently sized anchor; partial failures; existing output. Register every executable and checksum according to current repository governance. Do not install Pillow or execute untrusted upstream scripts automatically.

## Boundaries and acceptance

- A sprite request produces a deterministic review checklist, expected frames and actual limitations; existing assets are preserved unless authorized.
- A no-image-tool runtime reports the missing capability and remains useful as a planning/review workflow. Do not claim a generated asset when none exists.
- Irregular frames, animation offsets and transparent images produce explicit outcomes; no fixed bottom alignment silently changes animation.
- Phaser integration is optional and follows the actual project's atlas/manifest conventions; 3D requests do not route here.
- Check source/license notices, skill routing, relative resources and catalog. Verify the pixel-level tests for any new executable. No live generation is implied by merging this design.

The upstream plugin declares MIT in its manifest, but a license file was not found in the examined tree; confirm terms and notices before substantial copying. This design adds no scripts or skill and makes no bundle decision.
