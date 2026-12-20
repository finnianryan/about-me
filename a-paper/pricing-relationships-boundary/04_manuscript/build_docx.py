#!/usr/bin/env python3
"""
Convert 04_manuscript/manuscript_zh.md into a publication-formatted Word document
(04_manuscript/manuscript_zh.docx) using python-docx.

Features:
- A4 page setup with running header (suppressed on first page) and centered page numbers
- SimSun (宋体) / Microsoft YaHei (微软雅黑) + Times New Roman / Cambria Math typography
- Academic H1-H3 hierarchy, centered Chinese/English title & abstract blocks
- Recursive LaTeX-to-Word inline & display math formatter with real subscripts/superscripts
- Three-line academic tables (三线表) with shaded header, repeating header rows, and cell padding
- Shaded left-border callout boxes for blockquotes and propositions
- Centered embedded PNG figures (aspect-ratio preserved via Pillow) with captions
- Hanging-indent References section
"""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path
from typing import List, Optional, Tuple

from PIL import Image
from docx import Document
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Inches, Pt, RGBColor


# ---------------------------------------------------------------------------
# Color Palette & Font Constants
# ---------------------------------------------------------------------------
COLOR_NAVY = RGBColor(0x1B, 0x36, 0x5D)
COLOR_BLUE = RGBColor(0x1F, 0x4E, 0x79)
COLOR_SLATE = RGBColor(0x2C, 0x3E, 0x50)
COLOR_BODY = RGBColor(0x1A, 0x1A, 0x1A)
COLOR_MUTED = RGBColor(0x55, 0x55, 0x55)

HEX_NAVY = "1B365D"
HEX_HEADER_BG = "EEF3F8"
HEX_ZEBRA_BG = "F9FBFD"
HEX_CALLOUT_BG = "F4F7FA"
HEX_EQ_BG = "FAFBFD"
HEX_BORDER_LIGHT = "D9E2EC"

FONT_CN_BODY = "SimSun"
FONT_CN_HEAD = "Microsoft YaHei"
FONT_EN_BODY = "Times New Roman"
FONT_MATH = "Cambria Math"


# ---------------------------------------------------------------------------
# XML Helpers
# ---------------------------------------------------------------------------
def set_run_font(
    run,
    en_font: str = FONT_EN_BODY,
    cn_font: str = FONT_CN_BODY,
    size_pt: Optional[float] = None,
    bold: Optional[bool] = None,
    italic: Optional[bool] = None,
    color: Optional[RGBColor] = None,
    underline: Optional[bool] = None,
):
    run.font.name = en_font
    rPr = run._r.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    rFonts.set(qn("w:ascii"), en_font)
    rFonts.set(qn("w:hAnsi"), en_font)
    rFonts.set(qn("w:cs"), en_font)
    rFonts.set(qn("w:eastAsia"), cn_font)
    if size_pt is not None:
        run.font.size = Pt(size_pt)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic
    if color is not None:
        run.font.color.rgb = color
    if underline is not None:
        run.underline = underline


def set_paragraph_shading(paragraph, fill_hex: str):
    pPr = paragraph._p.get_or_add_pPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    pPr.append(shd)


def set_paragraph_borders(
    paragraph,
    left: Optional[Tuple[str, int, str]] = None,
    top: Optional[Tuple[str, int, str]] = None,
    bottom: Optional[Tuple[str, int, str]] = None,
    right: Optional[Tuple[str, int, str]] = None,
    space: int = 8,
):
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    for side, spec in (("left", left), ("top", top), ("bottom", bottom), ("right", right)):
        if spec:
            val, sz, color = spec
            el = OxmlElement(f"w:{side}")
            el.set(qn("w:val"), val)
            el.set(qn("w:sz"), str(sz))
            el.set(qn("w:space"), str(space))
            el.set(qn("w:color"), color)
            pBdr.append(el)
    pPr.append(pBdr)


def set_cell_shading(cell, fill_hex: str):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)


def set_cell_margins(cell, top=70, bottom=70, left=110, right=110):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for side, val in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def set_cell_borders(cell, top=None, bottom=None, left=None, right=None):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = tcPr.find(qn("w:tcBorders"))
    if tcBorders is None:
        tcBorders = OxmlElement("w:tcBorders")
        tcPr.append(tcBorders)
    for side, spec in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        if spec is not None:
            val, sz, color = spec
            existing = tcBorders.find(qn(f"w:{side}"))
            if existing is not None:
                tcBorders.remove(existing)
            el = OxmlElement(f"w:{side}")
            el.set(qn("w:val"), val)
            if sz is not None:
                el.set(qn("w:sz"), str(sz))
            if color is not None:
                el.set(qn("w:color"), color)
            tcBorders.append(el)


def set_table_borders_none(table):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '  <w:top w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        '  <w:left w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        '  <w:bottom w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        '  <w:right w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        '  <w:insideH w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        '  <w:insideV w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        '</w:tblBorders>'
    )
    tblPr.append(borders)


def add_page_number_field(paragraph):
    run_pre = paragraph.add_run("— ")
    set_run_font(run_pre, FONT_EN_BODY, FONT_CN_BODY, size_pt=9, color=COLOR_MUTED)

    run_fld = paragraph.add_run()
    set_run_font(run_fld, FONT_EN_BODY, FONT_CN_BODY, size_pt=9, color=COLOR_MUTED)
    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls("w"))
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls("w"))
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls("w"))
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls("w"))
    run_fld._r.append(fldChar1)
    run_fld._r.append(instrText)
    run_fld._r.append(fldChar2)
    run_fld._r.append(fldChar3)

    run_post = paragraph.add_run(" —")
    set_run_font(run_post, FONT_EN_BODY, FONT_CN_BODY, size_pt=9, color=COLOR_MUTED)


