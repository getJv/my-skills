---
name: technical-writing
description: Use when explicitly requested to write, review, or improve technical documentation, including READMEs, tutorials, how-to guides, API references, architecture documents, RFCs, PR descriptions, and commit messages.
disable-model-invocation: true
---

# Technical writing

Write so a tired engineer understands on the first read.

Apply this skill in Codex, Antigravity, or any compatible agent runtime. It does not depend on IDE-specific features.

## Core principles

- Cut every word that does no work.
- Prefer short, everyday words.
- When a style rule makes a sentence worse, rewrite the sentence another way or leave it alone.
- Use real symbols, file paths, flags, commands, and API names.
- Never invent jargon. Explain named patterns when first introduced.
- Preserve the author's meaning, requirements, and technical decisions.
- Never invent implementation details or claim verification that did not occur.

## Apply unslop

Load and apply the `unslop` skill to documentation written or revised under this skill.

Use the active runtime's skill discovery mechanism to locate `unslop`.

Read its `SKILL.md` and apply its editing rules to the final text.

Do not spawn a separate agent or repeat the writing process solely to apply `unslop`.

If `unslop` is unavailable, report that limitation briefly and continue using the principles in this skill. Do not fetch or install external dependencies automatically.

## Editorial refinement order

For new or revised documentation, first establish technical accuracy and finish the English draft. Then apply `unslop`, apply `humanizer` to applicable English prose, and apply `getjv-finish` as the final editorial pass when the document is within its scope. Locate each skill through the active runtime's discovery mechanism and read its instructions. Keep this to one pass per skill. If a refiner is unavailable, report that limitation and continue with the remaining checks. Do not install dependencies or spawn agents. After refinement, recheck claims, commands, examples, requirements, and protected references against the evidence. Editorial changes never establish technical correctness.

## Language policy

English is the canonical working language for all documentation.

Unless the user explicitly requests another output language, write and deliver documentation in English, regardless of the language used in the request or the existing document.

### English-first workflow

When the user explicitly requests documentation in Portuguese or another language:

1. Understand the request and its source materials.
2. Draft the complete document in English.
3. Verify technical accuracy, facts, requirements, and references.
4. Apply all applicable writing and editorial refinement skills to the English draft.
5. Complete the final technical and editorial verification in English.
6. Translate the finished document into the requested output language.
7. Perform a translation-fidelity check without repeating the full editorial pipeline.
8. Deliver only the requested language unless the user asks for both versions.

Do not translate intermediate drafts or alternate between languages during the refinement process.

Do not translate source material unnecessarily. Read and interpret source material in its original language, then produce the canonical English draft.

### Translation fidelity

The final translation must preserve:

- Technical meaning, requirements, constraints, and exceptions.
- Proper names, personal names, organizations, and brands.
- Product names, project names, and library names.
- API names, class names, function names, variables, and identifiers.
- CLI commands, flags, configuration keys, environment variables, and file paths.
- Code blocks, inline code, syntax, and executable examples.
- URLs, hyperlinks, image references, and citations.
- Numbers, units, measurements, and mathematical expressions.
- Established technical terminology whose original form is more precise or conventional.

Translate explanatory prose naturally into the requested language.

Keep technical terms in English when translating them would introduce ambiguity, depart from established usage, or change their meaning.

Do not translate proper names, brands, or technical identifiers solely for linguistic consistency.

Preserve existing code examples without rewriting or translating executable content.

### Output language

- Default: English.
- Explicit Portuguese request: Portuguese, translated from the finalized English document.
- Explicit request for another language: that language, translated from the finalized English document.
- Explicit request for multiple languages: produce the finalized English version first, then the requested translations.

A request written in Portuguese does not, by itself, constitute a request for Portuguese documentation.

### Exceptions

If the user explicitly requests that a document be authored directly in another language, follow that instruction.

Do not force English-first processing when the task specifically concerns original-language wording, linguistic analysis, localization testing, or text that must remain in its original language.

## Vary the rhythm

- Mix sentence lengths naturally.
- Split sentences that carry unrelated thoughts.
- Keep longer sentences when they express one coherent idea.
- Have a clear position in explanations when evidence supports it.
- Keep reference documentation factual and neutral.
- Prefer specific consequences over vague warnings.

Example:

Bad: "Schema changes can cause issues."

Good: "Renaming the column breaks queries that still reference its old name."

## Choose the documentation mode (Diátaxis)

Use the appropriate mode for the reader's goal.

### Tutorial: learning by doing

- Explain what the reader will build.
- Guide the reader through executable steps.
- State the expected result of each meaningful step.
- Introduce concepts progressively.
- Link to detailed explanations rather than interrupting the exercise.

### How-to: steps toward a goal

- Solve a specific problem.
- Assume the reader has the required background.
- Provide actionable instructions.
- State prerequisites and important conditions.
- Include relevant alternatives and failure cases.
- Name the guide after the task.

### Reference: facts for lookup

