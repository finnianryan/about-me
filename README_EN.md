# about-me

[简体中文](README.md) | [English](README_EN.md)

[![Website](https://img.shields.io/badge/Website-www.finnianryan.me-18181b?style=flat-square)](https://www.finnianryan.me)
[![GitHub](https://img.shields.io/badge/GitHub-@finnianryan-18181b?style=flat-square&logo=github)](https://github.com/finnianryan)
[![Languages](https://img.shields.io/badge/Content-ZH%20%7C%20EN-2563eb?style=flat-square)](README.md)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey?style=flat-square)](LICENSE)

Bilingual content archive and open-source documentation repository for my personal website [**www.finnianryan.me**](https://www.finnianryan.me), storing the Markdown source files for published articles, technical project write-ups, and short notes.

> **Scope**: This repository only publishes and archives **written content and abstracted technical documentation** alongside the website. Standalone open-source code projects live in their own repositories (such as [finnianryan/chat-cipher](https://github.com/finnianryan/chat-cipher)); hardware designs under active iteration and proprietary business details are excluded.

---

## Content Sections

Browse the directories below for the latest entries:

| Section | Chinese | English | Description |
| :--- | :--- | :--- | :--- |
| **Articles** | [`zh/articles/`](zh/articles/) | [`en/articles/`](en/articles/) | Long-form essays and engineering retrospectives |
| **Projects** | [`zh/projects/`](zh/projects/) | [`en/projects/`](en/projects/) | Technical write-ups, architectures, and revision logs |
| **Notes** | [`zh/notes/`](zh/notes/) | [`en/notes/`](en/notes/) | Short notes and quick thoughts |

---

## Repository Structure

```text
about-me/
├── zh/                      # Chinese Markdown sources
│   ├── articles/
│   ├── notes/
│   └── projects/
├── en/                      # English counterparts (mirror of zh/)
│   ├── articles/
│   ├── notes/
│   └── projects/
├── LICENSE                  # CC BY-NC-SA 4.0 license
├── README.md                # Chinese README
└── README_EN.md             # English README
```

> Note: `information.md` and the local `.obsidian/` folder are ignored via `.gitignore` and are not tracked in Git.

---

## Open-Source Scope & Disclaimers

- **Publicly Shared**: Articles, short notes, and technical project descriptions published on the personal website.
- **Excluded / Proprietary**:
  - Certain hardware projects (schematics, PCB source files, and manufacturing outputs) are **not open-sourced at this time** due to ongoing iteration or private information; refer to each project document for details.
  - Project write-ups derived from internships or work present only sanitized, abstracted frameworks—no business data, internal prompts, or proprietary code implementations are included.
- **Historical Context**: Some technical write-ups reflect engineering choices made at a specific point in time. Please read them alongside each document's disclaimer and subsequent technical advancements.
- **Rendering Note**: Some project documents use Obsidian attachment wikilinks (such as `![[v1.jpg]]`), which may not render directly in GitHub's Markdown viewer. Visit the website or open the vault in Obsidian for the full formatted experience.

---

## Reading & Feedback

- **Online**: Visit [**www.finnianryan.me**](https://www.finnianryan.me) for the full reading layout.
- **Corrections & Discussion**: Feedback, translation notes, and technical discussions are welcome via [GitHub Issues](https://github.com/finnianryan/about-me/issues).

---

## Copyright & Usage

The articles, short notes, and technical documentation in this repository are licensed under [CC BY-NC-SA 4.0](LICENSE) (Attribution-NonCommercial-ShareAlike 4.0 International). You are free to share and adapt the content for non-commercial purposes with proper attribution, a link to the original source/repository, and distribution under the same license.

---

## Contact

- **Website:** [www.finnianryan.me](https://www.finnianryan.me)
- **GitHub:** [@finnianryan](https://github.com/finnianryan)