# ---------------------------------------------------------------------------
# Recursive LaTeX Math -> Rich Word Runs Converter
# ---------------------------------------------------------------------------
LATEX_SYMBOLS = {
    # Greek lowercase
    "alpha": "α", "beta": "β", "gamma": "γ", "delta": "δ", "epsilon": "ε",
    "varepsilon": "ε", "zeta": "ζ", "eta": "η", "theta": "θ", "vartheta": "ϑ",
    "iota": "ι", "kappa": "κ", "lambda": "λ", "mu": "μ", "nu": "ν",
    "xi": "ξ", "pi": "π", "varpi": "ϖ", "rho": "ρ", "varrho": "ϱ",
    "sigma": "σ", "varsigma": "ς", "tau": "τ", "upsilon": "υ", "phi": "φ",
    "varphi": "ϕ", "chi": "χ", "psi": "ψ", "omega": "ω",
    # Greek uppercase
    "Gamma": "Γ", "Delta": "Δ", "Theta": "Θ", "Lambda": "Λ", "Xi": "Ξ",
    "Pi": "Π", "Sigma": "Σ", "Upsilon": "Υ", "Phi": "Φ", "Psi": "Ψ", "Omega": "Ω",
    # Relations & operators
    "le": "≤", "leq": "≤", "ge": "≥", "geq": "≥", "ne": "≠", "neq": "≠",
    "approx": "≈", "equiv": "≡", "sim": "∼", "simeq": "≃", "cong": "≅",
    "propto": "∝", "ll": "≪", "gg": "≫", "prec": "≺", "succ": "≻",
    "times": "×", "cdot": "·", "cdots": "⋯", "ldots": "…", "dots": "…",
    "vdots": "⋮", "pm": "±", "mp": "∓", "div": "÷", "circ": "∘", "ast": "*",
    "star": "⋆", "dagger": "†", "ddagger": "‡", "infty": "∞", "partial": "∂",
    "nabla": "∇", "sum": "∑", "prod": "∏", "int": "∫", "ell": "ℓ",
    "in": "∈", "notin": "∉", "subset": "⊂", "subseteq": "⊆", "supset": "⊃",
    "supseteq": "⊇", "cup": "∪", "cap": "∩", "emptyset": "∅", "varnothing": "∅",
    "forall": "∀", "exists": "∃", "neg": "¬", "land": "∧", "lor": "∨",
    "to": "→", "rightarrow": "→", "leftarrow": "←", "leftrightarrow": "↔",
    "Rightarrow": "⇒", "Leftarrow": "⇐", "Leftrightarrow": "⟺", "iff": "⟺",
    "implies": "⟹", "mapsto": "↦", "uparrow": "↑", "downarrow": "↓",
    "mid": "|", "vert": "|", "Vert": "‖", "parallel": "∥", "perp": "⊥",
    "lceil": "⌈", "rceil": "⌉", "lfloor": "⌊", "rfloor": "⌋",
    "langle": "⟨", "rangle": "⟩", "implies": "⟹",
    "prime": "′", "angle": "∠", "triangle": "△", "square": "□", "blacksquare": "■",
    "qed": "■", "checkmark": "✓",
    # Spacing
    "quad": "  ", "qquad": "    ", ",": " ", ";": " ", ":": " ", "!": "", " ": " ",
    # Escaped punctuation
    "%": "%", "$": "$", "&": "&", "_": "_", "#": "#", "{": "{", "}": "}",
}

LATEX_FUNCTIONS = {
    "max", "min", "sup", "inf", "lim", "limsup", "liminf", "arg", "argmax", "argmin",
    "ln", "log", "exp", "sin", "cos", "tan", "det", "dim", "Pr", "Var", "Cov", "E",
    "sgn", "sign", "diag", "tr", "rank",
}

BLACKBOARD_MAP = {
    "E": "𝔼", "R": "ℝ", "N": "ℕ", "Z": "ℤ", "Q": "ℚ", "P": "ℙ", "I": "𝕀", "1": "𝟙",
}

CAL_MAP = {
    "F": "ℱ", "O": "𝒪", "S": "𝒮", "A": "𝒜", "B": "ℬ", "C": "𝒞", "D": "𝒟",
    "E": "ℰ", "G": "𝒢", "H": "ℋ", "I": "ℐ", "L": "ℒ", "M": "ℳ", "N": "𝒩",
    "P": "𝒫", "R": "ℛ", "T": "𝒯", "U": "𝒰", "V": "𝒱", "W": "𝒲", "X": "𝒳",
}

ACCENT_COMBINING = {
    "bar": "\u0304",
    "overline": "\u0304",
    "hat": "\u0302",
    "widehat": "\u0302",
    "tilde": "\u0303",
    "widetilde": "\u0303",
    "dot": "\u0307",
    "ddot": "\u0308",
    "vec": "\u20D7",
}


def _extract_brace_group(s: str, pos: int) -> Tuple[str, int]:
    """Extract content inside {...} starting at pos (where s[pos] == '{')."""
    if pos >= len(s) or s[pos] != "{":
        return "", pos
    depth = 0
    start = pos + 1
    i = pos
    while i < len(s):
        ch = s[i]
        if ch == "\\" and i + 1 < len(s):
            i += 2
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return s[start:i], i + 1
        i += 1
    return s[start:], len(s)


def _extract_arg(s: str, pos: int) -> Tuple[str, int]:
    """Extract a LaTeX argument: either {...} or a single command/character."""
    while pos < len(s) and s[pos].isspace():
        pos += 1
    if pos >= len(s):
        return "", pos
    if s[pos] == "{":
        return _extract_brace_group(s, pos)
    if s[pos] == "\\":
        j = pos + 1
        if j < len(s) and not s[j].isalpha():
            return s[pos : j + 1], j + 1
        while j < len(s) and s[j].isalpha():
            j += 1
        return s[pos:j], j
    return s[pos], pos + 1


