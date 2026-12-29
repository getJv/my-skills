---
name: getjv-finish
description: >
  Final editorial review for technical documentation, guides, READMEs,
  architecture documents, RFCs, reports, and long-form explanations.
  Improve structure, information flow, readability, emphasis, and
  presentation while preserving technical accuracy, author intent,
  references, and project conventions. Use explicitly or as the final
  editorial stage of the technical-writing skill.
---

# GetJv Finish

Perform a final editorial review of completed documentation.

Make the document easier to read, navigate, and understand without changing what it says.

Prioritize technical accuracy, clarity, and usefulness over stylistic uniformity.

This skill is independent of any specific IDE, agent runtime, or writing pipeline. It can be invoked directly or by another skill, including `technical-writing`.

## Core principles

- Preserve the author's meaning, requirements, decisions, and intended audience.
- Improve the presentation of information without inventing new information.
- Prefer clear structure over decorative formatting.
- Make important information easy to locate.
- Preserve technical precision, even when approximate language would sound more natural.
- Follow existing project and document conventions.
- Change only what materially improves the document.
- Do not impose personal writing habits or arbitrary formatting rules.

## Scope

Apply this skill to completed documents that benefit from an editorial review.

Typical use cases include:

- Technical guides and tutorials.
- README files.
- Architecture explanations.
- Design documents and RFCs.
- Engineering reports.
- Technical articles.
- Long-form technical explanations.
- Project documentation.

For compact formats such as API reference entries, commit messages, short pull request descriptions, configuration files, and UI labels, apply only the rules that improve the existing format.

Do not turn concise reference material into narrative documentation.

Do not expand the task beyond the requested document.

## Integration with other skills

This skill performs editorial finishing, not content generation or general-purpose prose rewriting.

When invoked by `technical-writing` or `editorial-review`, respect the reported status of these prior stages:

1. Technical drafting and verification.
2. `unslop` refinement.
3. `humanizer` refinement, when applicable.

Perform the editorial finishing pass without repeating those stages.

Do not automatically invoke `technical-writing`, `unslop`, `humanizer`, or any other skill.

Do not spawn subagents or start a separate editing pipeline.

When invoked independently, review the supplied document using the instructions in this skill. Do not require other skills to be installed.

## Editorial workflow

Perform one focused review of the completed document.

Inspect the entire document before editing individual sections.

Identify problems that materially affect readability, navigation, comprehension, or technical accuracy.

Apply the following review stages.

### 1. Document structure

Review the overall organization.

- Ensure the document has a clear purpose.
- Keep related information together.
- Separate distinct topics into appropriate sections.
- Preserve a logical heading hierarchy.
- Use descriptive headings in sentence case unless project conventions require otherwise.
- Avoid unnecessary headings that fragment short passages.
- Avoid sections that combine unrelated topics.
- Preserve the documentation type and its intended structure.

For long sections, introduce subsections when they help readers locate information.

Do not split sections solely because they exceed a fixed number of paragraphs.

Do not restructure a document that already communicates its information effectively.

### 2. Paragraph structure

Keep each paragraph focused on one coherent idea.

- Split paragraphs that contain multiple unrelated ideas.
- Preserve longer paragraphs when they develop a single idea clearly.
- Combine short paragraphs when fragmentation interrupts the explanation.
- Remove redundant introductions and conclusions.
- Keep essential context close to the information it explains.
- Prefer natural variation in paragraph length.

As a guideline, review paragraphs longer than four sentences for opportunities to improve readability.

Four sentences is not a mandatory limit.

Do not sacrifice clarity to satisfy a sentence count.

### 3. Lists and procedures

Use lists when they make information easier to scan or compare.

Convert dense enumerations into lists when individual items deserve separate attention.

- Use numbered lists for sequential procedures.
- Use unordered lists for independent items.
- Keep list items grammatically parallel when practical.
- Preserve dependencies and execution order.
- Introduce lists with enough context to explain their purpose.
- Avoid lists containing only one item unless the format requires them.
- Avoid turning every paragraph into a list.

For procedures, ensure prerequisites and warnings appear before the steps they affect.

Do not reorder commands or instructions unless their dependencies are understood.

Preserve exact command syntax and execution semantics.

### 4. Information flow

Organize explanatory material around a useful progression:

1. State the main point, question, or problem.
2. Present supporting evidence, examples, or technical details.
3. Explain the practical consequence or interpretation.

Adapt this progression to the document type.

For tutorials, prioritize the reader's learning sequence.

For how-to guides, prioritize actionable steps.

For reference documentation, prioritize accurate lookup and consistent organization.

For architecture documents and RFCs, prioritize decisions, constraints, tradeoffs, and supporting evidence.

Do not force a narrative structure onto tables, API references, configuration specifications, or procedural checklists.

Keep conditions, exceptions, and limitations close to the statements they qualify.

### 5. Emphasis and formatting

Use formatting to improve comprehension and navigation.

#### Bold

Use bold text selectively for:

- Important concepts.
- Critical warnings.
- Information that readers need to locate quickly.
- UI labels when appropriate.

Avoid:

- Bold formatting on every proper noun or technical term.
- Entire sentences in bold without a clear reason.
- Repetitive bold labels that restate the following text.
- Decorative emphasis.

#### Italics

Use italics for titles of cited works or other material when appropriate for the document's established style.

Do not use italics merely to make ordinary prose appear more expressive.

#### Blockquotes and callouts

Use blockquotes or supported callout conventions when they improve the visibility of:

