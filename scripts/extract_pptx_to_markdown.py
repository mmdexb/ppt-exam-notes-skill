#!/usr/bin/env python3
"""
Extract text from .pptx lecture slides into Markdown.

The extractor uses the Open XML zip structure directly so it works without
PowerPoint or python-pptx.
"""

from __future__ import annotations

import argparse
import re
import sys
import zipfile
from pathlib import Path
from typing import Iterable
from xml.etree import ElementTree as ET

P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"

NS = {"p": P_NS, "a": A_NS, "r": R_NS}


def normalize_whitespace(text: str) -> str:
    text = text.replace("\xa0", " ")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def xml_text(node: ET.Element | None) -> str:
    if node is None:
        return ""
    pieces: list[str] = []
    for paragraph in node.findall(".//a:p", NS):
        runs = [t.text or "" for t in paragraph.findall(".//a:t", NS)]
        line = normalize_whitespace("".join(runs))
        if line:
            pieces.append(line)
    return "\n".join(pieces)


def shape_label(shape: ET.Element) -> str:
    name = shape.find("./p:nvSpPr/p:cNvPr", NS)
    if name is not None:
        value = (name.get("name") or "").strip()
        if value:
            return value
    placeholder = shape.find("./p:nvSpPr/p:nvPr/p:ph", NS)
    if placeholder is not None:
        kind = placeholder.get("type") or "shape"
        return kind
    return "shape"


def iter_group_blocks(group: ET.Element) -> Iterable[str]:
    for shape in group.findall("./p:sp", NS):
        label = shape_label(shape)
        text = xml_text(shape.find("./p:txBody", NS))
        if text:
            yield f"### {label}\n\n{text}"

    for graphic_frame in group.findall("./p:graphicFrame", NS):
        rows = []
        for row in graphic_frame.findall(".//a:tr", NS):
            cells = []
            for cell in row.findall("./a:tc", NS):
                cell_text = xml_text(cell)
                cells.append(cell_text.replace("\n", " / ") if cell_text else "")
            if any(cells):
                rows.append(cells)
        if rows:
            width = max(len(r) for r in rows)
            padded = [r + [""] * (width - len(r)) for r in rows]
            header = padded[0]
            sep = ["---"] * width
            table_lines = [
                "| " + " | ".join(header) + " |",
                "| " + " | ".join(sep) + " |",
            ]
            for row in padded[1:]:
                table_lines.append("| " + " | ".join(row) + " |")
            yield "### table\n\n" + "\n".join(table_lines)

    for subgroup in group.findall("./p:grpSp", NS):
        yield from iter_group_blocks(subgroup)


def iter_shape_blocks(sp_tree: ET.Element) -> Iterable[str]:
    yield from iter_group_blocks(sp_tree)


def load_relationship_map(zf: zipfile.ZipFile, rels_path: str) -> dict[str, str]:
    try:
        rels_root = ET.fromstring(zf.read(rels_path))
    except KeyError:
        return {}

    rel_ns = {"rel": "http://schemas.openxmlformats.org/package/2006/relationships"}
    rels: dict[str, str] = {}
    for rel in rels_root.findall("./rel:Relationship", rel_ns):
        rel_id = rel.get("Id")
        target = rel.get("Target")
        if rel_id and target:
            rels[rel_id] = target
    return rels


def resolve_slide_paths(zf: zipfile.ZipFile) -> list[str]:
    presentation_root = ET.fromstring(zf.read("ppt/presentation.xml"))
    rels = load_relationship_map(zf, "ppt/_rels/presentation.xml.rels")
    slide_paths: list[str] = []
    for slide_id in presentation_root.findall("./p:sldIdLst/p:sldId", NS):
        rel_id = slide_id.get(f"{{{R_NS}}}id")
        if not rel_id or rel_id not in rels:
            continue
        target = rels[rel_id].lstrip("/")
        if not target.startswith("ppt/"):
            target = f"ppt/{target}"
        slide_paths.append(target)
    return slide_paths