# A math token is (text, script_mode, upright, underline, bold)
# script_mode in {None, "sub", "sup"}
MathToken = Tuple[str, Optional[str], bool, bool, bool]


def _flatten_to_plain(tokens: List[MathToken]) -> str:
    return "".join(t[0] for t in tokens)


def _needs_parens_for_frac(text: str) -> bool:
    t = text.strip()
    if len(t) <= 3 and not any(op in t for op in ("+", "-", " ", "/")):
        return False
    # Check if already wrapped in matching parentheses
    if t.startswith("(") and t.endswith(")"):
        depth = 0
        wrapped = True
        for idx, ch in enumerate(t):
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
                if depth == 0 and idx < len(t) - 1:
                    wrapped = False
                    break
        if wrapped:
            return False
    return any(op in t for op in ("+", "-", " ", "/"))


def parse_latex_to_tokens(
    expr: str,
    script: Optional[str] = None,
    upright: bool = False,
    underline: bool = False,
    bold: bool = False,
) -> List[MathToken]:
    """Recursively convert a LaTeX math string into structured formatting tokens."""
    # Pre-clean environments like \begin{aligned} ... \end{aligned} and \begin{cases} ... \end{cases}
    expr = expr.strip()
    expr = re.sub(r"\\begin\{(?:aligned|align\*?|equation\*?|gather\*?)\}", "", expr)
    expr = re.sub(r"\\end\{(?:aligned|align\*?|equation\*?|gather\*?)\}", "", expr)
    expr = re.sub(r"\\begin\{cases\}", "{ ", expr)
    expr = re.sub(r"\\end\{cases\}", " }", expr)
    expr = re.sub(r"\\tag\{([^}]*)\}", r"    (\1)", expr)
    expr = re.sub(r"\\label\{[^}]*\}", "", expr)
    expr = re.sub(r"\\displaystyle\b", "", expr)
    expr = re.sub(r"\\textstyle\b", "", expr)
    expr = re.sub(r"\\scriptstyle\b", "", expr)
    expr = re.sub(r"\\big[lrm]?\b|\\Big[lrm]?\b|\\bigg[lrm]?\b|\\Bigg[lrm]?\b", "", expr)
    expr = re.sub(r"\\left\s*([(\[|.])", lambda m: "" if m.group(1) == "." else m.group(1), expr)
    expr = re.sub(r"\\right\s*([)\]|.])", lambda m: "" if m.group(1) == "." else m.group(1), expr)
    expr = re.sub(r"\\left\s*\\lceil", r"\\lceil", expr)
    expr = re.sub(r"\\right\s*\\rceil", r"\\rceil", expr)
    expr = re.sub(r"\\left\s*\\lfloor", r"\\lfloor", expr)
    expr = re.sub(r"\\right\s*\\rfloor", r"\\rfloor", expr)
    expr = re.sub(r"\\left\s*\\\{", r"\\{", expr)
    expr = re.sub(r"\\right\s*\\\}", r"\\}", expr)
    expr = re.sub(r"\\middle\s*\|", " | ", expr)
    expr = re.sub(r"\\\\\s*\[\d+(?:pt|em|ex|mm|cm)\]", r"\\\\", expr)

    tokens: List[MathToken] = []
    i = 0
    n = len(expr)

    while i < n:
        ch = expr[i]

        # Line break in aligned/cases -> semicolon or newline
        if ch == "\\" and i + 1 < n and expr[i + 1] == "\\":
            tokens.append(("\n", script, True, underline, bold))
            i += 2
            continue

        # Alignment tab &
        if ch == "&":
            tokens.append((" ", script, True, underline, bold))
            i += 1
            continue

        # Grouping braces
        if ch == "{":
            inner, i = _extract_brace_group(expr, i)
            tokens.extend(parse_latex_to_tokens(inner, script, upright, underline, bold))
            continue

        # Subscript / Superscript
        if ch in ("_", "^"):
            mode = "sub" if ch == "_" else "sup"
            arg, i = _extract_arg(expr, i + 1)
            # If already inside sub/sup, keep current script mode cleanly
            eff_mode = script if script is not None else mode
            tokens.extend(parse_latex_to_tokens(arg, eff_mode, upright, underline, bold))
            continue

        # LaTeX command
        if ch == "\\":
            j = i + 1
            if j < n and not expr[j].isalpha():
                cmd = expr[j]
                i = j + 1
                if cmd in LATEX_SYMBOLS:
                    tokens.append((LATEX_SYMBOLS[cmd], script, True, underline, bold))
                else:
                    tokens.append((cmd, script, True, underline, bold))
                continue

            while j < n and expr[j].isalpha():
                j += 1
            cmd = expr[i + 1 : j]
            i = j

            if cmd in ("frac", "dfrac", "tfrac"):
                num_raw, i = _extract_arg(expr, i)
                den_raw, i = _extract_arg(expr, i)
                num_toks = parse_latex_to_tokens(num_raw, script, upright, underline, bold)
                den_toks = parse_latex_to_tokens(den_raw, script, upright, underline, bold)
                num_plain = _flatten_to_plain(num_toks)
                den_plain = _flatten_to_plain(den_toks)
                if _needs_parens_for_frac(num_plain):
                    tokens.append(("(", script, True, underline, bold))
                    tokens.extend(num_toks)
                    tokens.append((")", script, True, underline, bold))
                else:
                    tokens.extend(num_toks)
                tokens.append((" / ", script, True, underline, bold))
                if _needs_parens_for_frac(den_plain):
                    tokens.append(("(", script, True, underline, bold))
                    tokens.extend(den_toks)
                    tokens.append((")", script, True, underline, bold))
                else:
                    tokens.extend(den_toks)
                continue

            if cmd == "sqrt":
                # Optional [n] root
                if i < n and expr[i] == "[":
                    end_b = expr.find("]", i)
                    if end_b != -1:
                        root_idx = expr[i + 1 : end_b]
                        i = end_b + 1
                        tokens.append((root_idx, "sup", True, underline, bold))
                arg, i = _extract_arg(expr, i)
                inner_toks = parse_latex_to_tokens(arg, script, upright, underline, bold)
                inner_plain = _flatten_to_plain(inner_toks)
                tokens.append(("√", script, True, underline, bold))
                if len(inner_plain) > 1:
                    tokens.append(("(", script, True, underline, bold))
                    tokens.extend(inner_toks)
                    tokens.append((")", script, True, underline, bold))
                else:
                    tokens.extend(inner_toks)
                continue

            if cmd in ("text", "mathrm", "textrm", "operatorname", "mbox"):
                arg, i = _extract_arg(expr, i)
                tokens.extend(parse_latex_to_tokens(arg, script, True, underline, bold))
                continue

            if cmd in ("mathbf", "boldsymbol", "bm", "textbf"):
                arg, i = _extract_arg(expr, i)
                tokens.extend(parse_latex_to_tokens(arg, script, upright, underline, True))
                continue

            if cmd == "underline":
                arg, i = _extract_arg(expr, i)
                tokens.extend(parse_latex_to_tokens(arg, script, upright, True, bold))
                continue

            if cmd == "mathbb":
                arg, i = _extract_arg(expr, i)
                mapped = "".join(BLACKBOARD_MAP.get(c, c) for c in arg)
                tokens.append((mapped, script, True, underline, bold))
                continue

            if cmd == "mathcal":
                arg, i = _extract_arg(expr, i)
                mapped = "".join(CAL_MAP.get(c, c) for c in arg)
                tokens.append((mapped, script, True, underline, bold))
                continue

            if cmd in ACCENT_COMBINING:
                arg, i = _extract_arg(expr, i)
                inner_toks = parse_latex_to_tokens(arg, script, upright, underline, bold)
                comb = ACCENT_COMBINING[cmd]
                if inner_toks:
                    first_txt, sc, up, ul, bd = inner_toks[0]
                    if first_txt:
                        first_txt = first_txt[0] + comb + first_txt[1:]
                    tokens.append((first_txt, sc, up, ul, bd))
                    tokens.extend(inner_toks[1:])
                continue

            if cmd in ("underbrace", "overbrace"):
                arg, i = _extract_arg(expr, i)
                inner_toks = parse_latex_to_tokens(arg, script, upright, underline, bold)
                tokens.append(("[", script, True, underline, bold))
                tokens.extend(inner_toks)
                tokens.append(("]", script, True, underline, bold))
                # If followed immediately by _{label} or ^{label}, render as inline annotation
                while i < n and expr[i].isspace():
                    i += 1
                if i < n and expr[i] in ("_", "^"):
                    lbl, i = _extract_arg(expr, i + 1)
                    lbl_toks = parse_latex_to_tokens(lbl, "sub", True, underline, bold)
                    tokens.extend(lbl_toks)
                continue

            if cmd in ("left", "right", "middle", "limits", "nolimits", "nonumber"):
                continue

            if cmd == "arg":
                rest = expr[i:].lstrip()
                if rest.startswith("\\max"):
                    tokens.append(("arg max", script, True, underline, bold))
                    i = expr.index("\\max", i) + 4
                    continue
                if rest.startswith("\\min"):
                    tokens.append(("arg min", script, True, underline, bold))
                    i = expr.index("\\min", i) + 4
                    continue
                tokens.append(("arg", script, True, underline, bold))
                continue

            if cmd in LATEX_FUNCTIONS:
                tokens.append((cmd, script, True, underline, bold))
                continue

            if cmd in LATEX_SYMBOLS:
                sym = LATEX_SYMBOLS[cmd]
                is_up = not (len(sym) == 1 and "α" <= sym <= "ω")
                tokens.append((sym, script, is_up or upright, underline, bold))
                continue

            # Fallback: output command name cleanly
            tokens.append((cmd, script, True, underline, bold))
            continue

        # Prime character
        if ch == "'":
            tokens.append(("′", script, True, underline, bold))
            i += 1
            continue

        # Minus sign
        if ch == "-":
            tokens.append(("−", script, True, underline, bold))
            i += 1
            continue

        # Collapse whitespace
        if ch.isspace():
            while i < n and expr[i].isspace():
                i += 1
            if tokens and not tokens[-1][0].endswith(" "):
                tokens.append((" ", script, True, underline, bold))
            continue

        # Letters (variables in math mode are italic unless upright=True)
        if ch.isalpha() and ord(ch) < 128:
            tokens.append((ch, script, upright, underline, bold))
            i += 1
            continue

        # Digits, CJK, punctuation
        tokens.append((ch, script, True, underline, bold))
        i += 1

    # Merge adjacent tokens with identical styling
    merged: List[MathToken] = []
    for tok in tokens:
        if merged and merged[-1][1:] == tok[1:] and tok[0] != "\n" and merged[-1][0] != "\n":
            merged[-1] = (merged[-1][0] + tok[0],) + tok[1:]
        else:
            merged.append(tok)
    return merged


