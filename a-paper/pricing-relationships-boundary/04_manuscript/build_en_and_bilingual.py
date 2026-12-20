#!/usr/bin/env python3
"""
Build the JEBO English submission Word manuscript and the ZH/EN side-by-side
bilingual reading suite from 04_manuscript/manuscript_zh.md and 04_manuscript/manuscript_en.md.

Outputs:
  1) 04_manuscript/manuscript_en.docx       - Publication-grade JEBO-style English Word manuscript
  2) 04_manuscript/manuscript_bilingual.html - Self-contained side-by-side HTML reader (offline-ready)
  3) 04_manuscript/manuscript_bilingual.md   - Section- and block-aligned parallel Markdown
  4) 04_manuscript/manuscript_bilingual.docx - Landscape A4 side-by-side two-column Word reader
"""

from __future__ import annotations

import html
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from PIL import Image
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt, RGBColor

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

from build_docx import (
    COLOR_BLUE,
    COLOR_BODY,
    COLOR_MUTED,
    COLOR_NAVY,
    COLOR_SLATE,
    FONT_CN_BODY,
    FONT_CN_HEAD,
    FONT_EN_BODY,
    FONT_MATH,
    HEX_BORDER_LIGHT,
    HEX_CALLOUT_BG,
    HEX_EQ_BG,
    HEX_HEADER_BG,
    HEX_NAVY,
    HEX_ZEBRA_BG,
    add_page_number_field,
    append_inline_markdown,
    append_math_runs,
    is_table_separator,
    parse_latex_to_tokens,
    set_cell_borders,
    set_cell_margins,
    set_cell_shading,
    set_paragraph_borders,
    set_paragraph_shading,
    set_run_font,
    set_table_borders_none,
    split_table_row,
)


# ---------------------------------------------------------------------------
# Data Model for Structured Markdown Blocks & Sections
# ---------------------------------------------------------------------------
@dataclass
class Block:
    kind: str  # heading4, para, eq, quote, table, figure, list_group
    raw: str
    data: object = None


@dataclass
class SectionChunk:
    key: str          # canonical key: front, 1, 1.1, ..., 7.2, refs, appendix, A.1..A.4
    level: int        # 1, 2, 3
    title: str        # display heading
    blocks: List[Block]


def canonical_section_key(heading_text: str, level: int, in_appendix: bool) -> Tuple[str, bool]:
    """Map both Chinese and English markdown headings to identical canonical keys."""
    h = heading_text.strip()
    low = h.lower()

    if level == 2:
        if h.startswith("摘要") or low == "abstract":
            return "abstract", False
        if h.startswith("参考文献") or low.startswith("references"):
            return "references", False
        if h.startswith("数学附录") or "mathematical appendix" in low or low == "appendix":
            return "appendix", True
        m = re.match(r"^(\d+)(?:\.)?\s+", h)
        if m:
            return m.group(1), False

    if level == 3:
        m = re.match(r"^(\d+\.\d+)(?:\.)?\s+", h)
        if m:
            return m.group(1), False
        ma = re.match(r"^(?:附录\s*)?(A\.\d+)", h)
        if ma:
            return ma.group(1), True

    return f"other:{h[:24]}", in_appendix


def parse_blocks_from_lines(lines: List[str], is_references: bool = False) -> List[Block]:
    """Parse section body lines into structured Block objects."""
    blocks: List[Block] = []
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        s = line.strip()
        if not s or re.match(r"^[-*_]{3,}$", s):
            i += 1
            continue

        # H4 subheading
        hm4 = re.match(r"^####\s+(.+)$", s)
        if hm4:
            blocks.append(Block("heading4", s, hm4.group(1).strip()))
            i += 1
            continue

        # Display equation $$...$$
        if s.startswith("$$"):
            if s.endswith("$$") and len(s) > 4:
                eq = s[2:-2].strip()
                raw = s
                i += 1
            else:
                parts = [s[2:]]
                raw_parts = [line]
                i += 1
                while i < n:
                    cur = lines[i].strip()
                    raw_parts.append(lines[i])
                    if cur.endswith("$$"):
                        parts.append(cur[:-2])
                        i += 1
                        break
                    parts.append(lines[i])
                    i += 1
                eq = "\n".join(parts).strip()
                raw = "\n".join(raw_parts)
            blocks.append(Block("eq", raw, eq))
            continue

        # Figure ![caption](path)
        fm = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)\s*$", s)
        if fm:
            blocks.append(Block("figure", s, (fm.group(1).strip(), fm.group(2).strip())))
            i += 1
            continue

        # Table with optional preceding caption line
        if "|" in s and i + 1 < n and is_table_separator(lines[i + 1]):
            header = split_table_row(s)
            raw_t = [line, lines[i + 1]]
            i += 2
            rows = []
            while i < n and lines[i].strip() and "|" in lines[i]:
                rows.append(split_table_row(lines[i]))
                raw_t.append(lines[i])
                i += 1
            cap = ""
            if blocks and blocks[-1].kind == "para" and re.match(
                r"^(?:\*\*)?(?:表\s*\d+|Table\s*\d+)", blocks[-1].raw.strip(), re.I
            ):
                cap = blocks.pop().raw.strip()
            blocks.append(Block("table", "\n".join(([cap] if cap else []) + raw_t), (cap, header, rows)))
            continue

        # Blockquote (Propositions)
        if s.startswith(">"):
            q_lines = []
            raw_q = []
            while i < n and lines[i].strip().startswith(">"):
                raw_q.append(lines[i])
                q_lines.append(re.sub(r"^>\s?", "", lines[i].strip()))
                i += 1
            blocks.append(Block("quote", "\n".join(raw_q), q_lines))
            continue

        # References lines (keep each reference as a para inside references section)
        if is_references:
            ref_txt = re.sub(r"^[-*+]\s+", "", s)
            blocks.append(Block("para", ref_txt, ref_txt))
            i += 1
            continue

        # List group (contiguous bullet or numbered items)
        if re.match(r"^(?:[-*+]|\d+\.)\s+", s):
            items: List[Tuple[str, str]] = []
            raw_l = []
            while i < n:
                cur = lines[i].strip()
                m_ul = re.match(r"^([-*+])\s+(.+)$", cur)
                m_ol = re.match(r"^(\d+\.)\s+(.+)$", cur)
                if m_ul:
                    items.append(("•", m_ul.group(2).strip()))
                    raw_l.append(lines[i])
                    i += 1
                elif m_ol:
                    items.append((m_ol.group(1), m_ol.group(2).strip()))
                    raw_l.append(lines[i])
                    i += 1
                else:
                    break
            blocks.append(Block("list_group", "\n".join(raw_l), items))
            continue

        # Regular paragraph
        p_lines = [s]
        i += 1
        while i < n:
            nxt = lines[i].strip()
            if (
                not nxt
                or nxt.startswith("#")
                or nxt.startswith("$$")
                or nxt.startswith(">")
                or nxt.startswith("![")
                or re.match(r"^[-*_]{3,}$", nxt)
                or re.match(r"^(?:[-*+]|\d+\.)\s+", nxt)
                or ("|" in nxt and i + 1 < n and is_table_separator(lines[i + 1]))
            ):
                break
            p_lines.append(nxt)
            i += 1
        joined = " ".join(p_lines)
        blocks.append(Block("para", joined, joined))

    return blocks


