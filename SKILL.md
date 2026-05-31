---
name: ppt-exam-notes
description: Extract and reorganize lecture slide content from PowerPoint courseware into chapter-structured Markdown notes for open-book exams and revision. Use when Codex needs to read `.pptx` teaching slides, keep only actual knowledge-bearing text, ignore decorative content and images, preserve knowledge-bearing tables, avoid adding new interpretations, and turn one or more PPT decks into Markdown grouped by chapter.
---

# PPT Exam Notes

## Overview

Turn teaching slides into clean Markdown notes grouped by chapter. Preserve the original course terminology and knowledge structure, but do not add outside explanations, possible exam points, mnemonic aids, or any other extra processing beyond cleanup and restructuring.

Prefer careful human-style cleanup over mechanical slide dumping. The goal is a stable study note artifact, not a verbatim OCR-like export.

## Workflow

1. Identify the source files.
2. Extract slide text with `scripts/extract_pptx_to_markdown.py`.
3. Read [references/review-note-format.md](references/review-note-format.md) before rewriting the extracted content.
4. Detect chapter boundaries before large-scale rewriting.
5. For large decks, process one chapter at a time and merge the chapter outputs at the end.
6. Produce a cleaned Markdown note set grouped by chapter.

## Extraction Rules

- Prefer extracting first, then reorganizing. Do not rewrite directly from a binary `.pptx` if the script can produce intermediate Markdown.
- Keep slide numbers and slide titles whenever available so the user can trace content back to the deck.
- Preserve formulas, enumerations, definitions, and knowledge-bearing tables as faithfully as possible.
- Remove presentation noise such as repeated headers, standalone page numbers, decorative bullets, agenda filler, and non-knowledge fragments.
- Remove chapter directory pages, section directory pages, `CONTENTS` pages, `PART.01/02/03` dividers, and end-of-chapter test pages unless the user explicitly asks to keep them.
- Ignore images. Do not describe or OCR them unless the user explicitly changes this rule later.
- Keep a table only when its cells contain actual course knowledge, definitions, comparisons, data, or steps relevant to the subject matter.
- If multiple decks are provided, keep deck boundaries explicit and merge only after extraction.
- If a slide contains too little text to infer meaning, say that the slide is sparse instead of inventing missing content.

## Rewriting Rules

- Rewrite sentence fragments into readable notes when needed, but do not change the underlying meaning.
- Keep domain terminology from the course material. If a term is ambiguous, keep the original term rather than replacing it with outside wording.
- Do not add possible exam angles, likely test points, memory aids, extra examples, or outside knowledge.
- Remove text that is clearly not a knowledge point, such as transitional remarks, decorative captions, or empty placeholder content.
- Do not keep chapter-end quizzes, review questions, single-choice questions, or summary exercises unless the user explicitly asks for them.
- Do not keep chapter directory pages or per-part menu pages as body content.
- Group the final Markdown by chapter. Detect chapter boundaries from chapter titles, section title slides, or repeated unit headings.
- When the chapter boundary is uncertain, keep the nearest visible section heading and do not invent a stronger hierarchy.
- For large decks, avoid sending the whole deck into one rewrite pass. Split the work by chapter first so each pass stays bounded and traceable.
- Keep title hierarchy stable:
  - chapter title as `#` or `##` depending on whether the output is a single combined file or a per-chapter file
  - major topic as the next level down
  - subtopic or step title one level below that
- Do not flatten chapter titles, step titles, and explanation paragraphs into the same level.
- Do not treat decorative numbering such as `01`, `02`, `03`, `PART.01`, or isolated shape labels as meaningful body text.
- Do not let noise numbering leak into natural paragraphs.
- Merge adjacent fragments that clearly belong to the same sentence or paragraph.
- Do not over-split continuous explanations into many tiny lines.
- Keep lists compact and clean. If a sequence is clearly a list, render it as a list; if it is clearly explanatory prose, merge it into a paragraph.
- Render commands, shell snippets, SQL statements, and tool invocations as fenced code blocks instead of inline fragments when they are operationally important.

## Output Pattern

Default to this structure unless the user asks for per-slide fidelity:

```md
# Course Title

## Chapter 1

### Topic
- Knowledge point
- Knowledge point

### Command or example
```text
command here
```

### Table
| ... | ... |
| --- | --- |
| ... | ... |

## Chapter 2
...
```

If the user wants maximum fidelity, keep per-slide subsections under each chapter:

```md
## Chapter 2

### Slide 12 - Cache Coherence
- ...
```

## Script

Run the extractor like this:

```powershell
python scripts/extract_pptx_to_markdown.py "C:\path\to\deck.pptx"
python scripts/extract_pptx_to_markdown.py "C:\path\to\deck.pptx" --output "C:\path\to\deck.extracted.md"
python scripts/extract_pptx_to_markdown.py "C:\slides" --recursive
```

The script reads `.pptx` files with the Office Open XML structure and does not require PowerPoint to be installed.

## Resources

### `scripts/extract_pptx_to_markdown.py`

Extract text, speaker notes, and simple table content from `.pptx` files into Markdown with slide boundaries preserved.

### `references/review-note-format.md`

Read this reference when deciding how to transform extracted slide text into chapter-structured notes without adding new knowledge.
