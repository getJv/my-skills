# Phaser development review — 2026-12-29

The owner requested a version-aware Phaser capability. Add one direct specialist
for the existing collection; do not import 33 version-specific specialists or
the upstream sync script.

Sources inspected: [Phaser 4.2.1 tag skills](https://github.com/phaserjs/phaser/tree/41be1e462bc600064e498cba370bfa8c5c055a22/skills),
[Phaser 4.3.0 skills](https://github.com/phaserjs/skills/tree/85bc9b89dbc6d879ec93c51bfcfe10bb20121b8d),
and the [prior design](proposals/2026-12-29-openai-phaser-foundations.md).
The older skills do not declare a version in frontmatter and contain some
inaccurate event examples. Check exact installed source before use.

Keep existing engine and test ownership, preserve JavaScript/TypeScript and UI
choices, and add no executable, dependency, hook or automatic installation.
The included upstream [MIT notice](../bundle-game-development/skills/phaser-development/LICENSE.md)
records attribution. The integration does not assert live runtime compatibility.
