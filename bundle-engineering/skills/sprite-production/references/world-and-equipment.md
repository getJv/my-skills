# Equipment and world asset review

Use only for a requested equipment, tile, background or scene workflow. Reuse the project's art direction and authorized assets.

- For equipment animation, list the requested piece, facing, clip and frame coverage. Inspect alignment with the actual grip, attachment points, body occlusion and animation offsets. Flag missing frames; a rig or base sprite does not itself prove equipment alignment. Preserve deliberate asymmetry and existing motion.
- For repeating textures, establish which axes must repeat and inspect each requested seam independently, including a repeated preview. Do not infer vertical tiling from a horizontal pass. For layered backgrounds, review coverage and continuity at relevant camera positions when possible.
- A picture or layer preview is not a collision map. Produce collision or engine metadata only if requested and supported by the actual project format; inspect the target engine's real import rules, frame durations and pivots. A portable export does not establish Phaser compatibility. Report what was not tested.
- For image processing or generation, follow the parent skill's tool, permission and provenance boundaries. Do not silently crop, mirror or replace assets.

Concepts informed by [Pixel Studio](https://github.com/alanfrigo/pixel-studio/tree/cd5a9ca4e07669ab8090c396f50ce6d1d9761a95); no upstream scripts, assets, server configuration or provider account are included.
