# Routing and behavior scenarios

- Original 32×32 walk cycle: identify intended frames, timing and pivot, generate only with an available authorized image tool, then inspect result and hand off actual atlas geometry.
- An existing jump animation has changing vertical offsets and two repeated hold frames: report these as potentially intentional, never automatically align or remove them.
- A supplied PNG has an opaque checkerboard: distinguish painted background from real transparency when inspection is possible.
- No image tool is available: deliver a useful asset brief and explicitly state no image was generated.
- A Phaser API optimization request has no asset work: do not activate sprite production.