def append_math_runs(
    paragraph,
    latex_expr: str,
    size_pt: float = 10.5,
    color: RGBColor = COLOR_BODY,
    base_bold: bool = False,
):
    tokens = parse_latex_to_tokens(latex_expr, bold=base_bold)
    for text, script, upright, ul, bd in tokens:
        if text == "\n":
            paragraph.add_run().add_break()
            continue
        run = paragraph.add_run(text)
        set_run_font(
            run,
            en_font=FONT_MATH,
            cn_font=FONT_CN_BODY,
            size_pt=size_pt,
            bold=bd or base_bold,
            italic=not upright,
            color=color,
            underline=ul if ul else None,
        )
        if script == "sub":
            run.font.subscript = True
        elif script == "sup":
            run.font.superscript = True


# ---------------------------------------------------------------------------
# Inline Markdown Parser (bold, italic, inline code, inline $math$)
# ---------------------------------------------------------------------------
INLINE_PATTERN = re.compile(
    r"(\$\$.+?\$\$|"           # inline double-dollar (rare)
    r"\$(?!\s)(?:\\.|[^$\\])+(?<!\s)\$|"  # inline math $...$
    r"\*\*\*.+?\*\*\*|"        # bold+italic
    r"\*\*(?:\\.|[^*])+\*\*|"  # bold
    r"\*(?!\s)(?:\\.|[^*])+(?<!\s)\*|"  # italic
    r"`[^`]+`)"                # inline code
)


