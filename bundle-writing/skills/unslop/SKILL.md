---
name: unslop
description: Use when explicitly requested to remove AI-generated writing patterns, filler, generic language, and unnatural formatting while preserving meaning and intended tone. Also use when invoked by technical-writing or editorial-review.
disable-model-invocation: true
---

# Unslop

Edit text to remove recognizable AI-writing patterns.

Preserve the original meaning, facts, technical accuracy, intended tone, and audience.

This skill works independently of any IDE or agent runtime. It can also be invoked by the `technical-writing` skill.

## Scope

Apply this skill only to text the user has asked you to create, edit, or review.

When invoked by `technical-writing` or `editorial-review`, apply it to the documentation being produced or revised.

Do not rewrite unrelated files or expand the task.

Do not execute scripts, start subagents, or run repeated evaluations solely for stylistic editing.

## Editing principles

- Remove artificial patterns without making the text sound mechanical.
- Prefer natural, precise language.
- Preserve technical terms and conventional syntax.
- Avoid deleting useful explanations to make the text shorter.
- Do not introduce unsupported facts.
- Do not alter code behavior or executable commands.
- Match the original language and intended voice.
- Treat the following rules as editing guidance, not a rigid grammar parser.

## Pattern rules

Rule numbers are stable identifiers that other skills may reference. Preserve existing numbers and gaps.

### Artificial phrasing

3. Remove trailing "-ing" phrases that add no information, such as "highlighting" or "ensuring" when they only restate the preceding sentence. Apply equivalent judgment in other languages.

5. Avoid vague attributions such as "experts believe". Name a reliable source or remove the unsupported attribution.

7. Replace generic AI vocabulary when it contributes no precise meaning. Examples include "additionally", "crucial", "delve", "enhance", "foster", "landscape", "pivotal", "showcase", "testament", "underscore", and "vibrant". Preserve terms when they have a specific technical meaning.

8. Prefer direct descriptions such as "is", "has", or a concrete action over promotional constructions such as "serves as", "stands as", "boasts", or "features".

9. Avoid formulaic "not just X, but Y" constructions. State the actual relationship directly when possible.

10. Do not force ideas into groups of three. Group information according to its real structure.

11. Use one consistent name for each concept. Repeat the name when a synonym would cause ambiguity.

12. Avoid "from X to Y" constructions unless they describe a real progression, range, or scale.

### Formatting and presentation

13. Avoid using dashes as decorative sentence connectors. Prefer periods or commas when they improve clarity. Preserve dashes required by syntax, terminology, numeric ranges, and established language conventions.

14. Use colons to introduce lists, definitions, examples, or explanations when grammatically appropriate. Avoid repeatedly using them as a substitute for normal sentence structure.

15. Do not bold every proper noun, acronym, or technical term. Use emphasis only when it improves navigation or comprehension.

16. Avoid repetitive bold labels that restate the following sentence. Keep useful lead-ins that contribute new information.

17. Use sentence case headings unless the project's established style requires otherwise.

18. Remove decorative emojis unless they serve a functional purpose or are part of the requested style.

19. Follow the language's quotation conventions. Prefer the repository's existing quotation style. Preserve quotes required by code, syntax, or literal content.

20. Remove chatbot closing phrases such as "I hope this helps" or "Let me know if you need anything else" when they add no practical value.

### Conversational filler

22. Avoid unnecessary praise or agreement at the beginning of responses. Start with the requested information.

23. Remove filler phrases. Replace "in order to" with "to" when possible. Delete constructions such as "it is important to note that" when they add no meaning.

24. Avoid repeated hedging. Express uncertainty when warranted, and state its source or limitation. Do not replace genuine uncertainty with unjustified confidence.

25. Remove generic conclusions that merely repeat the introduction. End with a concrete finding, decision, or next action when appropriate.

### Abstract and generic language

26. Avoid abstract metaphor nouns when a concrete technical term communicates the meaning better. Examples include "substrate", "wedge", "vector", "nexus", "primitive", "harness", "surface", "scaffolding", "paradigm", "ratchet", "north star", and "flywheel". Preserve them when they have an established technical meaning.

27. Describe what a component does rather than how it feels. Name the mechanism, observable behavior, or relevant measurement. Remove generic claims that could appear unchanged in unrelated documentation.

28. Keep sentences focused on one primary idea. Split sentences that require rereading because they contain unrelated thoughts.

29. Prefer active voice and identify the actor when relevant. Passive voice is acceptable when the actor is unknown or unimportant.

30. Remove unnecessary adverbs. Prefer precise verbs, measurable details, or concrete descriptions.

31. Prefer plain language. Use "use" instead of "utilize" or "leverage" when the meaning is the same. Apply equivalent principles in other languages.

32. Avoid unnecessary metaphors, aphorisms, personification, and figurative verbs when literal descriptions are clearer. Preserve metaphors that genuinely clarify a difficult concept.

33. Write complete sentences where appropriate. Preserve articles and verbs needed for clarity. Avoid replacing normal explanations with unexplained arrows or abbreviations. Preserve compact notation when it is conventional and unambiguous.

## Technical writing exceptions

The rules above must not corrupt technical content.

Preserve:

- Exact API names, CLI commands, paths, and flags.
- Programming language keywords and syntax.
- Established terminology such as dependency injection, event sourcing, or code scaffolding.
- Conventional punctuation in code and configuration.
- Meaningful Markdown formatting.
- Version strings, mathematical notation, and technical ranges.
- Direct quotations when exact wording matters.
- Required legal, security, or compliance language.

Do not simplify text at the expense of correctness.

## Language awareness

Use the language of the source text unless the user requests translation.

Apply English-specific vocabulary rules to English prose.

For other languages, identify equivalent problems in phrasing, structure, repetition, and tone.

Do not translate identifiers, command names, or established technical terms solely to satisfy stylistic rules.

## Editing workflow

1. Read the supplied text and identify its audience and purpose.
2. Identify artificial patterns, filler, and unclear phrasing.
3. Rewrite only the parts that need improvement.
4. Preserve all facts, constraints, and intended meaning.
5. Check that the revised text remains natural.
6. Verify that technical syntax and terminology are unchanged.

Do not run iterative agent evaluations or launch additional agents.

## Output

When asked to rewrite text, return the complete revised version.

When asked to review text, identify the most relevant problems and suggest corrections.

When invoked by `technical-writing` or `editorial-review`, apply these rules directly to the document without producing a separate unslop report.

Avoid listing every rule applied unless the user explicitly requests an audit.

## Attribution

Adapted from [pstack](https://github.com/backnotprop/pstack) at commit `b5041504c48fc9b357237d79e1fb6ebcbfe277ce`. See [LICENSE](LICENSE).
