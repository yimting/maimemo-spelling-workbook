# 墨墨背单词 · 拼写练习簿 | MaiMemo Spelling Workbook

<p align="center">
  <strong><a href="#简体中文">简体中文</a> · <a href="#english">English</a> · <a href="./README.en.md">English Standalone (README.en.md)</a></strong>
</p>

<p align="center">
  一款零依赖、离线优先、支持同步<strong>墨墨背单词（MaiMemo）今日完整学习计划</strong>的交互式英文拼写与听写自测工作台。<br>
  A zero-dependency, offline-first interactive English spelling & dictation workbook with secure local loopback sync for <strong>MaiMemo</strong> daily study plans.
</p>

---

<a id="简体中文"></a>

## 简体中文介绍

### 项目简介

在背单词时，「看得懂中文意思」往往不等于「能准确拼写出来」。**墨墨 · 拼写练习簿**专为解决「眼熟手生、形近易混、听音滞后」而设计：

- **单文件离线即用**：打开 `maimemo_spelling_check.html` 即可开始练习，内置 Kalam 手写体与 1,000+ 高频词释义/音标/挖空例句词典，无需安装任何前端依赖或构建工具。
- **墨墨今日完整计划同步**：双击运行 `启动墨墨练习.command`（仅使用 Python 3 标准库），通过本机回环服务（`127.0.0.1:18736`）连接墨墨开放 API，一键拉取当天**已完成**与**未完成（待背新词）**的全部计划词表（自动细分突破单次 1,000 词上限）。
- **隐私与凭据零落盘**：API Token 仅保存在当前浏览器页面内存中，绝不写入 `localStorage`、`sessionStorage`、Cookie、终端日志或本地文件；服务端严格校验 `Host` 与 `Origin`，防止跨站请求与重定向泄露。
- **刷新与续练**：未作答或已完成时，刷新会在当前范围重新洗牌。答题中刷新会恢复原题序、题号、已判答案和输入草稿。浏览器在本机保存练习进度及同步词表。
- **中国传统色纸感视觉**：采用苍绿（`#223e36`）、青灰（`#2b333e`）、银白（`#f1f0ed`）与雪白（`#fffef9`）配色，还原安静专注的纸质练习簿书写体验。

---

### 三大核心页面功能详解

#### 1. 逐词默写、双口音慢速跟读与逐字母纠错对比

![逐词默写与逐字母差异纠错](./docs/screenshots/01-interactive-dictation.png)

- **看中默写 & 逐词听写双模式**：支持根据中文词义与挖空例句拼写目标词，或切换至纯听音辨词模式（作答前自动隐藏例句防剧透，自动播放发音）。
- **渐进式无剧透提示**：卡壳时可点击 **「听单词」**、**「慢读单词」**（针对系统 TTS 优化的分片低速朗读）、**「首尾提示」**（显示首尾字母与总字母数，如 `e ··· e 共 7 个字母`）或 **「音标提示」**（按所选美式/英式口音展示对应 IPA 音标）。
- **动态规划逐字母差异高亮（Edit-Distance Diff）**：回车判分后精确计算编辑距离，用红色删除线标出多写/错写字母，用绿色下划线标出漏写字母（如将 `embrce` 精准纠错为 `embr` + **`a`** + `ce`），并解锁 **「慢速跟读例句」** 将正确单词代回完整语境朗读。

---

#### 2. 整卷批量默写、易混词对比筛查与错词一键导出

![整卷批量默写与易混词对比](./docs/screenshots/02-batch-sheet-confusables.png)

- **多维词库精准筛选**：左侧控制栏支持按 **「今日全部 / 今日未完成 / 已完成 / 首遍忘词 / 熟悉词 / 易混词组 / 错词重测本」** 实时过滤，并支持按每组 `20` 或 `30` 词切分及一键乱序重排。
- **形近/派生易混词同屏辨析**：自动聚合词表中的高频易混词对（如 `strive / thrive`、`cave / carve`、`present / presence`、`adapt / adopt`、`illuminate / illusion` 等），避免孤立记忆导致的考场混淆。
- **整卷闭卷批改与墨墨云词本联动**：一次性完成整组默写后点击「批改本卷」，底部自动汇总得分与正确率；错词自动记入本地持久化 **「错词重测本」**，并支持 **「复制本组错词」**（每行一词纯文本），可直接粘贴导入墨墨背单词 App 云词本集中强化。