def append_inline_markdown(
    paragraph,
    text: str,
    en_font: str = FONT_EN_BODY,
    cn_font: str = FONT_CN_BODY,
    size_pt: float = 10.5,
    base_bold: bool = False,
    base_italic: bool = False,
    color: RGBColor = COLOR_BODY,
):
    # Clean escaped markdown characters if any
    pos = 0
    for m in INLINE_PATTERN.finditer(text):
        if m.start() > pos:
            plain = text[pos : m.start()]
            run = paragraph.add_run(plain)
            set_run_font(run, en_font, cn_font, size_pt, base_bold, base_italic, color)

        tok = m.group(0)
        if tok.startswith("$$") and tok.endswith("$$"):
            append_math_runs(paragraph, tok[2:-2], size_pt=size_pt, color=color, base_bold=base_bold)
        elif tok.startswith("$") and tok.endswith("$"):
            append_math_runs(paragraph, tok[1:-1], size_pt=size_pt, color=color, base_bold=base_bold)
        elif tok.startswith("***") and tok.endswith("***"):
            append_inline_markdown(
                paragraph, tok[3:-3], en_font, cn_font, size_pt, True, True, color
            )
        elif tok.startswith("**") and tok.endswith("**"):
            append_inline_markdown(
                paragraph, tok[2:-2], en_font, cn_font, size_pt, True, base_italic, color
            )
        elif tok.startswith("*") and tok.endswith("*"):
            append_inline_markdown(
                paragraph, tok[1:-1], en_font, cn_font, size_pt, base_bold, True, color
            )
        elif tok.startswith("`") and tok.endswith("`"):
            run = paragraph.add_run(tok[1:-1])
            set_run_font(run, "Consolas", cn_font, size_pt - 0.5, base_bold, False, COLOR_SLATE)
        pos = m.end()

    if pos < len(text):
        tail = text[pos:]
        run = paragraph.add_run(tail)
        set_run_font(run, en_font, cn_font, size_pt, base_bold, base_italic, color)


# ---------------------------------------------------------------------------
# Document Styling & Block Builders
# ---------------------------------------------------------------------------
def configure_document(doc: Document, running_title: str):
    for section in doc.sections:
        section.page_width = Cm(21.0)
        section.page_height = Cm(29.7)
        section.top_margin = Cm(2.54)
        section.bottom_margin = Cm(2.54)
        section.left_margin = Cm(2.75)
        section.right_margin = Cm(2.75)
        section.different_first_page_header_footer = True

        # Running Header (pages 2+)
        hdr = section.header
        hp = hdr.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        hp.paragraph_format.space_after = Pt(4)
        hrun = hp.add_run(running_title)
        set_run_font(hrun, FONT_EN_BODY, FONT_CN_BODY, size_pt=8.5, color=COLOR_MUTED)
        set_paragraph_borders(hp, bottom=("single", 4, HEX_BORDER_LIGHT), space=3)

        # Footer (pages 2+)
        ftr = section.footer
        fp = ftr.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        add_page_number_field(fp)

        # First-page footer also gets page number? Usually omitted on page 1 in journals.
        ffp = section.first_page_footer.paragraphs[0]
        ffp.text = ""

    # Base Normal style
    normal = doc.styles["Normal"]
    normal.font.name = FONT_EN_BODY
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = COLOR_BODY
    rPr = normal.element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    rFonts.set(qn("w:ascii"), FONT_EN_BODY)
    rFonts.set(qn("w:hAnsi"), FONT_EN_BODY)
    rFonts.set(qn("w:eastAsia"), FONT_CN_BODY)


def is_mostly_ascii(text: str) -> bool:
    alpha = [c for c in text if c.isalpha()]
    if not alpha:
        return False
    ascii_cnt = sum(1 for c in alpha if ord(c) < 128)
    return (ascii_cnt / len(alpha)) > 0.75


def add_title_block(doc: Document, title_text: str):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.25
    append_inline_markdown(
        p, title_text, en_font=FONT_EN_BODY, cn_font=FONT_CN_HEAD,
        size_pt=16.5, base_bold=True, color=COLOR_NAVY
    )


def add_english_subtitle(doc: Document, text: str):
    cleaned = text.strip()
    if cleaned.startswith("*") and cleaned.endswith("*") and not cleaned.startswith("**"):
        cleaned = cleaned[1:-1].strip()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(12)
    p.paragraph_format.line_spacing = 1.2
    append_inline_markdown(
        p, cleaned, en_font=FONT_EN_BODY, cn_font=FONT_CN_BODY,
        size_pt=11.5, base_bold=False, base_italic=True, color=COLOR_SLATE
    )


