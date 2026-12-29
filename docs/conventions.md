# Contribution conventions

- Choose an existing domain when possible. Add a router only when it has a
  real routing decision. Keep shared capabilities in one bundle.
- Use a lowercase hyphenated directory under bundle-*/skills/. Set the same
  name and a precise activation description in YAML frontmatter. Put optional
  detail under references/ and keep supporting assets relative to the skill.
- Document inputs, outputs, evidence, fallbacks and permission boundaries.
  Give a positive routing example and a case that must stay out of scope.
- Update the direct skills list and relevant dependencies. New bundles also
  need catalog.yaml and README links. Update capabilities.yaml and applicable
  profiles, then regenerate the Hub and handbook as specified in AGENTS.md. Check saved prompts and symlinks on moves.
- For imports check the [review index](index-review.md), pin the source
  revision and preserve license and local adaptations. Record decisions in
  the index and material changes in a dated review. Update provenance.yaml
  with source revisions, adoption type, license evidence and notices for every
  active skill. Keep required notices with installed skills. Distinguish
  concepts from copied material and flag unconfirmed permissions. Add new
  contributing repositories to README acknowledgments. Regenerate ATTRIBUTIONS.md
  with the catalog; do not write it by hand. Owner decisions govern
  removals, rejections and promotion from quarantine.
- Follow the [script review process](../scripts/README.md) for executable
  content. Validate from the repository root and inspect documentation links.
  Keep live harness results distinct from static checks.