---

#### 3. 墨墨今日完整计划同步与英文书写排版定制

![墨墨今日计划同步与练习设置](./docs/screenshots/03-maimemo-sync-settings.png)

- **同步当日已背与待背全量词表**：在「练习设置 → 墨墨账户」中输入墨墨开放 API Token，点击 **「同步今日全部单词」** 即可载入当天完整复习与新学计划。
- **待背新词预习支持**：切换到 **「今日未完成」** 范围即可提前演练当天尚未背诵的单词；遇到尚未收录本地中文释义的生词时，系统自动切换为听音拼写并提供可折叠的 **「查看拼写提示」**，先学后练不卡壳。
- **四款英文字体与字号无级调节**：内置开源 **Kalam 手写体**（Base64 内嵌，离线可用），并支持切换衬线体、无衬线体与等宽体，搭配 `18 px – 38 px` 实时字号滑块与预览框，适配桌面大屏与手机竖屏。

---

### 快速开始

#### 方式一：直接离线体验（无需配置）
直接用任意现代浏览器（Chrome / Safari / Edge / Firefox）打开 [`maimemo_spelling_check.html`](./maimemo_spelling_check.html)，即可使用内置示例词表体验全部听写、整卷测试、易混词对比与错词本功能。

#### 方式二：连接墨墨背单词同步今日计划
1. 确保本机已安装 **Python 3.9+**（macOS 自带或已装均可，无需 `pip install` 任何第三方包）。
2. **macOS**：双击运行仓库根目录下的 [`启动墨墨练习.command`](./启动墨墨练习.command)；  
   **Windows / Linux / 终端运行**：
   ```bash
   python3 启动墨墨练习.command
   ```
3. 浏览器会自动打开 `http://127.0.0.1:18736`。点击右上角 **「练习设置」**，粘贴你的墨墨开放平台 API Token（可在墨墨背单词 App「我的 → 更多设置 → 开放 API」获取），点击 **「同步今日全部单词」** 即可开始练习。

### 仓库结构与安全说明

| 文件路径 | 说明 |
| :--- | :--- |
| `maimemo_spelling_check.html` | 单文件离线交互式拼写练习簿（含内嵌手写字体、1,000+ 离线词典与同步前端） |
| `启动墨墨练习.command` | 零依赖 Python 3 本机回环代理服务（严格校验同源请求、无日志无持久化转发墨墨官方接口） |
| `docs/screenshots/` | 三张 `@2x` 高清核心页面功能介绍截图 |
| `README.md` / `README.en.md` | 中英文双语说明文档与独立英文版文档 |
| `LICENSE` | MIT 开源许可证（内嵌 Kalam 字体遵循 SIL OFL 1.1 协议） |

---

<a id="english"></a>

## English

### Overview

Recognizing an English word on a flashcard does not always mean you can spell it accurately from memory. **MaiMemo Spelling Workbook** bridges the gap between passive recognition and active recall:

- **Single-File & Offline-First**: Open `maimemo_spelling_check.html` directly in any modern browser—zero npm packages, zero build steps, with an embedded **Kalam** handwriting font and a 1,000+ word offline dictionary (definitions, part of speech, US/UK IPA, and cloze sentences).
- **Full MaiMemo Daily Plan Sync**: Launch `启动墨墨练习.command` (pure Python 3 standard library) to start a local loopback bridge (`127.0.0.1:18736`) that fetches **both completed and pending (unlearned)** words from your MaiMemo daily study plan, automatically subdividing filters to handle plans over 1,000 words.
- **Strict Zero-Persistence Token Security**: Your MaiMemo API token lives exclusively in volatile page memory—never written to `localStorage`, `sessionStorage`, cookies, logs, or disk. The loopback server enforces strict `Host` and `Origin` checks (`127.0.0.1:18736`), blocks HTTP redirects, and disables access logs.
- **Reload and resume**. Reloading before answering or after finishing shuffles a fresh round. During practice, the browser restores the question order, position, graded answers and drafts. The checkpoint and synced word list stay in local browser storage.
- **Calm Traditional Ink-and-Paper Palette**: Crafted with traditional Chinese colors—Pine Green (`#223e36`), Slate Ink (`#2b333e`), Warm Silver (`#f1f0ed`), and Snow Paper (`#fffef9`)—for distraction-free study on desktop and mobile viewports.