def add_heading_custom(doc: Document, level: int, text: str):
    p = doc.add_paragraph()
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.first_line_indent = Pt(0)
    if level == 2:
        p.paragraph_format.space_before = Pt(15)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.25
        append_inline_markdown(
            p, text, en_font=FONT_EN_BODY, cn_font=FONT_CN_HEAD,
            size_pt=13.5, base_bold=True, color=COLOR_NAVY
        )
        set_paragraph_borders(p, bottom=("single", 6, HEX_BORDER_LIGHT), space=3)
    elif level == 3:
        p.paragraph_format.space_before = Pt(11)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.25
        append_inline_markdown(
            p, text, en_font=FONT_EN_BODY, cn_font=FONT_CN_HEAD,
            size_pt=11.5, base_bold=True, color=COLOR_BLUE
        )
    else:
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.2
        append_inline_markdown(
            p, text, en_font=FONT_EN_BODY, cn_font=FONT_CN_HEAD,
            size_pt=10.5, base_bold=True, color=COLOR_SLATE
        )
    return p


def add_body_paragraph(
    doc: Document,
    text: str,
    indent: bool = True,
    is_reference: bool = False,
    centered: bool = False,
    keep_with_next: bool = False,
    space_after: float = 5.0,
    size_pt: float = 10.5,
):
    p = doc.add_paragraph()
    p.paragraph_format.keep_with_next = keep_with_next
    if is_reference:
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.left_indent = Cm(0.75)
        p.paragraph_format.first_line_indent = Cm(-0.75)
        p.paragraph_format.line_spacing = 1.18
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(4.5)
        append_inline_markdown(p, text, size_pt=9.5, color=COLOR_BODY)
        return p

    if centered:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.first_line_indent = Pt(0)
    else:
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        if indent and not is_mostly_ascii(text):
            p.paragraph_format.first_line_indent = Pt(21)  # 2 Chinese chars at 10.5pt
        else:
            p.paragraph_format.first_line_indent = Pt(0)

    p.paragraph_format.line_spacing = 1.38
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    append_inline_markdown(p, text, size_pt=size_pt, color=COLOR_BODY)
    return p


def add_display_equation(doc: Document, latex_expr: str):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Pt(0)
    p.paragraph_format.left_indent = Cm(0.5)
    p.paragraph_format.right_indent = Cm(0.5)
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.25
    set_paragraph_shading(p, HEX_EQ_BG)
    append_math_runs(p, latex_expr, size_pt=10.5, color=COLOR_BODY)
    return p


def add_blockquote_box(doc: Document, lines: List[str]):
    """Render contiguous blockquote lines inside a styled academic callout box,
    preserving nested numbered/bullet items and centered display equations."""
    # Parse into typed blocks: ("text", str) or ("eq", str)
    blocks: List[Tuple[str, str]] = []
    buf: List[str] = []

    def flush_buf():
        if buf:
            blocks.append(("text", " ".join(buf)))
            buf.clear()

    idx_l = 0
    while idx_l < len(lines):
        s = lines[idx_l].strip()
        if not s:
            flush_buf()
            idx_l += 1
            continue
        if s.startswith("$$"):
            flush_buf()
            if s.endswith("$$") and len(s) > 4:
                blocks.append(("eq", s[2:-2].strip()))
                idx_l += 1
            else:
                eq_parts = [s[2:]]
                idx_l += 1
                while idx_l < len(lines):
                    cur = lines[idx_l].strip()
                    if cur.endswith("$$"):
                        eq_parts.append(cur[:-2])
                        idx_l += 1
                        break
                    eq_parts.append(cur)
                    idx_l += 1
                blocks.append(("eq", "\n".join(eq_parts).strip()))
            continue
        if re.match(r"^(?:\d+\.|[-*+])\s+", s):
            flush_buf()
            buf.append(s)
            idx_l += 1
            continue
        buf.append(s)
        idx_l += 1
    flush_buf()

    for idx, (kind, blk) in enumerate(blocks):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.55)
        p.paragraph_format.right_indent = Cm(0.4)
        p.paragraph_format.first_line_indent = Pt(0)
        p.paragraph_format.line_spacing = 1.32
        p.paragraph_format.space_before = Pt(6 if idx == 0 else 2)
        p.paragraph_format.space_after = Pt(6 if idx == len(blocks) - 1 else 3)
        if idx < len(blocks) - 1:
            p.paragraph_format.keep_with_next = True
        set_paragraph_shading(p, HEX_CALLOUT_BG)
        set_paragraph_borders(p, left=("single", 18, HEX_NAVY), space=8)
        if kind == "eq":
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            append_math_runs(p, blk, size_pt=10.0, color=COLOR_SLATE)
        else:
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            append_inline_markdown(p, blk, size_pt=10.0, color=COLOR_SLATE)


def add_list_item(doc: Document, marker: str, text: str, level: int = 0):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    base_indent = 0.75 + level * 0.55
    p.paragraph_format.left_indent = Cm(base_indent)
    p.paragraph_format.first_line_indent = Cm(-0.45)
    p.paragraph_format.line_spacing = 1.35
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(3.5)

    mrun = p.add_run(f"{marker} ")
    set_run_font(mrun, FONT_EN_BODY, FONT_CN_BODY, size_pt=10.5, bold=True, color=COLOR_BLUE)
    append_inline_markdown(p, text, size_pt=10.5, color=COLOR_BODY)
    return p


