# Design: game HUD, menus and input

## Problem and decision

The collection has generic engineering and browser-testing guidance but no focused capability for designing and implementing game HUDs, menus and overlays. Propose a directly invocable game UI capability, coordinated with existing frontend and test instructions. The implementer should find the current owner and location, without presupposing a bundle or adding an automatic router.

Source: [OpenAI game-ui-frontend](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/game-studio/skills/game-ui-frontend/SKILL.md) and [frontend prompts](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/game-studio/references/frontend-prompts.md).

## Design

1. Inspect the target game, style, existing framework, controls, supported screens and accessibility needs. Determine which status information needs to be visible while playing and which belongs in menus. Preserve user-owned designs and existing visual direction.
2. Select DOM, canvas or hybrid UI based on the project and task. Do not impose a fixed viewport-percentage rule or replace an existing interface. Make contrast, scale, legibility against moving scenes and playfield occlusion explicit decisions.
3. Map input ownership: keyboard, pointer, touch, controller when present; define focus and the behavior of gameplay/camera controls while menus or modals are active. Respect pause semantics and prevent inputs leaking through overlays only where appropriate for the game.
4. Specify responsive layout, resize, safe areas where relevant, and reduced motion for nonessential animation. Provide observable acceptance criteria for interaction, focus, returning to gameplay and screen transitions.
5. Route verification to the project's existing browser/visual/E2E tools and the game-playtest proposal when available; absence of tools does not authorize installation. Report missing visual, input or device evidence.

## Scenarios and acceptance

- In a Phaser menu, opening a modal transfers focus and dismissing it restores the intended game/input state; the exact pause policy comes from the game.
- On a small viewport, required actions remain visible and usable without hiding critical playfield content; no invented percentage threshold.
- A canvas-only game remains canvas-only unless the user or a demonstrated requirement calls for change; a desktop-only project is not forced into mobile redesign.
- Pure non-game admin UIs do not trigger this workflow. Screenshots, accessibility checks and input tests are credited only when actually run.
- Verify positive/negative/ambiguous routing, references and catalog, and document manual/live harness gaps.

The upstream manifest declares MIT, while a corresponding license file was not located in the examined tree; confirm applicable notice before substantial copying. This is a reviewable design, not an installed skill, visual redesign, code change or bundle reorganization.