- Describe actual interfaces and behavior.
- Mirror the structure of the system being documented.
- Include relevant arguments, defaults, constraints, and examples.
- Avoid speculative statements.
- Keep explanations and opinions out of reference entries.

### Explanation: understanding and why

- Focus on one bounded topic.
- Explain design decisions, constraints, and tradeoffs.
- Describe alternatives when relevant.
- Separate verified facts from interpretations and recommendations.

Prefer one primary mode per document.

For larger documents such as READMEs and RFCs, use clearly separated sections when multiple modes are needed. Do not force unrelated material into a single mode.

## Write for the reader (Google developer style)

- Address the reader directly when appropriate.
- Prefer present tense for current behavior.
- State who performs an action.
- Prefer active voice.
- Use imperative verbs in procedures.
- Put a condition before the instruction it controls.
- Present the common case first.
- Avoid buzzwords and unnecessary figurative language.
- Avoid "simply", "easy", "obviously", and "quickly" in procedures.
- Use links with meaningful descriptions.
- Write descriptive headings in sentence case.
- Use one H1 per document and preserve heading hierarchy.
- Use numbered lists for ordered procedures.
- Use bullets for unordered information.
- Keep list items grammatically parallel.
- Format code identifiers with backticks.
- Use bold text for UI labels when appropriate.

## Simplify technical instructions (STE principles)

- Express one instruction per sentence.
- Keep sentences focused.
- Split long or ambiguous statements.
- Put warnings before potentially dangerous operations.
- Use consistent names for actions and concepts.
- Write procedures as commands rather than narratives.
- Preserve articles and verbs when removing them would reduce clarity.
- Prefer concrete language over abstract descriptions.

Treat sentence-length guidelines as heuristics, not mandatory limits.

## Remove ambiguity (Global English principles)

- Keep modifiers close to what they modify.
- Make pronoun references unambiguous.
- Break up long noun phrases.
- Repeat names when necessary for clarity.
- State explicitly what conditions and exceptions apply to.
- Avoid unnecessary idioms, colloquialisms, and abbreviations.
- Prefer consistent terminology throughout a document.
- Do not replace established technical syntax with stylistic alternatives.

## Code examples and commands

- Follow the formatting conventions of the language.
- Preserve meaningful indentation.
- Do not impose tabs or spaces universally.
- Use accurate file names, flags, paths, and executable commands.
- Verify examples against project files when available.
- Distinguish verified commands from illustrative examples.
- Avoid inserting real credentials or secrets.
- Do not change code behavior while performing prose editing.
- Preserve existing code samples unless a correction is necessary.

## Repository-specific writing

### README files

Document the project's purpose, prerequisites, installation, usage, and essential configuration.

Link to detailed documentation when appropriate.

### Pull request descriptions

Explain:

- What changed.
- Why it changed.
- Important implementation decisions.
- Testing and verification performed.
- Relevant limitations or risks.

Keep descriptions concise enough for practical code review.

Do not paste lengthy agent logs, commit histories, or generated reports when a link or short summary is sufficient.

### Commit messages

- Follow repository conventions.
- Preserve Conventional Commits when configured.
- State the meaningful change.
- Avoid generic descriptions and unnecessary detail.

### Architecture documents and RFCs

- Identify the problem and constraints.
- Describe the proposed solution.
- Explain relevant tradeoffs.
- Record alternatives when required.
- Separate decisions from unresolved questions.
- Avoid expanding the scope beyond the requested document.

### Product UI text

Follow product-specific copy guidelines.

Do not force documentation conventions onto short UI labels, error messages, or interface controls.

## Verification

Before delivering the text:

1. Check technical accuracy.
2. Check terminology consistency.
3. Check structure and heading hierarchy.
4. Check commands and examples against available evidence.
5. Remove unnecessary repetition.
6. Apply `unslop`.
7. Apply `getjv-finish` as the final editorial pass when the document falls within its scope.
8. Preserve project conventions and author intent.
9. Confirm no unsupported claims were introduced.

Verify counts, paths, file trees, and repository-specific statements against the current source when available.

Never claim that a command, test, or verification succeeded unless it actually ran.

## Execution boundaries

- Write or review only the requested material.
- Do not expand the task scope.
- Do not start subagents solely for writing or editing.
- Do not modify unrelated files.
- Do not introduce new dependencies.
- Do not run builds or tests unless required for technical verification and authorized by the task.
- Do not create commits, push changes, or open pull requests unless requested.
- Preserve explicit architectural and product decisions.

## Output

For document creation, deliver the requested document.

For document review, prioritize technical inaccuracies and clarity problems over minor stylistic preferences.

When editing an existing document, preserve its structure unless restructuring is necessary to satisfy the request.

Avoid lengthy explanations of the editing process unless requested.

## Attribution

Adapted from [pstack](https://github.com/backnotprop/pstack) at commit `b5041504c48fc9b357237d79e1fb6ebcbfe277ce`. See [LICENSE](LICENSE).