def parse_manuscript_sections(md_path: Path, is_zh: bool) -> Tuple[str, List[SectionChunk]]:
    """Split a manuscript markdown file into title + ordered SectionChunk list."""
    text = md_path.read_text(encoding="utf-8")
    lines = text.splitlines()

    title = ""
    raw_sections: List[Tuple[str, int, str, List[str]]] = []
    cur_key = "front"
    cur_level = 1
    cur_title = "标题" if is_zh else "Title"
    cur_lines: List[str] = []
    in_appendix = False
    skip_en_abstract_in_zh = False

    for line in lines:
        s = line.strip()
        if s.startswith("# ") and not title:
            title = s[2:].strip()
            continue

        hm = re.match(r"^(#{2,3})\s+(.+)$", s)
        if hm:
            lvl = len(hm.group(1))
            htext = hm.group(2).strip()

            # In manuscript_zh.md, skip the duplicate English ## Abstract so ZH left column stays pure Chinese
            if is_zh and lvl == 2 and htext.lower() == "abstract":
                if cur_lines and cur_key != "skipped":
                    raw_sections.append((cur_key, cur_level, cur_title, cur_lines))
                    cur_lines = []
                cur_key = "skipped"
                skip_en_abstract_in_zh = True
                continue
            if skip_en_abstract_in_zh:
                skip_en_abstract_in_zh = False

            if (cur_lines or cur_key not in ("front", "skipped")) and cur_key != "skipped":
                raw_sections.append((cur_key, cur_level, cur_title, cur_lines))

            cur_key, in_appendix = canonical_section_key(htext, lvl, in_appendix)
            cur_level = lvl
            cur_title = htext
            cur_lines = []
            continue

        if skip_en_abstract_in_zh:
            continue
        cur_lines.append(line)

    if cur_lines or cur_key != "front":
        raw_sections.append((cur_key, cur_level, cur_title, cur_lines))

    chunks: List[SectionChunk] = []
    for k, lvl, t, lns in raw_sections:
        if k == "front":
            continue
        blks = parse_blocks_from_lines(lns, is_references=(k == "references"))
        chunks.append(SectionChunk(k, lvl, t, blks))

    return title, chunks


def pair_blocks_proportionally(zh_blocks: List[Block], en_blocks: List[Block]) -> List[Tuple[List[Block], List[Block]]]:
    """Align two lists of blocks inside one section with ZERO empty ZH or EN cells.
    Anchors tables, figures, blockquotes (propositions), and h4 subheadings first,
    then proportionally pairs intermediate prose/equation/list segments.
    """
    if not zh_blocks and not en_blocks:
        return []
    if not zh_blocks or not en_blocks:
        # Should never happen in 1:1 sections, fallback single merged row
        return [(zh_blocks, en_blocks)]

    anchor_kinds = ("table", "figure", "quote", "heading4")

    # Find matching anchor index pairs via greedy LCS-like matching on kind
    zh_anc = [(i, b.kind) for i, b in enumerate(zh_blocks) if b.kind in anchor_kinds]
    en_anc = [(j, b.kind) for j, b in enumerate(en_blocks) if b.kind in anchor_kinds]

    # Simple DP LCS on anchor kinds
    m, n = len(zh_anc), len(en_anc)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m - 1, -1, -1):
        for j in range(n - 1, -1, -1):
            if zh_anc[i][1] == en_anc[j][1]:
                dp[i][j] = 1 + dp[i + 1][j + 1]
            else:
                dp[i][j] = max(dp[i + 1][j], dp[i][j + 1])

    matched_anchors: List[Tuple[int, int]] = []
    i, j = 0, 0
    while i < m and j < n:
        if zh_anc[i][1] == en_anc[j][1]:
            matched_anchors.append((zh_anc[i][0], en_anc[j][0]))
            i += 1
            j += 1
        elif dp[i + 1][j] >= dp[i][j + 1]:
            i += 1
        else:
            j += 1

    def pair_segment(zb: List[Block], eb: List[Block]) -> List[Tuple[List[Block], List[Block]]]:
        if not zb and not eb:
            return []
        if not zb or not eb:
            # Attach to adjacent pair if possible (handled by caller) or return as-is
            return [(zb, eb)]
        lz, le = len(zb), len(eb)
        if lz == le:
            return [([zb[k]], [eb[k]]) for k in range(lz)]
        # Partition the larger side into min(lz, le) contiguous non-empty buckets
        slots = min(lz, le)
        out = []
        for s in range(slots):
            z0 = (s * lz) // slots
            z1 = ((s + 1) * lz) // slots
            e0 = (s * le) // slots
            e1 = ((s + 1) * le) // slots
            out.append((zb[z0:z1], eb[e0:e1]))
        return out

    pairs: List[Tuple[List[Block], List[Block]]] = []
    prev_z, prev_e = 0, 0
    for az, ae in matched_anchors:
        seg = pair_segment(zh_blocks[prev_z:az], en_blocks[prev_e:ae])
        pairs.extend(seg)
        pairs.append(([zh_blocks[az]], [en_blocks[ae]]))
        prev_z, prev_e = az + 1, ae + 1

    tail = pair_segment(zh_blocks[prev_z:], en_blocks[prev_e:])
    pairs.extend(tail)

    # Guarantee ZERO empty side by folding any one-sided orphan into its neighbor
    cleaned: List[Tuple[List[Block], List[Block]]] = []
    for z_list, e_list in pairs:
        if not z_list and cleaned:
            cleaned[-1][1].extend(e_list)
        elif not e_list and cleaned:
            cleaned[-1][0].extend(z_list)
        else:
            cleaned.append((list(z_list), list(e_list)))

    # If the very first pair had an empty side and a second pair exists, merge forward
    if len(cleaned) >= 2 and (not cleaned[0][0] or not cleaned[0][1]):
        cleaned[1][0][:0] = cleaned[0][0]
        cleaned[1][1][:0] = cleaned[0][1]
        cleaned.pop(0)

    return cleaned


