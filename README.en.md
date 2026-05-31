# ppt-exam-notes

[简体中文](./README.md) | English

Turn lecture `.pptx` courseware into clean, chapter-structured Markdown notes for open-book exams and revision.

This repository packages a Codex skill plus a lightweight Python extractor that reads PowerPoint `.pptx` files through the Office Open XML format, without requiring Microsoft PowerPoint or `python-pptx`.

## What it does

- Extracts slide text from `.pptx` files into Markdown.
- Preserves slide boundaries, slide titles, speaker notes, and simple tables.
- Filters for knowledge-bearing content during the note-rewrite workflow.
- Reorganizes slide content into chapter-structured Markdown notes.
- Avoids adding outside explanations, guessed exam points, or image OCR by default.

## Repository layout

```text
.
|-- SKILL.md
|-- agents/
|   `-- openai.yaml
|-- references/
|   `-- review-note-format.md
`-- scripts/
    `-- extract_pptx_to_markdown.py
```

## Install as a Codex skill

Clone or copy this repository into your local Codex skills directory as `ppt-exam-notes`:

```powershell
git clone https://github.com/mmdexb/ppt-exam-notes-skill.git "$HOME/.codex/skills/ppt-exam-notes"
```

Or on Windows:

```powershell
git clone https://github.com/mmdexb/ppt-exam-notes-skill.git "C:\Users\<you>\.codex\skills\ppt-exam-notes"
```

## Use the extractor directly

Requires Python 3.10+.

```powershell
python scripts/extract_pptx_to_markdown.py "C:\path\to\deck.pptx"
python scripts/extract_pptx_to_markdown.py "C:\path\to\deck.pptx" --output "C:\path\to\deck.extracted.md"
python scripts/extract_pptx_to_markdown.py "C:\path\to\slides" --recursive
```

When a directory is provided, the script writes one `.extracted.md` file next to each `.pptx`.

## Use inside Codex

Example prompt:

```text
Use $ppt-exam-notes to extract these lecture slides and turn them into concise open-book exam notes in Markdown.
```

Recommended workflow:

1. Extract the raw slide text with `scripts/extract_pptx_to_markdown.py`.
2. Read `references/review-note-format.md`.
3. Detect chapter boundaries.
4. Rewrite chapter by chapter into clean Markdown notes.
5. Merge chapter outputs if needed.

## Design principles

- Keep only knowledge-bearing content.
- Preserve original course terminology.
- Ignore decorative content and images unless explicitly requested.
- Preserve formulas, commands, enumerations, and meaningful tables.
- Do not add outside explanations or likely exam tips by default.

## License

MIT