def resolve_notes_path(zf: zipfile.ZipFile, slide_path: str) -> str | None:
    slide_name = Path(slide_path).name
    rels_path = f"ppt/slides/_rels/{slide_name}.rels"
    rels = load_relationship_map(zf, rels_path)
    for target in rels.values():
        if "notesSlides" not in target:
            continue
        normalized = Path("ppt/slides").joinpath(target).as_posix()
        normalized = normalized.replace("ppt/slides/ppt/", "ppt/")
        return normalized
    return None


def extract_slide_markdown(zf: zipfile.ZipFile, slide_path: str, index: int) -> str:
    root = ET.fromstring(zf.read(slide_path))
    sp_tree = root.find("./p:cSld/p:spTree", NS)
    blocks = list(iter_shape_blocks(sp_tree)) if sp_tree is not None else []

    title = ""
    if sp_tree is not None:
        for shape in sp_tree.findall("./p:sp", NS):
            placeholder = shape.find("./p:nvSpPr/p:nvPr/p:ph", NS)
            if placeholder is not None and placeholder.get("type") in {None, "title", "ctrTitle"}:
                title = xml_text(shape.find("./p:txBody", NS))
                if title:
                    break

    notes_path = resolve_notes_path(zf, slide_path)
    notes = ""
    if notes_path and notes_path in zf.namelist():
        notes_root = ET.fromstring(zf.read(notes_path))
        notes_tree = notes_root.find("./p:cSld/p:spTree", NS)
        notes = "\n\n".join(iter_shape_blocks(notes_tree)) if notes_tree is not None else ""

    heading = f"## Slide {index}"
    if title:
        heading += f" - {title}"

    parts = [heading]
    if blocks:
        parts.append("\n\n".join(blocks))
    else:
        parts.append("_No extractable text found on this slide._")

    if notes:
        parts.append("### speaker-notes\n\n" + notes)

    return "\n\n".join(parts).strip()


def extract_pptx(path: Path) -> str:
    with zipfile.ZipFile(path) as zf:
        slide_paths = resolve_slide_paths(zf)
        sections = [f"# {path.stem}", f"_Source: {path}_"]
        for index, slide_path in enumerate(slide_paths, start=1):
            sections.append(extract_slide_markdown(zf, slide_path, index))
        return "\n\n".join(sections).strip() + "\n"


def iter_pptx_files(path: Path, recursive: bool) -> list[Path]:
    if path.is_file():
        if path.suffix.lower() != ".pptx":
            raise ValueError(f"Unsupported file type: {path}")
        return [path]

    pattern = "**/*.pptx" if recursive else "*.pptx"
    return sorted(p for p in path.glob(pattern) if p.is_file())


def default_output_path(input_path: Path) -> Path:
    return input_path.with_suffix(".extracted.md")


def write_output(text: str, output_path: Path | None) -> None:
    if output_path is None:
        sys.stdout.write(text)
        return
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract .pptx slide content into Markdown.")
    parser.add_argument("input", help="Path to a .pptx file or a directory containing .pptx files")
    parser.add_argument("--output", help="Output .md path for single-file mode")
    parser.add_argument("--recursive", action="store_true", help="Recurse into subdirectories")
    args = parser.parse_args()

    input_path = Path(args.input).expanduser().resolve()
    if not input_path.exists():
        print(f"Input not found: {input_path}", file=sys.stderr)
        return 1

    try:
        files = iter_pptx_files(input_path, args.recursive)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    if not files:
        print(f"No .pptx files found under {input_path}", file=sys.stderr)
        return 1

    if args.output and len(files) != 1:
        print("--output can only be used when extracting a single .pptx file", file=sys.stderr)
        return 1

    for pptx_file in files:
        markdown = extract_pptx(pptx_file)
        output_path = Path(args.output).resolve() if args.output else None
        if output_path is None and input_path.is_dir():
            output_path = default_output_path(pptx_file)
        elif output_path is None and input_path.is_file():
            output_path = default_output_path(pptx_file)
        write_output(markdown, output_path)
        if output_path is not None:
            print(f"Wrote {output_path}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