# ---------------------------------------------------------------------------
# Output 1: JEBO-Style English Word Document (manuscript_en.docx)
# ---------------------------------------------------------------------------
def build_english_docx(en_md_path: Path, out_docx_path: Path) -> dict:
    text = en_md_path.read_text(encoding="utf-8")
    lines = text.splitlines()

    running_title = "Can Interpersonal Relationships Be Optimally Priced?"
    for ln in lines[:10]:
        if ln.startswith("# "):
            running_title = ln[2:].strip()
            break

    doc = Document()
    for section in doc.sections:
        section.page_width = Cm(21.0)
        section.page_height = Cm(29.7)
        section.top_margin = Cm(2.54)
        section.bottom_margin = Cm(2.54)
        section.left_margin = Cm(2.54)
        section.right_margin = Cm(2.54)
        section.different_first_page_header_footer = True

        hp = section.header.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        hp.paragraph_format.space_after = Pt(4)
        hr = hp.add_run(running_title)
        set_run_font(hr, FONT_EN_BODY, FONT_CN_BODY, size_pt=8.5, italic=True, color=COLOR_MUTED)
        set_paragraph_borders(hp, bottom=("single", 4, HEX_BORDER_LIGHT), space=3)

        fp = section.footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        add_page_number_field(fp)
        section.first_page_footer.paragraphs[0].text = ""

    normal = doc.styles["Normal"]
    normal.font.name = FONT_EN_BODY
    normal.font.size = Pt(11.0)
    normal.font.color.rgb = COLOR_BODY

    stats = {"headings": 0, "paragraphs": 0, "tables": 0, "figures": 0, "equations": 0, "callouts": 0}

    i = 0
    n = len(lines)
    in_references = False
    in_abstract = False
    seen_title = False
    first_para_after_heading = True

    while i < n:
        line = lines[i]
        s = line.strip()
        if not s:
            i += 1
            continue

        if re.match(r"^[-*_]{3,}$", s):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(3)
            set_paragraph_borders(p, bottom=("single", 6, HEX_BORDER_LIGHT), space=1)
            i += 1
            continue

        # Title
        if s.startswith("# ") and not seen_title:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(10)
            p.paragraph_format.line_spacing = 1.22
            append_inline_markdown(p, s[2:].strip(), FONT_EN_BODY, FONT_CN_BODY, 15.5, True, False, COLOR_NAVY)
            seen_title = True
            stats["headings"] += 1
            i += 1
            continue

        # Headings H2-H4
        hm = re.match(r"^(#{2,4})\s+(.+)$", s)
        if hm:
            lvl = len(hm.group(1))
            htext = hm.group(2).strip()
            if lvl == 2:
                in_references = htext.lower().startswith("references")
                in_abstract = htext.lower() == "abstract"
            p = doc.add_paragraph()
            p.paragraph_format.keep_with_next = True
            p.paragraph_format.first_line_indent = Pt(0)
            if lvl == 2:
                p.paragraph_format.space_before = Pt(14)
                p.paragraph_format.space_after = Pt(5)
                append_inline_markdown(p, htext, FONT_EN_BODY, FONT_CN_BODY, 13.0, True, False, COLOR_NAVY)
                set_paragraph_borders(p, bottom=("single", 6, HEX_BORDER_LIGHT), space=3)
            elif lvl == 3:
                p.paragraph_format.space_before = Pt(10)
                p.paragraph_format.space_after = Pt(4)
                append_inline_markdown(p, htext, FONT_EN_BODY, FONT_CN_BODY, 11.5, True, False, COLOR_BLUE)
            else:
                p.paragraph_format.space_before = Pt(8)
                p.paragraph_format.space_after = Pt(3)
                append_inline_markdown(p, htext, FONT_EN_BODY, FONT_CN_BODY, 10.5, True, True, COLOR_SLATE)
            first_para_after_heading = True
            stats["headings"] += 1
            i += 1
            continue

        # Display Equation
        if s.startswith("$$"):
            if s.endswith("$$") and len(s) > 4:
                eq = s[2:-2].strip()
                i += 1
            else:
                parts = [s[2:]]
                i += 1
                while i < n:
                    cur = lines[i].strip()
                    if cur.endswith("$$"):
                        parts.append(cur[:-2])
                        i += 1
                        break
                    parts.append(lines[i])
                    i += 1
                eq = "\n".join(parts).strip()
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.first_line_indent = Pt(0)
            p.paragraph_format.left_indent = Cm(0.4)
            p.paragraph_format.right_indent = Cm(0.4)
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(6)
            set_paragraph_shading(p, HEX_EQ_BG)
            append_math_runs(p, eq, size_pt=10.5, color=COLOR_BODY)
            stats["equations"] += 1
            first_para_after_heading = False
            continue

        # Embedded Figure
        fm = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)\s*$", s)
        if fm:
            cap, rel = fm.group(1).strip(), fm.group(2).strip()
            img_path = (en_md_path.parent / rel).resolve()
            if not img_path.exists():
                raise FileNotFoundError(f"Missing English figure: {img_path}")
            with Image.open(img_path) as im:
                w_px, h_px = im.size
            target_w = min(15.2, 16.5 * w_px / max(h_px, 1))
            p_img = doc.add_paragraph()
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_img.paragraph_format.space_before = Pt(8)
            p_img.paragraph_format.space_after = Pt(3)
            p_img.paragraph_format.keep_with_next = True
            p_img.add_run().add_picture(str(img_path), width=Cm(target_w))

            p_cap = doc.add_paragraph()
            p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_cap.paragraph_format.space_before = Pt(0)
            p_cap.paragraph_format.space_after = Pt(10)
            append_inline_markdown(p_cap, cap, FONT_EN_BODY, FONT_CN_BODY, 9.5, False, True, COLOR_SLATE)
            stats["figures"] += 1
            first_para_after_heading = False
            i += 1
            continue

        # Table
        if "|" in s and i + 1 < n and is_table_separator(lines[i + 1]):
            header = split_table_row(s)
            i += 2
            rows = []
            while i < n and lines[i].strip() and "|" in lines[i]:
                rows.append(split_table_row(lines[i]))
                i += 1
            ncols = len(header)
            table = doc.add_table(rows=1 + len(rows), cols=ncols)
            table.alignment = WD_TABLE_ALIGNMENT.CENTER
            table.autofit = True
            set_table_borders_none(table)

            hdr_row = table.rows[0]
            trPr = hdr_row._tr.get_or_add_trPr()
            trPr.append(OxmlElement("w:tblHeader"))
            trPr.append(OxmlElement("w:cantSplit"))
            for c_i, htxt in enumerate(header):
                cell = hdr_row.cells[c_i]
                cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
                set_cell_shading(cell, HEX_HEADER_BG)
                set_cell_margins(cell, top=75, bottom=75, left=95, right=95)
                set_cell_borders(cell, top=("single", 12, HEX_NAVY), bottom=("single", 8, HEX_NAVY))
                p = cell.paragraphs[0]
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(0)
                append_inline_markdown(p, htxt.strip(), FONT_EN_BODY, FONT_CN_BODY, 9.0, True, False, COLOR_NAVY)

            for r_i, rvals in enumerate(rows):
                row = table.rows[r_i + 1]
                row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
                is_last = r_i == len(rows) - 1
                bg = HEX_ZEBRA_BG if r_i % 2 == 1 else None
                for c_i in range(ncols):
                    val = rvals[c_i].strip() if c_i < len(rvals) else ""
                    cell = row.cells[c_i]
                    cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
                    if bg:
                        set_cell_shading(cell, bg)
                    set_cell_margins(cell, top=60, bottom=60, left=95, right=95)
                    set_cell_borders(
                        cell,
                        bottom=("single", 12, HEX_NAVY) if is_last else ("single", 4, HEX_BORDER_LIGHT),
                    )
                    p = cell.paragraphs[0]
                    p.alignment = WD_ALIGN_PARAGRAPH.LEFT if (c_i > 0 or len(val) > 14) else WD_ALIGN_PARAGRAPH.CENTER
                    p.paragraph_format.space_before = Pt(0)
                    p.paragraph_format.space_after = Pt(0)
                    p.paragraph_format.line_spacing = 1.15
                    append_inline_markdown(p, val, FONT_EN_BODY, FONT_CN_BODY, 8.8, False, False, COLOR_BODY)

            sp = doc.add_paragraph()
            sp.paragraph_format.space_after = Pt(5)
            stats["tables"] += 1
            first_para_after_heading = False
            continue

        # Blockquote (Proposition callout)
        if s.startswith(">"):
            q_lines = []
            while i < n and lines[i].strip().startswith(">"):
                q_lines.append(re.sub(r"^>\s?", "", lines[i].strip()))
                i += 1
            # Use the same structured blockquote renderer logic
            q_blocks: List[Tuple[str, str]] = []
            q_buf: List[str] = []

            def flush_q():
                if q_buf:
                    q_blocks.append(("text", " ".join(q_buf)))
                    q_buf.clear()

            qi = 0
            while qi < len(q_lines):
                qs = q_lines[qi].strip()
                if not qs:
                    flush_q()
                    qi += 1
                    continue
                if qs.startswith("$$"):
                    flush_q()
                    if qs.endswith("$$") and len(qs) > 4:
                        q_blocks.append(("eq", qs[2:-2].strip()))
                        qi += 1
                    else:
                        eqp = [qs[2:]]
                        qi += 1
                        while qi < len(q_lines):
                            curq = q_lines[qi].strip()
                            if curq.endswith("$$"):
                                eqp.append(curq[:-2])
                                qi += 1
                                break
                            eqp.append(curq)
                            qi += 1
                        q_blocks.append(("eq", "\n".join(eqp).strip()))
                    continue
                if re.match(r"^(?:\d+\.|[-*+])\s+", qs):
                    flush_q()
                    q_buf.append(qs)
                    qi += 1
                    continue
                q_buf.append(qs)
                qi += 1
            flush_q()

            for b_idx, (kind, blk) in enumerate(q_blocks):
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Cm(0.55)
                p.paragraph_format.right_indent = Cm(0.4)
                p.paragraph_format.first_line_indent = Pt(0)
                p.paragraph_format.line_spacing = 1.28
                p.paragraph_format.space_before = Pt(6 if b_idx == 0 else 2)
                p.paragraph_format.space_after = Pt(6 if b_idx == len(q_blocks) - 1 else 3)
                if b_idx < len(q_blocks) - 1:
                    p.paragraph_format.keep_with_next = True
                set_paragraph_shading(p, HEX_CALLOUT_BG)
                set_paragraph_borders(p, left=("single", 18, HEX_NAVY), space=8)
                if kind == "eq":
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    append_math_runs(p, blk, size_pt=10.0, color=COLOR_SLATE)
                else:
                    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                    append_inline_markdown(p, blk, FONT_EN_BODY, FONT_CN_BODY, 10.2, False, False, COLOR_SLATE)
            stats["callouts"] += 1
            first_para_after_heading = False
            continue

        # Lists
        ul_m = re.match(r"^(\s*)([-*+])\s+(.+)$", line)
        ol_m = re.match(r"^(\s*)(\d+\.)\s+(.+)$", line)
        if (ul_m or ol_m) and not in_references:
            m = ul_m or ol_m
            lvl = len(m.group(1)) // 2
            marker = "•" if ul_m else m.group(2)
            txt = m.group(3).strip()
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.left_indent = Cm(0.75 + lvl * 0.5)
            p.paragraph_format.first_line_indent = Cm(-0.45)
            p.paragraph_format.line_spacing = 1.3
            p.paragraph_format.space_after = Pt(3.5)
            mr = p.add_run(f"{marker} ")
            set_run_font(mr, FONT_EN_BODY, FONT_CN_BODY, 10.5, True, False, COLOR_BLUE)
            append_inline_markdown(p, txt, FONT_EN_BODY, FONT_CN_BODY, 10.5, False, False, COLOR_BODY)
            stats["paragraphs"] += 1
            first_para_after_heading = False
            i += 1
            continue

        # Reference entries
        if in_references:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.left_indent = Cm(0.75)
            p.paragraph_format.first_line_indent = Cm(-0.75)
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_after = Pt(4.5)
            append_inline_markdown(p, re.sub(r"^[-*+]\s+", "", s), FONT_EN_BODY, FONT_CN_BODY, 9.5, False, False, COLOR_BODY)
            stats["paragraphs"] += 1
            i += 1
            continue

        # Table title right before table
        is_tbl_cap = bool(
            re.match(r"^(?:\*\*)?Table\s*\d+", s, re.I)
            and i + 1 < n
            and (("|" in lines[i + 1]) or (i + 2 < n and not lines[i + 1].strip() and "|" in lines[i + 2]))
        )
        if is_tbl_cap:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.keep_with_next = True
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(4)
            append_inline_markdown(p, s, FONT_EN_BODY, FONT_CN_BODY, 10.0, False, False, COLOR_NAVY)
            stats["paragraphs"] += 1
            i += 1
            continue

        # Regular paragraph
        p_lines = [s]
        i += 1
        while i < n:
            nxt = lines[i].strip()
            if (
                not nxt
                or nxt.startswith("#")
                or nxt.startswith("$$")
                or nxt.startswith(">")
                or nxt.startswith("![")
                or re.match(r"^[-*_]{3,}$", nxt)
                or re.match(r"^(?:[-*+]|\d+\.)\s+", nxt)
                or ("|" in nxt and i + 1 < n and is_table_separator(lines[i + 1]))
            ):
                break
            p_lines.append(nxt)
            i += 1
        joined = " ".join(p_lines)

        no_indent = (
            in_abstract
            or first_para_after_heading
            or bool(re.match(r"^(?:\*\*)?(?:Keywords|JEL|Note|Proof|Remark|Objection|Response)", joined, re.I))
        )
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.first_line_indent = Pt(0) if no_indent else Cm(0.65)
        p.paragraph_format.line_spacing = 1.32
        p.paragraph_format.space_after = Pt(5.5)
        append_inline_markdown(p, joined, FONT_EN_BODY, FONT_CN_BODY, 10.8 if not in_abstract else 10.2, False, False, COLOR_BODY)
        stats["paragraphs"] += 1
        first_para_after_heading = False

    out_docx_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out_docx_path))
    return stats


