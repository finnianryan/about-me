# about-me

[简体中文](README.md) | [English](README_EN.md)

[![Website](https://img.shields.io/badge/Website-www.finnianryan.me-18181b?style=flat-square)](https://www.finnianryan.me)
[![GitHub](https://img.shields.io/badge/GitHub-@finnianryan-18181b?style=flat-square&logo=github)](https://github.com/finnianryan)
[![Languages](https://img.shields.io/badge/Content-ZH%20%7C%20EN-2563eb?style=flat-square)](README.md)
[![Articles](https://img.shields.io/badge/Articles-3-0f766e?style=flat-square)](#articles)
[![Projects](https://img.shields.io/badge/Projects-3-0f766e?style=flat-square)](#projects)
[![Notes](https://img.shields.io/badge/Notes-2-0f766e?style=flat-square)](#notes)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey?style=flat-square)](LICENSE)

Bilingual content archive and open-source documentation repository for my personal website [**www.finnianryan.me**](https://www.finnianryan.me), storing the Markdown source files for published articles, technical project write-ups, and short notes.

> **Scope**: This repository only publishes and archives **written content and abstracted technical documentation**. It is maintained as an Obsidian vault and synced via `obsidian-git`. Standalone open-source code projects live in their own repositories; hardware designs under active iteration and proprietary business details are excluded.

---

## Content Index

### Articles

| Date | Title | Summary |
| :--- | :--- | :--- |
| `2026-12-13` | [On Becoming Clear-Eyed, Yet Gentle](en/articles/2026-12-13.md) | Reflections on building a quiet inner order: staying objective and calm, embracing solitude and reading, practicing long-termism, and staying curious. |
| `2026-12-09` | [Building a Full-Stack Personal Website with an Agent: Engineering Mindset & Collaboration Workflow](en/articles/2026-12-09.md) | A retrospective on shipping a full-stack site in two days using a four-step documentation pipeline, dual-file context governance (`AGENT.md` / `PROGRESS.md`), and targeted frontend refinement. |
| `2026-11-28` | [Should We Trust a Proof No One Can Read?](en/articles/2026-11-28.md) | Thoughts prompted by a formal proof of the Riemann hypothesis: as trust shifts from understanding to verification, humans become the questioners and judges of value. |

### Projects

| Project | Topic | Open-Source Status & Notes |
| :--- | :--- | :--- |
| [chat-cipher](en/projects/Chat-Cipher.md) | Local offline end-to-end cipher compiler | Open-sourced in a standalone repository: [finnianryan/chat-cipher](https://github.com/finnianryan/chat-cipher). Documents Protocol v2's KDF, two-level HKDF subkey isolation, AES-256-CTR + HMAC-SHA256, and Base52 encoding. |
| [Computer-19pin-Expansion-Board](en/projects/Computer-19pin-Expansion-Board/Computer-19pin-Expansion-Board.md) | Full-speed 1-to-4 USB 3.0 19-pin expansion board | **Not open-sourced**. The hardware design is still iterating (V3 PCB layout completed, not yet fabricated or tested) and contains private information; only architecture specs and V1–V3 revision notes are shared. |
| [Essay-Grading-Agent](en/projects/Essay-Grading-Agent.md) | Multi-agent AI grading framework for Chinese essays | **Abstracted architecture only**. Derived from an internship project with all business data and proprietary implementations omitted. Covers dimension isolation, concurrent blind scoring, evidence-first banding, arbitration, and deterministic rollup. |

### Notes

| Date | Content |
| :--- | :--- |
| `2026-12-12` | [2026-12-12 Note](en/notes/2026-12-12.md) — `Pain Threshold and First Principles Thinking.` |
| `2026-11-12` | [2026-11-12 Note](en/notes/2026-11-12.md) — `People with very high expectations have very low resilience. And unfortunately, resilience matters in success.` |

---

## Repository Structure

```text
about-me/
├── zh/                                        # Chinese Markdown sources
│   ├── articles/                              # Long-form articles (3)
│   ├── notes/                                 # Short notes (2)
│   └── projects/                              # Project documentation (3)
│       ├── Chat-Cipher.md
│       ├── Essay-Grading-Agent.md
│       └── Computer-19pin-Expansion-Board/
│           └── Computer-19pin-Expansion-Board.md
├── en/                                        # English counterparts (1:1 mirror of zh/)
│   ├── articles/
│   ├── notes/
│   └── projects/
│       ├── Chat-Cipher.md
│       ├── Essay-Grading-Agent.md
│       └── Computer-19pin-Expansion-Board/
│           ├── Computer-19pin-Expansion-Board.md
│           └── images/                        # Hardware revision images (v1.jpg / v2.jpg / v3.png)
├── .obsidian/                                 # Obsidian vault config and theme
├── LICENSE                                    # CC BY-NC-SA 4.0 license
├── README.md                                  # Chinese README & content index
└── README_EN.md                               # English README & content index
```

> Note: `information.md` and `.obsidian/workspace.json` are excluded via `.gitignore` and are not tracked in the public repository.

---

## Open-Source Scope & Disclaimers

- **Publicly Shared**: Articles, short notes, and technical project descriptions published on the personal website.
- **Excluded / Proprietary**:
  - Schematics, PCB source files, and manufacturing outputs for `Computer-19pin-Expansion-Board` are **not open-sourced at this time** due to ongoing iteration and private information.
  - `Essay-Grading-Agent` presents only a sanitized, abstracted scoring framework; no company data, internal prompts, or private code implementations are included.
- **Historical Context**: Some technical write-ups reflect engineering choices made at a specific point in time (for example, `Essay-Grading-Agent` was built between late 2025 and early 2026). Please read them alongside each document's disclaimer and subsequent model advancements.
- **Rendering Note**: Both Chinese and English versions of `Computer-19pin-Expansion-Board.md` use Obsidian attachment wikilinks (`![[v1.jpg]]`, `![[v2.jpg]]`, `![[v3.png]]`). These may not render directly in GitHub's Markdown viewer; the images can be inspected under `en/projects/Computer-19pin-Expansion-Board/images/` or on the website.

---

## Reading & Feedback

- **Online**: Visit [**www.finnianryan.me**](https://www.finnianryan.me) for the full reading layout.
- **Local**: Open the repository root in Obsidian to browse the complete bilingual vault with embedded images.
- **Corrections & Discussion**: Feedback, translation notes, and technical discussions are welcome via [GitHub Issues](https://github.com/finnianryan/about-me/issues).

---

## Copyright & Usage

The articles, short notes, and technical documentation in this repository are licensed under [CC BY-NC-SA 4.0](LICENSE) (Attribution-NonCommercial-ShareAlike 4.0 International). You are free to share and adapt the content for non-commercial purposes with proper attribution, a link to the original source/repository, and distribution under the same license.

---

## Contact

- **Website:** [www.finnianryan.me](https://www.finnianryan.me)
- **GitHub:** [@finnianryan](https://github.com/finnianryan)