def add_markdown_table(doc: Document, header: List[str], rows: List[List[str]]):
    ncols = len(header)
    table = doc.add_table(rows=1 + len(rows), cols=ncols)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True
    set_table_borders_none(table)

    # Header row
    hdr_row = table.rows[0]
    trPr = hdr_row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:tblHeader"))
    trPr.append(OxmlElement("w:cantSplit"))

    for c_idx, cell_text in enumerate(header):
        cell = hdr_row.cells[c_idx]
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        set_cell_shading(cell, HEX_HEADER_BG)
        set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
        set_cell_borders(
            cell,
            top=("single", 12, HEX_NAVY),
            bottom=("single", 8, HEX_NAVY),
        )
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.15
        append_inline_markdown(
            p, cell_text.strip(), en_font=FONT_EN_BODY, cn_font=FONT_CN_HEAD,
            size_pt=9.2, base_bold=True, color=COLOR_NAVY
        )

    # Data rows
    for r_idx, row_vals in enumerate(rows):
        row = table.rows[r_idx + 1]
        r_trPr = row._tr.get_or_add_trPr()
        r_trPr.append(OxmlElement("w:cantSplit"))
        is_last = r_idx == len(rows) - 1
        bg = HEX_ZEBRA_BG if r_idx % 2 == 1 else None

        for c_idx in range(ncols):
            val = row_vals[c_idx].strip() if c_idx < len(row_vals) else ""
            cell = row.cells[c_idx]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            if bg:
                set_cell_shading(cell, bg)
            set_cell_margins(cell, top=65, bottom=65, left=100, right=100)
            set_cell_borders(
                cell,
                bottom=("single", 12, HEX_NAVY) if is_last else ("single", 4, HEX_BORDER_LIGHT),
            )
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if c_idx > 0 or len(val) > 12 else WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.18
            append_inline_markdown(p, val, size_pt=9.0, color=COLOR_BODY)

    # Small spacer after table
    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(6)
    return table


def add_figure(doc: Document, caption: str, img_path: Path) -> bool:
    if not img_path.exists():
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(f"[缺失图片: {img_path}]")
        set_run_font(r, size_pt=10, bold=True, color=RGBColor(0xC0, 0x39, 0x2B))
        return False

    with Image.open(img_path) as im:
        w_px, h_px = im.size

    max_w_cm = 14.8
    max_h_cm = 16.5
    aspect = h_px / max(w_px, 1)
    target_w = max_w_cm
    if target_w * aspect > max_h_cm:
        target_w = max_h_cm / aspect

    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.first_line_indent = Pt(0)
    p_img.paragraph_format.space_before = Pt(8)
    p_img.paragraph_format.space_after = Pt(3)
    p_img.paragraph_format.keep_with_next = True
    run_img = p_img.add_run()
    run_img.add_picture(str(img_path), width=Cm(target_w))

    if caption.strip():
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.first_line_indent = Pt(0)
        p_cap.paragraph_format.space_before = Pt(0)
        p_cap.paragraph_format.space_after = Pt(10)
        p_cap.paragraph_format.line_spacing = 1.2
        append_inline_markdown(
            p_cap, caption.strip(), en_font=FONT_EN_BODY, cn_font=FONT_CN_HEAD,
            size_pt=9.5, base_bold=False, color=COLOR_SLATE
        )
    return True


# ---------------------------------------------------------------------------
# Markdown Block Parser
# ---------------------------------------------------------------------------
def split_table_row(line: str) -> List[str]:
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    # Split on unescaped pipes
    return [c.strip() for c in re.split(r"(?<!\\)\|", s)]


def is_table_separator(line: str) -> bool:
    s = line.strip()
    if "|" not in s:
        return False
    cells = split_table_row(s)
    return bool(cells) and all(re.match(r"^:?-{2,}:?$", c) for c in cells if c != "")


