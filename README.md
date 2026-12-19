# about-me

[简体中文](README.md) | [English](README_EN.md)

[![Website](https://img.shields.io/badge/Website-www.finnianryan.me-18181b?style=flat-square)](https://www.finnianryan.me)
[![GitHub](https://img.shields.io/badge/GitHub-@finnianryan-18181b?style=flat-square&logo=github)](https://github.com/finnianryan)
[![Languages](https://img.shields.io/badge/Content-ZH%20%7C%20EN-2563eb?style=flat-square)](README_EN.md)
[![Articles](https://img.shields.io/badge/Articles-3-0f766e?style=flat-square)](#文章articles)
[![Projects](https://img.shields.io/badge/Projects-3-0f766e?style=flat-square)](#项目文档projects)
[![Notes](https://img.shields.io/badge/Notes-2-0f766e?style=flat-square)](#随想notes)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey?style=flat-square)](LICENSE)

个人网站 [**www.finnianryan.me**](https://www.finnianryan.me) 的双语内容汇总与开源文档仓库，统一归档网站公开发布的文章、技术项目文档与随想笔记的 Markdown 源文件。

> **定位说明**：本仓库仅用于公开发布与归档**文字内容与抽象技术文档**，采用 Obsidian 知识库结构维护，并通过 `obsidian-git` 持续同步。独立开源的代码项目请前往其各自仓库；涉及硬件未定稿或商业保密的内容不在本仓库提供源文件。

---

## 内容索引

### 文章（Articles）

| 日期 | 标题 | 摘要 |
| :--- | :--- | :--- |
| `2026-12-13` | [做一个清醒而温柔的人](zh/articles/2026-12-13.md) | 讨论在现实环境中建立内在秩序：保持客观冷静、坚持独处与阅读、践行长期主义并保持对世界的好奇。 |
| `2026-12-09` | [用 Agent 构建全栈个人网站：工程思维与协作方法复盘](zh/articles/2026-12-09.md) | 复盘如何通过“四步文档流水线 + 双文件上下文治理（`AGENT.md` / `PROGRESS.md`）+ 前端精准微调”在两天内完成网站从搭建到上线。 |
| `2026-11-28` | [我们应该相信一个无人能读懂的证明吗？](zh/articles/2026-11-28.md) | 由黎曼猜想形式化验证引发的思考：当信任基础从“理解”转向“验证”，人类更应承担提问与价值判断的角色。 |

### 项目文档（Projects）

| 项目 | 主题 | 开源状态与说明 |
| :--- | :--- | :--- |
| [chat-cipher](zh/projects/Chat-Cipher.md) | 本地离线端到端密文编译器 | 代码已在独立仓库开源：[finnianryan/chat-cipher](https://github.com/finnianryan/chat-cipher)；文档记录了 Protocol v2 的 KDF、两级 HKDF 子密钥隔离、AES-256-CTR + HMAC-SHA256 与 Base52 编码设计。 |
| [Computer-19pin-Expansion-Board](zh/projects/Computer-19pin-Expansion-Board/Computer-19pin-Expansion-Board.md) | 全速 1 转 4 USB 3.0 19-pin 扩展板 | **暂未开源**。硬件设计仍处于迭代阶段（V3 Layout 已完成，尚未打样或测试）且包含私有信息，仅公开架构规格与 V1–V3 迭代复盘。 |
| [Essay-Grading-Agent](zh/projects/Essay-Grading-Agent.md) | 中文作文多智能体 AI 批改框架 | **仅公开抽象架构**。源于实习项目，已移除所有业务数据与专有实现；文档涵盖维度隔离、并发多评委盲评、证据优先定档、分歧仲裁与确定性汇总五层流程。 |

### 随想（Notes）

| 日期 | 内容 |
| :--- | :--- |
| `2026-12-12` | [2026-12-12 随想](zh/notes/2026-12-12.md) — `Pain Threshold and First Principles Thinking.` |
| `2026-11-12` | [2026-11-12 随想](zh/notes/2026-11-12.md) — `People with very high expectations have very low resilience. And unfortunately, resilience matters in success.` |

---

## 仓库结构

```text
about-me/
├── zh/                                        # 中文源文件
│   ├── articles/                              # 专题文章（3 篇）
│   ├── notes/                                 # 随想笔记（2 篇）
│   └── projects/                              # 项目技术文档（3 篇）
│       ├── Chat-Cipher.md
│       ├── Essay-Grading-Agent.md
│       └── Computer-19pin-Expansion-Board/
│           └── Computer-19pin-Expansion-Board.md
├── en/                                        # 英文对应源文件（与 zh/ 1:1 镜像）
│   ├── articles/
│   ├── notes/
│   └── projects/
│       ├── Chat-Cipher.md
│       ├── Essay-Grading-Agent.md
│       └── Computer-19pin-Expansion-Board/
│           ├── Computer-19pin-Expansion-Board.md
│           └── images/                        # 硬件迭代图片（v1.jpg / v2.jpg / v3.png）
├── .obsidian/                                 # Obsidian 知识库配置与主题
├── LICENSE                                    # CC BY-NC-SA 4.0 许可证
├── README.md                                  # 中文说明与内容索引
└── README_EN.md                               # 英文说明与内容索引
```

> 注：仓库根目录下的 `information.md` 与 `.obsidian/workspace.json` 已在 `.gitignore` 中忽略，不会提交至公共仓库。

---

## 开源范围与免责声明

- **公开内容**：本仓库公开的是个人网站上的文章、随想与项目技术说明文档。
- **未公开内容**：
  - `Computer-19pin-Expansion-Board` 的原理图、PCB 源文件及生产制板文件因设计仍在迭代且包含个人/私有信息，**暂不开源**。
  - `Essay-Grading-Agent` 仅展示经过脱敏抽象后的核心评分框架，不包含任何公司业务数据、提示词细节或私有代码实现。
- **历史语境说明**：部分技术文档记录的是特定时间节点的实践方案（例如 `Essay-Grading-Agent` 构建于 2025 年底至 2026 年初），阅读时请结合文档内的背景说明与后续技术演进辩证参考。
- **阅读提示**：`zh/projects/Computer-19pin-Expansion-Board/Computer-19pin-Expansion-Board.md` 与对应英文文档中使用的 `![[v1.jpg]]` 等语法为 Obsidian 附件嵌入语法；在 GitHub 网页端浏览时可能无法直接渲染图片，可前往 `en/projects/Computer-19pin-Expansion-Board/images/` 目录或个人网站查看。

---

## 浏览与交流

- **在线阅读**：直接访问 [**www.finnianryan.me**](https://www.finnianryan.me) 获得完整排版与阅读体验。
- **本地阅读**：使用 Obsidian 打开仓库根目录即可浏览完整双语知识库与附件图片。
- **勘误与讨论**：如发现表述疏漏、翻译差异、技术问题或有交流想法，欢迎通过 [GitHub Issues](https://github.com/finnianryan/about-me/issues) 提出。

---

## 版权与使用说明

本仓库中的文章、随想与项目技术文档采用 [CC BY-NC-SA 4.0](LICENSE)（署名-非商业性使用-相同方式共享 4.0 国际）协议开源。在注明出处、提供原文/仓库链接且不用于商业用途的前提下，可自由分享与改编；改编后的衍生内容须沿用相同协议发布。

---

## 联系方式

- **Website:** [www.finnianryan.me](https://www.finnianryan.me)
- **GitHub:** [@finnianryan](https://github.com/finnianryan)