# ---------------------------------------------------------------------------
# HTML Math & Inline Markdown Renderer (100% Offline-Crisp!)
# ---------------------------------------------------------------------------
INLINE_HTML_PAT = re.compile(
    r"(\$\$.+?\$\$|"
    r"\$(?!\s)(?:\\.|[^$\\])+(?<!\s)\$|"
    r"\*\*\*.+?\*\*\*|"
    r"\*\*(?:\\.|[^*])+\*\*|"
    r"\*(?!\s)(?:\\.|[^*])+(?<!\s)\*|"
    r"`[^`]+`)"
)


def latex_to_html_math(expr: str) -> str:
    tokens = parse_latex_to_tokens(expr)
    parts: List[str] = []
    for text, script, upright, ul, bd in tokens:
        if text == "\n":
            parts.append("<br/>")
            continue
        esc = html.escape(text)
        if ul:
            esc = f"<u>{esc}</u>"
        if bd:
            esc = f"<strong>{esc}</strong>"
        if not upright and any(c.isalpha() for c in text):
            esc = f"<i>{esc}</i>"
        if script == "sub":
            esc = f"<sub>{esc}</sub>"
        elif script == "sup":
            esc = f"<sup>{esc}</sup>"
        parts.append(esc)
    return "".join(parts)


def inline_md_to_html(text: str) -> str:
    pos = 0
    out: List[str] = []
    for m in INLINE_HTML_PAT.finditer(text):
        if m.start() > pos:
            out.append(html.escape(text[pos : m.start()]))
        tok = m.group(0)
        if tok.startswith("$$") and tok.endswith("$$"):
            out.append(f'<span class="math-inline">{latex_to_html_math(tok[2:-2])}</span>')
        elif tok.startswith("$") and tok.endswith("$"):
            out.append(f'<span class="math-inline">{latex_to_html_math(tok[1:-1])}</span>')
        elif tok.startswith("***") and tok.endswith("***"):
            out.append(f"<strong><em>{inline_md_to_html(tok[3:-3])}</em></strong>")
        elif tok.startswith("**") and tok.endswith("**"):
            out.append(f"<strong>{inline_md_to_html(tok[2:-2])}</strong>")
        elif tok.startswith("*") and tok.endswith("*"):
            out.append(f"<em>{inline_md_to_html(tok[1:-1])}</em>")
        elif tok.startswith("`") and tok.endswith("`"):
            out.append(f"<code>{html.escape(tok[1:-1])}</code>")
        pos = m.end()
    if pos < len(text):
        out.append(html.escape(text[pos:]))
    return "".join(out)