def convert_markdown_to_docx(md_path: Path, docx_path: Path) -> dict:
    text = md_path.read_text(encoding="utf-8")
    lines = text.splitlines()

    # Extract title for running header
    running_title = "人际关系可以被最优定价吗？——经济学理性框架的适用边界、古德哈特定律与关系异化"
    for ln in lines[:15]:
        if ln.startswith("# "):
            running_title = ln[2:].strip()
            break

    doc = Document()
    configure_document(doc, running_title)

    stats = {
        "headings": 0,
        "paragraphs": 0,
        "tables": 0,
        "figures": 0,
        "equations": 0,
        "blockquotes": 0,
        "missing_figures": [],
    }

    i = 0
    n = len(lines)
    in_references = False
    seen_title = False
    just_saw_title = False

    while i < n:
        line = lines[i]
        stripped = line.strip()

        # Blank line
        if not stripped:
            i += 1
            continue

        # Horizontal rule
        if re.match(r"^[-*_]{3,}$", stripped):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(4)
            set_paragraph_borders(p, bottom=("single", 6, HEX_BORDER_LIGHT), space=1)
            i += 1
            continue

        # Document Title (# ...)
        if stripped.startswith("# ") and not seen_title:
            add_title_block(doc, stripped[2:].strip())
            seen_title = True
            just_saw_title = True
            stats["headings"] += 1
            i += 1
            continue

        # Optional English title line immediately after H1
        if just_saw_title and (
            stripped.startswith("## *")
            or (stripped.startswith("*") and stripped.endswith("*") and is_mostly_ascii(stripped))
            or (stripped.startswith("**") and stripped.endswith("**") and is_mostly_ascii(stripped))
        ):
            clean_sub = stripped.lstrip("#").strip()
            if clean_sub.startswith("**") and clean_sub.endswith("**"):
                clean_sub = clean_sub[2:-2].strip()
            add_english_subtitle(doc, clean_sub)
            just_saw_title = False
            i += 1
            continue
        just_saw_title = False

        # Headings (##, ###, ####)
        hm = re.match(r"^(#{1,4})\s+(.+)$", stripped)
        if hm:
            lvl = len(hm.group(1))
            htext = hm.group(2).strip()
            if lvl == 2:
                if any(k in htext for k in ("参考文献", "References")):
                    in_references = True
                elif any(k in htext for k in ("附录", "Appendix")):
                    in_references = False
                else:
                    in_references = False
            add_heading_custom(doc, max(lvl, 2), htext)
            stats["headings"] += 1
            i += 1
            continue

        # Display Math Block ($$ ... $$)
        if stripped.startswith("$$"):
            if stripped.endswith("$$") and len(stripped) > 4:
                eq_body = stripped[2:-2].strip()
                i += 1
            else:
                eq_lines = [stripped[2:]]
                i += 1
                while i < n:
                    cur = lines[i].strip()
                    if cur.endswith("$$"):
                        eq_lines.append(cur[:-2])
                        i += 1
                        break
                    eq_lines.append(lines[i])
                    i += 1
                eq_body = "\n".join(eq_lines).strip()
            add_display_equation(doc, eq_body)
            stats["equations"] += 1
            continue

        # Embedded Figure: ![caption](path)
        img_m = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)\s*$", stripped)
        if img_m:
            cap = img_m.group(1).strip()
            rel_path = img_m.group(2).strip()
            img_path = (md_path.parent / rel_path).resolve()
            ok = add_figure(doc, cap, img_path)
            if ok:
                stats["figures"] += 1
            else:
                stats["missing_figures"].append(str(img_path))
            i += 1
            continue

        # Markdown Table
        if "|" in stripped and i + 1 < n and is_table_separator(lines[i + 1]):
            header = split_table_row(stripped)
            i += 2
            rows = []
            while i < n and lines[i].strip() and "|" in lines[i]:
                rows.append(split_table_row(lines[i]))
                i += 1
            add_markdown_table(doc, header, rows)
            stats["tables"] += 1
            continue

        # Blockquote (> ...)
        if stripped.startswith(">"):
            q_lines = []
            while i < n and lines[i].strip().startswith(">"):
                q_lines.append(re.sub(r"^>\s?", "", lines[i].strip()))
                i += 1
            add_blockquote_box(doc, q_lines)
            stats["blockquotes"] += 1
            continue

        # Unordered list item (- or * )
        ul_m = re.match(r"^(\s*)([-*+])\s+(.+)$", line)
        if ul_m and not in_references:
            lvl = len(ul_m.group(1)) // 2
            item_text = ul_m.group(3).strip()
            add_list_item(doc, "•", item_text, level=lvl)
            stats["paragraphs"] += 1
            i += 1
            continue

        # Ordered list item (1. ...)
        ol_m = re.match(r"^(\s*)(\d+\.)\s+(.+)$", line)
        if ol_m and not in_references:
            lvl = len(ol_m.group(1)) // 2
            marker = ol_m.group(2)
            item_text = ol_m.group(3).strip()
            add_list_item(doc, marker, item_text, level=lvl)
            stats["paragraphs"] += 1
            i += 1
            continue

        # References entry (one paragraph per non-empty line in References section)
        if in_references:
            ref_line = re.sub(r"^[-*+]\s+", "", stripped)
            add_body_paragraph(doc, ref_line, indent=False, is_reference=True)
            stats["paragraphs"] += 1
            i += 1
            continue

        # Table title line (e.g., **表 1：...** right before a table)
        is_table_title = bool(
            re.match(r"^(?:\*\*)?表\s*\d+[：:.\s]", stripped)
            and i + 1 < n
            and (
                ("|" in lines[i + 1])
                or (i + 2 < n and not lines[i + 1].strip() and "|" in lines[i + 2])
            )
        )
        if is_table_title:
            add_body_paragraph(
                doc, stripped, indent=False, centered=True, keep_with_next=True,
                space_after=4.0, size_pt=10.0
            )
            stats["paragraphs"] += 1
            i += 1
            continue

        # Abstract / Keywords / Metadata lines (no indent)
        no_indent_line = bool(
            re.match(
                r"^(?:\*\*)?(?:摘要|关键词|Abstract|Keywords|JEL|中图分类号|作者|注[：:])",
                stripped,
                re.IGNORECASE,
            )
        )
        if no_indent_line:
            add_body_paragraph(doc, stripped, indent=False, space_after=5.0)
            stats["paragraphs"] += 1
            i += 1
            continue

        # Regular paragraph: collect consecutive plain lines until blank or block starter
        para_lines = [stripped]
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
                or re.match(r"^[-*+]\s+", nxt)
                or re.match(r"^\d+\.\s+", nxt)
                or ("|" in nxt and i + 1 < n and is_table_separator(lines[i + 1]))
            ):
                break
            para_lines.append(nxt)
            i += 1

        if is_mostly_ascii(" ".join(para_lines)):
            joined = " ".join(para_lines)
        else:
            parts = [para_lines[0]]
            for seg in para_lines[1:]:
                prev_ch = parts[-1][-1] if parts[-1] else ""
                next_ch = seg[0] if seg else ""
                if (ord(prev_ch) < 128 and prev_ch.isalnum()) or (ord(next_ch) < 128 and next_ch.isalnum()):
                    parts.append(" " + seg)
                else:
                    parts.append(seg)
            joined = "".join(parts)
        add_body_paragraph(doc, joined, indent=True)
        stats["paragraphs"] += 1

    docx_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(docx_path))
    return stats


def main():
    script_dir = Path(__file__).resolve().parent
    md_path = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else script_dir / "manuscript_zh.md"
    docx_path = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else script_dir / "manuscript_zh.docx"

    if not md_path.exists():
        print(f"[ERROR] Input markdown not found: {md_path}", file=sys.stderr)
        sys.exit(1)

    stats = convert_markdown_to_docx(md_path, docx_path)
    print(f"[OK] Generated: {docx_path}")
    print(
        f"     Headings={stats['headings']}, Paragraphs={stats['paragraphs']}, "
        f"Tables={stats['tables']}, Figures={stats['figures']}, "
        f"Equations={stats['equations']}, Callouts={stats['blockquotes']}"
    )
    if stats["missing_figures"]:
        print("[WARN] Missing figures:", stats["missing_figures"], file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
