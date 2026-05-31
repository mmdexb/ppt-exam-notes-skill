# Review Note Format

Use this reference after extracting the raw slide text. The goal is to turn slide fragments into clean, chapter-structured notes while preserving only the knowledge that already exists in the slides.

## Core rules

- Keep only knowledge-bearing content from the PPT.
- Remove decorative or non-knowledge text such as agenda filler, page labels, transition phrases, and repeated template text.
- Remove directory pages, `CONTENTS` pages, `PART.xx` separators, chapter menus, and end-of-chapter test pages unless the user explicitly asks to keep them.
- Ignore images.
- Preserve tables only when they contain knowledge points.
- Do not add possible exam angles, likely test points, mnemonic hints, outside definitions, or expanded explanations from your own knowledge.
- Group the result by chapter.
- For large decks, process chapter by chapter instead of rewriting the whole deck in one pass.

## Recommended section layout

```md
# Course / Deck Title

## Chapter

### Topic
- ...

### Command
```text
...
```
```

Add a Markdown table only when the PPT table itself contains meaningful knowledge content.

## How to rewrite slide text

- Merge broken bullet fragments into natural statements.
- Prefer human cleanup over mechanical line-by-line carryover.
- Keep the original terminology from class unless the text is clearly malformed.
- Preserve numbers, formulas, named methods, dates, and special vocabulary exactly.
- If the same point appears on several slides, merge it once only when the repeated slides clearly express the same knowledge point.
- Convert decorative lists into simple topic bullets only when the underlying content is a real knowledge point.
- Do not keep quiz questions, answer choices, chapter tests, or practice sections unless explicitly requested.
- Do not keep chapter or section directory pages as note content.
- Keep paragraph structure intact when the source is clearly explanatory prose.
- Do not split one natural paragraph into many tiny fragments just because the slide uses multiple text boxes.
- Do not promote noise numbers such as `01`, `02`, `03`, isolated circled numbers, or `PART.xx` into headings or body content.
- Render commands, code, shell statements, SQL statements, and exact tool invocations as fenced code blocks.
- Keep list formatting tight. Do not let every short line become a heading.
- Preserve hierarchy carefully: chapter title, topic title, subtopic, then explanatory text.

## Chapter grouping

Detect chapter boundaries from:

- explicit chapter titles such as `Chapter 1`, `Unit 2`, `Part III`
- title slides that clearly introduce a new section
- repeated high-level headings across following slides

If no reliable chapter signal exists, keep the highest-confidence section heading visible in the slides and avoid inventing chapter names.

## Large-deck strategy

When the PPT is large:

1. Extract the raw slide text once.
2. Identify chapter start and end pages.
3. Rewrite one chapter at a time.
4. Save one Markdown artifact per chapter if needed.
5. Merge the chapter outputs only after each chapter has been cleaned.

## Fidelity rules

- Do not invent examples that are not present in the deck unless the user explicitly asks for supplementation.
- If a figure is important but contains no extractable text, say that the slide likely depends on a diagram and needs manual review.
- If the extracted text is noisy, keep a short `Raw excerpt` subsection only when traceability matters.

## Multi-deck consolidation

If the user gives multiple PPT files:

1. Extract each deck separately.
2. Keep a per-deck title.
3. Merge overlapping topics into unified sections only in the final consolidated Markdown.
4. Preserve deck names in headings so the user can trace the source quickly during the exam.