---

### Detailed Feature Walkthrough (3 Core Views)

#### 1. Interactive Card Dictation, Dual-Accent Audio & Character-Level Diff

![Interactive Card Dictation & Character-Level Diff](./docs/screenshots/01-interactive-dictation.png)

- **Meaning-to-Spelling & Pure Audio Dictation**: Prompt by Chinese meaning + cloze sentence (`___`), or switch to **Audio Dictation** where example sentences stay hidden until graded so spelling is never spoiled.
- **Progressive Spoiler-Free Hints**: Play normal pronunciation (**Read Word**), **Slow Word** (chunked low-rate Web Speech synthesis tuned for macOS/desktop TTS), **First/Last Letter Hint** (`e ··· e · 7 letters`), or **IPA Phonetic Hint** matched to your chosen US (`en-US`) or UK (`en-GB`) accent.
- **Edit-Distance Letter Diff**: Instant dynamic-programming diff highlights extra/wrong letters in red strikethrough and missing letters in green underline (e.g., turning `embrce` into `embr` + **`a`** + `ce`), followed by **Slow Sentence Shadowing** with the target word restored in context.

---

#### 2. Full-Sheet Batch Exam, Confusable Word Pairs & One-Click Error Export

![Full-Sheet Batch Exam & Confusable Word Pairs](./docs/screenshots/02-batch-sheet-confusables.png)

- **Granular Study Scopes**: Filter instantly across **All Today**, **Pending Today**, **Completed**, **First-Pass Forgot**, **Familiar**, **Confusable Pairs**, and **Error Notebook**, with 20/30-word group slicing and Fisher–Yates shuffle.
- **Side-by-Side Confusable Drills**: Automatically pairs look-alike and cognate traps present in your deck (`strive / thrive`, `cave / carve`, `present / presence`, `adapt / adopt`, `illuminate / illusion`, etc.) so subtle spelling differences stick.
- **One-Click Exam Grading & Cloud Notepad Export**: Grade an entire worksheet at once to view accuracy metrics, automatically persist missed words into your local **Error Notebook**, and copy missed spellings (one word per line) directly into your MaiMemo Cloud Notepad.

---

#### 3. Local Loopback MaiMemo Sync & Typography Customization

![MaiMemo Daily Plan Sync & Settings Modal](./docs/screenshots/03-maimemo-sync-settings.png)

- **Sync Completed + Pending Daily Words**: Paste your MaiMemo Open API token in **Settings → MaiMemo Account** and click **Sync All Today's Words** to load your entire daily schedule in study order.
- **Graceful Fallback for Unlearned / Custom Words**: Practice unlearned words ahead of time under **Pending Today**; words without local dictionary definitions automatically switch to audio dictation with an expandable **Spelling Hint** preview.
- **Customizable Writing Typography**: Choose between embedded **Kalam Handwriting**, Serif, Sans-serif, or Monospace typefaces and adjust word size smoothly from `18 px` to `38 px` with live preview.

---

### Quick Start

1. **Offline Demo Mode (No Setup)**  
   Open [`maimemo_spelling_check.html`](./maimemo_spelling_check.html) directly in Chrome, Safari, Edge, or Firefox to try every mode with the built-in 30-word demo deck.
2. **Sync with MaiMemo Open API**  
   - **macOS**: Double-click [`启动墨墨练习.command`](./启动墨墨练习.command)
   - **Windows / Linux / Terminal**:
     ```bash
     python3 启动墨墨练习.command
     ```
   - Your browser will open `http://127.0.0.1:18736`. Open **练习设置 (Settings)**, enter your MaiMemo API Token (from MaiMemo App → *Profile → More Settings → Open API*), and click **同步今日全部单词 (Sync All Today's Words)**.

### License & Credits

- Code licensed under the [MIT License](./LICENSE).
- Embedded **Kalam** font © Indian Type Foundry, licensed under the SIL Open Font License 1.1.
- Official MaiMemo Open API reference: [maimemo/memo-api-cli](https://github.com/maimemo/memo-api-cli).