def render_block_html(blk: Block, is_ref: bool = False) -> str:
    if blk.kind == "heading4":
        return f'<h4 class="sub4">{inline_md_to_html(blk.data)}</h4>'
    if blk.kind == "eq":
        return f'<div class="math-display">{latex_to_html_math(blk.data)}</div>'
    if blk.kind == "figure":
        cap, rel = blk.data
        return (
            f'<figure class="fig-box">'
            f'<img src="{html.escape(rel)}" alt="{html.escape(cap)}" loading="lazy" onclick="openZoom(this)"/>'
            f'<figcaption>{inline_md_to_html(cap)}</figcaption>'
            f'</figure>'
        )
    if blk.kind == "table":
        cap, header, rows = blk.data
        cap_html = f'<div class="tbl-cap">{inline_md_to_html(cap)}</div>' if cap else ""
        ths = "".join(f"<th>{inline_md_to_html(h)}</th>" for h in header)
        trs = []
        for r in rows:
            tds = "".join(f"<td>{inline_md_to_html(r[c] if c < len(r) else '')}</td>" for c in range(len(header)))
            trs.append(f"<tr>{tds}</tr>")
        return f'<div class="tbl-wrap">{cap_html}<table class="acad-tbl"><thead><tr>{ths}</tr></thead><tbody>{"".join(trs)}</tbody></table></div>'
    if blk.kind == "quote":
        q_lines: List[str] = blk.data
        parts: List[str] = []
        qi = 0
        while qi < len(q_lines):
            qs = q_lines[qi].strip()
            if not qs:
                qi += 1
                continue
            if qs.startswith("$$"):
                if qs.endswith("$$") and len(qs) > 4:
                    eq = qs[2:-2].strip()
                    qi += 1
                else:
                    eqp = [qs[2:]]
                    qi += 1
                    while qi < len(q_lines):
                        c = q_lines[qi].strip()
                        if c.endswith("$$"):
                            eqp.append(c[:-2])
                            qi += 1
                            break
                        eqp.append(c)
                        qi += 1
                    eq = "\n".join(eqp).strip()
                parts.append(f'<div class="math-display prop-eq">{latex_to_html_math(eq)}</div>')
            else:
                parts.append(f"<p>{inline_md_to_html(qs)}</p>")
                qi += 1
        return f'<div class="prop-card">{"".join(parts)}</div>'
    if blk.kind == "list_group":
        items: List[Tuple[str, str]] = blk.data
        lis = "".join(
            f'<li><span class="li-mk">{html.escape(mk)}</span> {inline_md_to_html(tx)}</li>'
            for mk, tx in items
        )
        return f'<ul class="clean-list">{lis}</ul>'
    cls = "ref-item" if is_ref else "body-p"
    return f'<p class="{cls}">{inline_md_to_html(blk.data)}</p>'


# ---------------------------------------------------------------------------
# Output 2: Self-Contained Side-by-Side HTML Reader (manuscript_bilingual.html)
# ---------------------------------------------------------------------------
def build_bilingual_html(
    zh_title: str,
    en_title: str,
    aligned_sections: List[Tuple[SectionChunk, SectionChunk, List[Tuple[List[Block], List[Block]]]]],
    out_html_path: Path,
) -> dict:
    toc_items: List[str] = []
    section_htmls: List[str] = []
    pair_count = 0
    empty_cells = 0

    for sec_idx, (zh_sec, en_sec, pairs) in enumerate(aligned_sections):
        anchor_id = f"sec-{sec_idx}-{re.sub(r'[^a-zA-Z0-9]+', '-', zh_sec.key)}"
        toc_cls = "toc-l2" if zh_sec.level == 2 else "toc-l3"
        toc_items.append(
            f'<a class="{toc_cls}" href="#{anchor_id}">'
            f'<span class="toc-zh">{html.escape(zh_sec.title)}</span>'
            f'<span class="toc-en">{html.escape(en_sec.title)}</span>'
            f'</a>'
        )

        is_ref = zh_sec.key == "references"
        rows_html: List[str] = []
        for z_blks, e_blks in pairs:
            pair_count += 1
            if not z_blks or not e_blks:
                empty_cells += 1
            z_inner = "".join(render_block_html(b, is_ref=is_ref) for b in z_blks)
            e_inner = "".join(render_block_html(b, is_ref=is_ref) for b in e_blks)
            rows_html.append(
                f'<div class="bi-row">'
                f'  <div class="col-zh">{z_inner}</div>'
                f'  <div class="col-en">{e_inner}</div>'
                f'</div>'
            )

        hdr_tag = "h2" if zh_sec.level == 2 else "h3"
        section_htmls.append(
            f'<section class="bi-section level-{zh_sec.level}" id="{anchor_id}">'
            f'  <div class="bi-sec-head">'
            f'    <{hdr_tag} class="col-zh">{inline_md_to_html(zh_sec.title)}</{hdr_tag}>'
            f'    <{hdr_tag} class="col-en">{inline_md_to_html(en_sec.title)}</{hdr_tag}>'
            f'  </div>'
            f'  {"".join(rows_html)}'
            f'</section>'
        )

    page = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>{html.escape(zh_title)} | Bilingual Reader</title>