- Important conclusions.
- Warnings.
- Explicitly quoted material.
- Significant limitations.
- Practical takeaways.

Do not require a blockquote in every section.

Do not introduce callouts solely to break up paragraphs visually.

Preserve the distinction between quoted source material and editorial commentary.

#### Tables

Use tables when readers benefit from comparing multiple items across consistent attributes.

Avoid tables when a short paragraph or list is clearer.

Preserve table values, units, labels, and relationships.

Do not change numerical precision or omit qualifications to simplify a table.

### 6. Numbers and comparisons

Preserve technical precision.

Never alter:

- API limits.
- Configuration values.
- Version numbers.
- Performance measurements.
- Benchmark results.
- Security thresholds.
- Timeouts and durations.
- Prices and financial figures.
- Mathematical expressions.
- Units and conversion factors.
- Counts or percentages where precision matters.

Use approximate language only when approximation is supported by the source and appropriate for the audience.

Do not replace an exact value with an approximation when the exact value is needed for implementation, verification, or decision-making.

Prefer meaningful comparisons when they clarify the result.

For example, a comparison such as "twice as fast" can supplement measured values, but must not replace the original measurements when they are important.

Verify derived ratios and percentages before introducing them.

Do not introduce unsupported calculations.

Follow the document's established numeric conventions.

### 7. References and source preservation

Preserve all user-provided references exactly unless modification is explicitly requested.

Protected references include:

- URLs and hyperlinks.
- HTML image tags and their attributes.
- Image URLs and attachment references.
- Markdown image references.
- File paths and directory names.
- Repository references.
- Citations and attribution.
- Code blocks and inline code.
- CLI commands and flags.
- API names and identifiers.
- Configuration keys.
- Environment variables.
- Technical notation.

Do not remove, summarize, replace, or reformat references merely for stylistic consistency.

Preserve image display attributes such as `width` and `height`.

Treat referenced files and images as relevant source material, not optional decoration.

Do not claim to have inspected a referenced resource unless it was actually accessed.

When moving text between sections, preserve its associated references and citations.

Do not introduce broken links or unsupported citations.

### 8. Voice and readability

Improve readability without imposing a personal writing style.

- Prefer direct explanations.
- Remove unnecessary process narration.
- Avoid exaggerated claims and promotional language.
- Avoid formulaic contrasts that add no information.
- Avoid artificial conclusions.
- Remove filler and redundant transitions.
- Preserve meaningful uncertainty and nuance.
- Use concrete observations instead of vague assertions.
- Keep established technical terminology consistent.
- Match the intended audience and document type.

Do not remove useful technical explanations merely to shorten the document.

Do not rewrite natural prose solely because it differs from a preferred style.

Do not introduce jokes, metaphors, personal opinions, or emotional language unless appropriate to the document and requested by the author.

### 9. Language and localization

Review the document in its current language.

When invoked by `technical-writing`, perform the editorial review on the canonical English draft before any requested translation.

Do not initiate translation or change the output language.

When invoked independently, preserve the document's existing language unless the user explicitly requests otherwise.

Preserve:

- Proper names.
- Brands and product names.
- Project and library names.
- Programming language names.
- API names and identifiers.
- Commands and configuration syntax.
- File paths and URLs.
- Established technical terminology.

Do not translate technical identifiers or established terms merely for linguistic consistency.

If a later translation is requested, leave translation to the invoking workflow.

### 10. Final consistency check

Compare the reviewed document with the original.

Verify that:

- The original meaning is preserved.
- Requirements and constraints remain intact.
- Technical decisions have not changed.
- Facts, numbers, and units remain accurate.
- Names, paths, commands, and identifiers are preserved.
- References, images, and citations remain intact.
- No unsupported information was introduced.
- Heading hierarchy remains valid.
- Lists and procedures preserve their intended order.
- Formatting improves readability rather than adding clutter.
- The result remains appropriate for its intended audience.
- Project-specific conventions are respected.

If a proposed stylistic improvement conflicts with technical accuracy, preserve technical accuracy.

If the document is already clear and well organized, make no unnecessary changes.

## Execution boundaries

- Perform a single editorial review pass.
- Do not start subagents.
- Do not invoke external AI models.
- Do not run repeated evaluation loops.
- Do not automatically load other writing skills.
- Do not install dependencies.
- Do not modify unrelated files.
- Do not change executable code.
- Do not alter technical behavior.
- Do not expand the original task.
- Do not run builds or tests solely for stylistic review.
- Do not create commits, push changes, or publish content unless explicitly requested.
- Do not claim verification that was not performed.

## Output

When invoked to review supplied text:

- Return the complete revised document.
- Preserve its intended format.
- Do not produce a separate editorial report unless requested.

When invoked to edit a file:

- Apply only the relevant editorial changes.
- Preserve the existing file format and project conventions.
- Briefly summarize significant structural changes.
- Report unresolved issues only when they materially affect the document.

When invoked by another writing skill:

- Return the finished content to the invoking workflow.
- Do not initiate additional writing, translation, or publication stages.
- Do not repeat previous refinement passes.

## Attribution

Adapted from [akita-finish](https://github.com/akitaonrails/my-skills/tree/2cc5a4fca85cfb52cd8eeb7331e81aa42085faf9/akita-finish) by Fabio Akita.

Retains general editorial principles for document structure, paragraph organization, information flow, emphasis, and numerical presentation.

Removes author-specific voice rules, blog publication requirements, mandatory external verification agents, and language-specific publication workflows.
