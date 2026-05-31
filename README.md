# ppt-exam-notes

简体中文 | [English](./README.en.md)

把课程 `.pptx` 课件整理成适合开卷考试和复习使用的、按章节分组的 Markdown 笔记。

这个仓库包含一个 Codex skill，以及一个轻量级 Python 提取脚本。脚本直接读取 PowerPoint 的 Office Open XML 结构，不依赖 Microsoft PowerPoint，也不依赖 `python-pptx`。

## 功能特性

- 从 `.pptx` 中提取幻灯片文本并输出为 Markdown
- 保留页码边界、标题、讲者备注和简单表格
- 在笔记整理阶段只保留真正有知识含量的内容
- 将原始课件内容重组为按章节组织的复习笔记
- 默认不添加课外解释、不猜测考点、不做图片 OCR

## 仓库结构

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

## 安装为 Codex skill

把这个仓库克隆或复制到本地 Codex skills 目录，并命名为 `ppt-exam-notes`：

```powershell
git clone https://github.com/mmdexb/ppt-exam-notes-skill.git "$HOME/.codex/skills/ppt-exam-notes"
```

Windows 示例：

```powershell
git clone https://github.com/mmdexb/ppt-exam-notes-skill.git "C:\Users\<you>\.codex\skills\ppt-exam-notes"
```

## 直接使用提取脚本

需要 Python 3.10 或更高版本。

```powershell
python scripts/extract_pptx_to_markdown.py "C:\path\to\deck.pptx"
python scripts/extract_pptx_to_markdown.py "C:\path\to\deck.pptx" --output "C:\path\to\deck.extracted.md"
python scripts/extract_pptx_to_markdown.py "C:\path\to\slides" --recursive
```

如果输入的是目录，脚本会在每个 `.pptx` 文件旁边生成对应的 `.extracted.md` 文件。

## 在 Codex 中使用

示例提示词：

```text
Use $ppt-exam-notes to extract these lecture slides and turn them into concise open-book exam notes in Markdown.
```

推荐工作流：

1. 用 `scripts/extract_pptx_to_markdown.py` 先提取原始幻灯片文本。
2. 阅读 `references/review-note-format.md`。
3. 识别章节边界。
4. 按章节逐段整理成干净的 Markdown 笔记。
5. 如有需要，再合并各章节输出。

## 设计原则

- 只保留课件里真正有知识含量的内容
- 尽量保留课程原始术语和表达
- 默认忽略装饰性内容和图片
- 尽量保留公式、命令、枚举项和有意义的表格
- 默认不额外补充外部知识或考试技巧

## License

MIT
