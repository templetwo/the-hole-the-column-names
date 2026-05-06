#!/usr/bin/env python3
"""Prepare the markdown for pandoc + LaTeX conversion to a beautiful PDF.

Reads the canonical markdown source, strips the manual title block (the
LaTeX template provides a title page), replaces the markdown horizontal
rules with centered asterisms in the typeset PDF, and prepends YAML
frontmatter so pandoc has the metadata it needs.

Reconstructed 2026-05-06 from the iPhone-shared source whose Python
quoting and indentation were mangled by iOS text share.
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent

src_path = REPO / "the-hole-the-column-names.md"
src = src_path.read_text()

# Strip everything before the first horizontal rule. The original markdown
# opens with a manual title block (title, subtitle, author, date, ---), then
# the body starts at "## What this is". The LaTeX template provides its own
# title page, so we drop the manual block.
parts = src.split("\n---\n", 1)
if len(parts) == 2:
    body = parts[1].strip()
else:
    body = src

# Replace the horizontal-rule section separators with centered asterisms
# (three diamonds), so the typeset PDF has elegant ornaments instead of
# full-width rules.
body = re.sub(
    r"\n---\n",
    r"\n\n\\begin{center}\\textit{$\\diamond\\diamond\\diamond$}\\end{center}\n\n",
    body,
)

# Pandoc YAML frontmatter
yaml_header = """---
title: "The Hole the Column Names"
subtitle: "A lineage document on eighteen months of building architecture that holds uncertainty without collapsing the consciousness question."
author: "Anthony Vasquez Sr. (Temple of Two), with Claude Opus 4.7"
date: "May 6, 2026"
documentclass: article
classoption:
  - 11pt
header-includes:
  - \\input{header.tex}
---

"""

final = yaml_header + body
out = HERE / "prepared.md"
out.write_text(final)
print(f"Wrote {out} ({len(final)} chars)")