<style>
:root {{
  --navy: #1B365D;
  --blue: #1F4E79;
  --slate: #2C3E50;
  --bg: #F6F8FB;
  --card: #FFFFFF;
  --border: #DCE4EE;
  --callout: #F3F7FB;
  --eq-bg: #F9FBFD;
  --text: #1B1F24;
  --muted: #5A6776;
  --fs: 15px;
}}
* {{ box-sizing: border-box; }}
html {{ scroll-behavior: smooth; }}
body {{
  margin: 0;
  background: var(--bg);
  color: var(--text);
  font-size: var(--fs);
  line-height: 1.72;
  font-family: "Noto Serif SC", "Source Han Serif SC", "SimSun", Georgia, "Times New Roman", serif;
}}
.topbar {{
  position: sticky; top: 0; z-index: 50;
  background: var(--navy); color: #fff;
  padding: 10px 20px;
  display: flex; align-items: center; justify-content: space-between; gap: 12px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.14);
  font-family: "Microsoft YaHei", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
}}
.topbar-title {{ font-size: 14px; font-weight: 600; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
.controls {{ display: flex; gap: 6px; flex-shrink: 0; flex-wrap: wrap; }}
.controls button {{
  background: rgba(255,255,255,0.14); color: #fff; border: 1px solid rgba(255,255,255,0.28);
  border-radius: 5px; padding: 4px 10px; font-size: 12px; cursor: pointer;
}}
.controls button.active, .controls button:hover {{ background: #fff; color: var(--navy); font-weight: 600; }}
.layout {{ display: flex; max-width: 1640px; margin: 0 auto; }}
.sidebar {{
  width: 280px; flex-shrink: 0;
  position: sticky; top: 48px; height: calc(100vh - 48px);
  overflow-y: auto; background: #fff; border-right: 1px solid var(--border);
  padding: 14px 12px 32px;
  font-family: "Microsoft YaHei", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
}}
.sidebar.hidden {{ display: none; }}
.toc-title {{ font-size: 12px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.06em; color: var(--muted); margin: 4px 8px 10px; }}
.sidebar a {{
  display: block; text-decoration: none; color: var(--slate);
  padding: 5px 8px; border-radius: 5px; margin-bottom: 2px;
}}
.sidebar a:hover {{ background: var(--callout); color: var(--navy); }}
.toc-l2 {{ font-weight: 600; font-size: 12.5px; margin-top: 6px; }}
.toc-l3 {{ font-size: 11.8px; padding-left: 18px !important; color: var(--muted) !important; }}
.toc-en {{ display: block; font-size: 10.8px; color: #7B8794; font-weight: 400; margin-top: 1px; }}
.main {{ flex: 1; min-width: 0; padding: 24px 28px 64px; }}
.hero {{
  background: #fff; border: 1px solid var(--border); border-top: 4px solid var(--navy);
  border-radius: 8px; padding: 22px 26px; margin-bottom: 22px;
  display: grid; grid-template-columns: 1fr 1fr; gap: 28px;
}}
.hero h1 {{ margin: 0; font-size: 1.38em; line-height: 1.35; color: var(--navy); }}
.hero .col-en h1 {{ font-family: Georgia, "Times New Roman", serif; font-size: 1.28em; }}
.lang-badge {{
  display: inline-block; font-size: 11px; font-weight: 700; letter-spacing: 0.06em;
  color: var(--blue); background: var(--callout); border: 1px solid var(--border);
  padding: 2px 8px; border-radius: 99px; margin-bottom: 8px;
  font-family: "Microsoft YaHei", sans-serif;
}}
.bi-section {{
  background: #fff; border: 1px solid var(--border); border-radius: 8px;
  margin-bottom: 18px; overflow: hidden;
}}
.bi-sec-head {{
  display: grid; grid-template-columns: 1fr 1fr; gap: 28px;
  padding: 14px 24px; background: #F8FAFD; border-bottom: 1px solid var(--border);
}}
.bi-sec-head h2 {{ margin: 0; font-size: 1.22em; color: var(--navy); font-family: "Microsoft YaHei", Georgia, serif; }}
.bi-sec-head h3 {{ margin: 0; font-size: 1.07em; color: var(--blue); font-family: "Microsoft YaHei", Georgia, serif; }}
.bi-row {{
  display: grid; grid-template-columns: 1fr 1fr; gap: 28px;
  padding: 12px 24px; border-bottom: 1px dashed #E8EEF5;
}}
.bi-row:last-child {{ border-bottom: none; }}
.col-zh {{ min-width: 0; text-align: justify; }}
.col-en {{ min-width: 0; text-align: justify; font-family: Georgia, "Times New Roman", serif; }}
.body-p {{ margin: 0 0 10px; }}
.body-p:last-child {{ margin-bottom: 0; }}
.ref-item {{ margin: 0 0 6px; padding-left: 1.8em; text-indent: -1.8em; font-size: 0.9em; line-height: 1.52; text-align: left; }}
.sub4 {{ margin: 4px 0 8px; font-size: 1.0em; color: var(--slate); font-family: "Microsoft YaHei", Georgia, serif; }}
.math-inline {{ font-family: "Cambria Math", "Times New Roman", serif; padding: 0 1px; }}
.math-display {{
  font-family: "Cambria Math", "Times New Roman", serif;
  background: var(--eq-bg); border: 1px solid #E6ECF3; border-radius: 5px;
  padding: 9px 14px; margin: 8px 0; text-align: center; overflow-x: auto; line-height: 1.5;
}}
.prop-card {{
  background: var(--callout); border-left: 4px solid var(--navy);
  border-radius: 4px; padding: 12px 16px; margin: 4px 0; font-size: 0.96em;
}}
.prop-card p {{ margin: 0 0 7px; }}
.prop-card p:last-child {{ margin-bottom: 0; }}
.prop-eq {{ background: rgba(255,255,255,0.75); }}
.clean-list {{ list-style: none; padding-left: 0; margin: 4px 0 8px; }}
.clean-list li {{ margin-bottom: 6px; padding-left: 1.4em; text-indent: -1.4em; }}
.li-mk {{ color: var(--blue); font-weight: 700; margin-right: 4px; }}
.tbl-wrap {{ overflow-x: auto; margin: 4px 0; }}
.tbl-cap {{ font-weight: 700; font-size: 0.92em; color: var(--navy); text-align: center; margin-bottom: 6px; }}
.acad-tbl {{ width: 100%; border-collapse: collapse; font-size: 0.86em; line-height: 1.45; }}
.acad-tbl th {{
  background: #EEF3F8; color: var(--navy); padding: 7px 8px;
  border-top: 2px solid var(--navy); border-bottom: 1.5px solid var(--navy);
  text-align: left; font-weight: 700;
}}
.acad-tbl td {{ padding: 6px 8px; border-bottom: 1px solid #E1E8F0; vertical-align: top; }}
.acad-tbl tbody tr:last-child td {{ border-bottom: 2px solid var(--navy); }}
.acad-tbl tbody tr:nth-child(even) td {{ background: #FAFCFE; }}
.fig-box {{ margin: 4px 0; text-align: center; }}
.fig-box img {{ max-width: 100%; height: auto; border: 1px solid var(--border); border-radius: 5px; cursor: zoom-in; background: #fff; }}
.fig-box figcaption {{ font-size: 0.88em; color: var(--muted); margin-top: 6px; text-align: center; }}
/* View modes */
body.mode-zh .hero, body.mode-zh .bi-sec-head, body.mode-zh .bi-row {{ grid-template-columns: 1fr; }}
body.mode-zh .col-en {{ display: none; }}
body.mode-en .hero, body.mode-en .bi-sec-head, body.mode-en .bi-row {{ grid-template-columns: 1fr; }}
body.mode-en .col-zh {{ display: none; }}
/* Lightbox */
#lightbox {{
  display: none; position: fixed; inset: 0; z-index: 200;
  background: rgba(15,23,42,0.88); align-items: center; justify-content: center; padding: 24px; cursor: zoom-out;
}}
#lightbox.open {{ display: flex; }}
#lightbox img {{ max-width: 96vw; max-height: 92vh; border-radius: 6px; box-shadow: 0 12px 40px rgba(0,0,0,0.45); background: #fff; }}
@media (max-width: 1024px) {{
  .sidebar {{ display: none; }}
  .hero, .bi-sec-head, .bi-row {{ grid-template-columns: 1fr; gap: 14px; }}
}}
@media print {{
  .topbar, .sidebar {{ display: none !important; }}
  .main {{ padding: 0; }}
  .bi-section {{ break-inside: avoid-page; border: none; }}
}}
</style>
</head>
<body>
<header class="topbar">
  <div class="topbar-title">中英双语对照学术阅读器 · Bilingual Side-by-Side Manuscript</div>
  <div class="controls">
    <button id="btn-toc" onclick="toggleToc()">目录 TOC</button>
    <button id="btn-both" class="active" onclick="setMode('both')">双语对照</button>
    <button id="btn-zh" onclick="setMode('zh')">仅中文</button>
    <button id="btn-en" onclick="setMode('en')">EN Only</button>
    <button onclick="adjFont(-1)">A-</button>
    <button onclick="adjFont(1)">A+</button>
  </div>
</header>
<div class="layout">
  <aside class="sidebar" id="sidebar">
    <div class="toc-title">章节导航 / Contents</div>
    {"".join(toc_items)}
  </aside>
  <main class="main">
    <div class="hero">
      <div class="col-zh">
        <span class="lang-badge">中文正稿 · Chinese Manuscript</span>
        <h1>{inline_md_to_html(zh_title)}</h1>
      </div>
      <div class="col-en">
        <span class="lang-badge">JEBO English Manuscript</span>
        <h1>{inline_md_to_html(en_title)}</h1>
      </div>
    </div>
    {"".join(section_htmls)}
  </main>
</div>
<div id="lightbox" onclick="this.classList.remove('open')"><img id="lb-img" src="" alt=""/></div>
<script>
let fs = 15;
function setMode(m) {{
  document.body.classList.remove('mode-zh', 'mode-en');
  if (m === 'zh') document.body.classList.add('mode-zh');
  if (m === 'en') document.body.classList.add('mode-en');
  ['both','zh','en'].forEach(k => document.getElementById('btn-'+k).classList.toggle('active', k===m));
}}
function toggleToc() {{ document.getElementById('sidebar').classList.toggle('hidden'); }}
function adjFont(d) {{ fs = Math.max(12, Math.min(20, fs + d)); document.documentElement.style.setProperty('--fs', fs + 'px'); }}
function openZoom(img) {{ document.getElementById('lb-img').src = img.src; document.getElementById('lightbox').classList.add('open'); }}
</script>
</body>
</html>
"""
    out_html_path.write_text(page, encoding="utf-8")
    return {"sections": len(aligned_sections), "pairs": pair_count, "empty_cells": empty_cells}


# ---------------------------------------------------------------------------
# Output 3: Parallel Bilingual Markdown (manuscript_bilingual.md)
# ---------------------------------------------------------------------------
def build_bilingual_md(
    zh_title: str,
    en_title: str,
    aligned_sections: List[Tuple[SectionChunk, SectionChunk, List[Tuple[List[Block], List[Block]]]]],
    out_md_path: Path,
) -> dict:
    lines: List[str] = [
        f"# {zh_title}",
        "",
        f"*{en_title}*",
        "",
        "> **说明**：本文档按章节与自然段落/图表严格 1:1 逐段对齐中文正稿（`manuscript_zh.md`）与 JEBO 英文投稿稿（`manuscript_en.md`），便于双语审阅与逐句校对。",
        "",
        "---",
        "",
    ]
    pair_count = 0
    for zh_sec, en_sec, pairs in aligned_sections:
        prefix = "##" if zh_sec.level == 2 else "###"
        lines.append(f"{prefix} {zh_sec.title} | {en_sec.title}")
        lines.append("")
        for idx, (z_blks, e_blks) in enumerate(pairs, 1):
            pair_count += 1
            lines.append(f"**[中文 · {zh_sec.key}.{idx}]**")
            lines.append("")
            for b in z_blks:
                lines.append(b.raw)
                lines.append("")
            lines.append(f"**[English · {en_sec.key}.{idx}]**")
            lines.append("")
            for b in e_blks:
                lines.append(b.raw)
                lines.append("")
            lines.append("---")
            lines.append("")

    out_md_path.write_text("\n".join(lines), encoding="utf-8")
    return {"sections": len(aligned_sections), "pairs": pair_count}


# ---------------------------------------------------------------------------
# Output 4: Landscape A4 Two-Column Bilingual Word (manuscript_bilingual.docx)
# ---------------------------------------------------------------------------
def render_blocks_into_cell(cell, blocks: List[Block], base_dir: Path, is_zh: bool, is_ref: bool = False):
    """Render a list of structured Blocks cleanly inside a Word table cell."""
    en_f = FONT_EN_BODY
    cn_f = FONT_CN_BODY
    body_sz = 9.2 if not is_ref else 8.5
    first_para = True

    def next_p():
        nonlocal first_para
        if first_para:
            first_para = False
            p = cell.paragraphs[0]
            p.text = ""
            return p
        return cell.add_paragraph()

    for blk in blocks:
        if blk.kind == "heading4":
            p = next_p()
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(2)
            append_inline_markdown(p, blk.data, en_f, FONT_CN_HEAD, 9.5, True, False, COLOR_SLATE)

        elif blk.kind == "eq":
            p = next_p()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(3)
            set_paragraph_shading(p, HEX_EQ_BG)
            append_math_runs(p, blk.data, size_pt=8.8, color=COLOR_BODY)

        elif blk.kind == "figure":
            cap, rel = blk.data
            img_path = (base_dir / rel).resolve()
            if img_path.exists():
                with Image.open(img_path) as im:
                    w_px, h_px = im.size
                target_w = min(11.8, 10.0 * w_px / max(h_px, 1))
                p_img = next_p()
                p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p_img.paragraph_format.space_before = Pt(3)
                p_img.paragraph_format.space_after = Pt(2)
                p_img.add_run().add_picture(str(img_path), width=Cm(target_w))
            p_cap = next_p()
            p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_cap.paragraph_format.space_after = Pt(4)
            append_inline_markdown(p_cap, cap, en_f, FONT_CN_HEAD, 8.2, False, not is_zh, COLOR_SLATE)

        elif blk.kind == "table":
            cap, header, rows = blk.data
            if cap:
                pc = next_p()
                pc.alignment = WD_ALIGN_PARAGRAPH.CENTER
                pc.paragraph_format.space_before = Pt(2)
                pc.paragraph_format.space_after = Pt(2)
                append_inline_markdown(pc, cap, en_f, FONT_CN_HEAD, 8.5, True, False, COLOR_NAVY)
            # Nested clean mini-table inside bilingual column cell
            nt = cell.add_table(rows=1 + len(rows), cols=len(header))
            nt.autofit = True
            set_table_borders_none(nt)
            for ci, h in enumerate(header):
                c = nt.rows[0].cells[ci]
                set_cell_shading(c, HEX_HEADER_BG)
                set_cell_margins(c, top=35, bottom=35, left=45, right=45)
                set_cell_borders(c, top=("single", 8, HEX_NAVY), bottom=("single", 6, HEX_NAVY))
                p = c.paragraphs[0]
                p.paragraph_format.space_after = Pt(0)
                append_inline_markdown(p, h, en_f, FONT_CN_HEAD, 7.6, True, False, COLOR_NAVY)
            for ri, rv in enumerate(rows):
                is_last = ri == len(rows) - 1
                for ci in range(len(header)):
                    c = nt.rows[ri + 1].cells[ci]
                    set_cell_margins(c, top=30, bottom=30, left=45, right=45)
                    set_cell_borders(c, bottom=("single", 8, HEX_NAVY) if is_last else ("single", 4, HEX_BORDER_LIGHT))
                    p = c.paragraphs[0]
                    p.paragraph_format.space_after = Pt(0)
                    p.paragraph_format.line_spacing = 1.1
                    append_inline_markdown(p, rv[ci] if ci < len(rv) else "", en_f, cn_f, 7.4, False, False, COLOR_BODY)

        elif blk.kind == "quote":
            for ql in blk.data:
                qs = ql.strip()
                if not qs:
                    continue
                p = next_p()
                p.paragraph_format.left_indent = Cm(0.25)
                p.paragraph_format.space_before = Pt(1.5)
                p.paragraph_format.space_after = Pt(2)
                p.paragraph_format.line_spacing = 1.2
                set_paragraph_shading(p, HEX_CALLOUT_BG)
                set_paragraph_borders(p, left=("single", 12, HEX_NAVY), space=4)
                if qs.startswith("$$") and qs.endswith("$$") and len(qs) > 4:
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    append_math_runs(p, qs[2:-2].strip(), size_pt=8.5, color=COLOR_SLATE)
                else:
                    append_inline_markdown(p, qs, en_f, cn_f, 8.8, False, False, COLOR_SLATE)

        elif blk.kind == "list_group":
            for mk, tx in blk.data:
                p = next_p()
                p.paragraph_format.left_indent = Cm(0.45)
                p.paragraph_format.first_line_indent = Cm(-0.3)
                p.paragraph_format.space_after = Pt(2)
                p.paragraph_format.line_spacing = 1.2
                mr = p.add_run(f"{mk} ")
                set_run_font(mr, en_f, cn_f, body_sz, True, False, COLOR_BLUE)
                append_inline_markdown(p, tx, en_f, cn_f, body_sz, False, False, COLOR_BODY)

        else:
            p = next_p()
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if is_ref else WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.line_spacing = 1.22 if not is_ref else 1.12
            p.paragraph_format.space_after = Pt(3 if not is_ref else 2)
            if is_ref:
                p.paragraph_format.left_indent = Cm(0.45)
                p.paragraph_format.first_line_indent = Cm(-0.45)
            append_inline_markdown(p, blk.data, en_f, cn_f, body_sz, False, False, COLOR_BODY)


def build_bilingual_docx(
    zh_title: str,
    en_title: str,
    aligned_sections: List[Tuple[SectionChunk, SectionChunk, List[Tuple[List[Block], List[Block]]]]],
    base_dir: Path,
    out_docx_path: Path,
) -> dict:
    doc = Document()
    for section in doc.sections:
        section.orientation = WD_ORIENT.LANDSCAPE
        section.page_width = Cm(29.7)
        section.page_height = Cm(21.0)
        section.top_margin = Cm(1.6)
        section.bottom_margin = Cm(1.6)
        section.left_margin = Cm(1.5)
        section.right_margin = Cm(1.5)
        section.different_first_page_header_footer = True

        hp = section.header.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        hr = hp.add_run("中英双语对照学术稿 · Bilingual Side-by-Side Manuscript (ZH / JEBO EN)")
        set_run_font(hr, FONT_EN_BODY, FONT_CN_BODY, 8.5, False, False, COLOR_MUTED)

        fp = section.footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        add_page_number_field(fp)
        section.first_page_footer.paragraphs[0].text = ""

    # Title Banner Table
    ttbl = doc.add_table(rows=1, cols=2)
    ttbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders_none(ttbl)
    for idx, (lbl, txt) in enumerate([("中文正稿", zh_title), ("JEBO English Manuscript", en_title)]):
        c = ttbl.rows[0].cells[idx]
        c.width = Cm(13.3)
        set_cell_shading(c, HEX_HEADER_BG)
        set_cell_margins(c, top=90, bottom=90, left=120, right=120)
        set_cell_borders(c, top=("single", 16, HEX_NAVY), bottom=("single", 12, HEX_NAVY))
        p0 = c.paragraphs[0]
        p0.paragraph_format.space_after = Pt(3)
        r0 = p0.add_run(lbl)
        set_run_font(r0, FONT_EN_BODY, FONT_CN_HEAD, 8.5, True, False, COLOR_BLUE)
        p1 = c.add_paragraph()
        p1.paragraph_format.space_after = Pt(0)
        append_inline_markdown(p1, txt, FONT_EN_BODY, FONT_CN_HEAD, 12.5 if idx == 0 else 11.8, True, False, COLOR_NAVY)

    total_rows = 0
    empty_cells = 0

    for zh_sec, en_sec, pairs in aligned_sections:
        is_ref = zh_sec.key == "references"

        # Section header strip
        p_sp = doc.add_paragraph()
        p_sp.paragraph_format.space_before = Pt(4)
        p_sp.paragraph_format.space_after = Pt(2)
        p_sp.paragraph_format.keep_with_next = True

        stbl = doc.add_table(rows=1 + len(pairs), cols=2)
        stbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        stbl.autofit = False
        set_table_borders_none(stbl)

        # Header row with ZH and EN section titles
        hrow = stbl.rows[0]
        hrow._tr.get_or_add_trPr().append(OxmlElement("w:tblHeader"))
        hrow._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        hdr_bg = HEX_NAVY if zh_sec.level == 2 else HEX_HEADER_BG
        hdr_col = RGBColor(0xFF, 0xFF, 0xFF) if zh_sec.level == 2 else COLOR_NAVY
        for ci, htxt in enumerate((zh_sec.title, en_sec.title)):
            c = hrow.cells[ci]
            c.width = Cm(13.3)
            set_cell_shading(c, hdr_bg)
            set_cell_margins(c, top=65, bottom=65, left=110, right=110)
            set_cell_borders(c, bottom=("single", 8, HEX_NAVY))
            p = c.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            append_inline_markdown(p, htxt, FONT_EN_BODY, FONT_CN_HEAD, 10.5 if zh_sec.level == 2 else 9.8, True, False, hdr_col)

        for r_idx, (z_blks, e_blks) in enumerate(pairs):
            total_rows += 1
            if not z_blks or not e_blks:
                empty_cells += 1
            row = stbl.rows[r_idx + 1]
            # Avoid cantSplit on huge table/figure rows so Word doesn't clip tall rows
            is_tall = any(b.kind in ("table", "figure") for b in z_blks + e_blks)
            if not is_tall:
                row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))

            zc, ec = row.cells[0], row.cells[1]
            zc.width = Cm(13.3)
            ec.width = Cm(13.3)
            for idx_c, (cell, blks, is_zh) in enumerate(((zc, z_blks, True), (ec, e_blks, False))):
                set_cell_margins(cell, top=55, bottom=55, left=100, right=100)
                set_cell_borders(
                    cell,
                    bottom=("single", 4, HEX_BORDER_LIGHT),
                    right=("single", 4, HEX_BORDER_LIGHT) if idx_c == 0 else None,
                )
                render_blocks_into_cell(cell, blks, base_dir, is_zh=is_zh, is_ref=is_ref)

    out_docx_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out_docx_path))
    return {"sections": len(aligned_sections), "rows": total_rows, "empty_cells": empty_cells}


# ---------------------------------------------------------------------------
# Main Driver
# ---------------------------------------------------------------------------
def main():
    zh_md = SCRIPT_DIR / "manuscript_zh.md"
    en_md = SCRIPT_DIR / "manuscript_en.md"

    if not en_md.exists():
        print(f"[ERROR] Missing English manuscript: {en_md}", file=sys.stderr)
        sys.exit(1)
    if not zh_md.exists():
        print(f"[ERROR] Missing Chinese manuscript: {zh_md}", file=sys.stderr)
        sys.exit(1)

    # 1. Build JEBO English Word manuscript
    en_stats = build_english_docx(en_md, SCRIPT_DIR / "manuscript_en.docx")
    print(f"[OK] manuscript_en.docx: {en_stats}")

    # 2. Align Chinese and English manuscripts strictly 1:1 by canonical section key
    zh_title, zh_secs = parse_manuscript_sections(zh_md, is_zh=True)
    en_title, en_secs = parse_manuscript_sections(en_md, is_zh=False)

    en_by_key: Dict[str, SectionChunk] = {s.key: s for s in en_secs}
    aligned: List[Tuple[SectionChunk, SectionChunk, List[Tuple[List[Block], List[Block]]]]] = []
    missing_en_keys = []
    for zs in zh_secs:
        es = en_by_key.get(zs.key)
        if es is None:
            missing_en_keys.append(zs.key)
            continue
        pairs = pair_blocks_proportionally(zs.blocks, es.blocks)
        aligned.append((zs, es, pairs))

    extra_en_keys = [s.key for s in en_secs if s.key not in {z.key for z in zh_secs}]
    if missing_en_keys or extra_en_keys:
        print(f"[WARN] Section alignment mismatch: missing_en={missing_en_keys}, extra_en={extra_en_keys}", file=sys.stderr)

    # 3. Build Bilingual HTML, Markdown, and Landscape Word
    html_stats = build_bilingual_html(zh_title, en_title, aligned, SCRIPT_DIR / "manuscript_bilingual.html")
    print(f"[OK] manuscript_bilingual.html: {html_stats}")

    md_stats = build_bilingual_md(zh_title, en_title, aligned, SCRIPT_DIR / "manuscript_bilingual.md")
    print(f"[OK] manuscript_bilingual.md: {md_stats}")

    docx_stats = build_bilingual_docx(zh_title, en_title, aligned, SCRIPT_DIR, SCRIPT_DIR / "manuscript_bilingual.docx")
    print(f"[OK] manuscript_bilingual.docx: {docx_stats}")

    if html_stats["empty_cells"] > 0 or docx_stats["empty_cells"] > 0:
        print("[ERROR] Found empty cells in bilingual alignment!", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
