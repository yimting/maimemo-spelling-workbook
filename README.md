# 墨墨背单词 · 拼写练习簿 | MaiMemo Spelling Workbook

<p align="center">
  <strong><a href="#简体中文">简体中文</a> · <a href="#english">English</a> · <a href="./README.en.md">English Standalone (README.en.md)</a></strong>
</p>

<p align="center">
  一款零依赖、离线优先、支持同步<strong>墨墨背单词（MaiMemo）今日完整学习计划</strong>的交互式英文拼写与听写自测工作台。<br>
  完整支持 <strong>Docker & Docker Compose 一键部署</strong>，支持<strong>跨天全自动静默刷新单词</strong>，可轻松私有化部署在 Linux 服务器、NAS 或家庭私有云。<br>
  A zero-dependency, offline-first interactive English spelling & dictation workbook with secure local loopback sync for <strong>MaiMemo</strong> daily study plans, fully containerized with <strong>Docker & Docker Compose</strong> and <strong>automatic daily refresh</strong>.
</p>

---

<a id="简体中文"></a>

## 简体中文介绍

### 项目简介

在背单词时，「看得懂中文意思」往往不等于「能准确拼写出来」。**墨墨 · 拼写练习簿**专为解决「眼熟手生、形近易混、听音滞后」而设计：

- **单文件离线即用**：直接双击打开 `maimemo_spelling_check.html` 即可开始练习，内置 Kalam 手写体与 1,000+ 高频词释义/音标/挖空例句词典，无需安装任何前端依赖或构建工具。
- **真人生动双音标发音**：单词发音直连有道专业音频库，提供原生 **美音（type=2）** 与 **英音（type=1）** 独立播放，**点击「判分」后自动播放当前单词美音**强化听觉记忆。
- **跨天全自动同步每日计划**：
  1. **Docker / 环境变量托管（推荐）**：在 `docker-compose.yml` 中配置 `MAIMEMO_TOKEN`，每天打开网页自动检测日期变动，静默自动拉取当天最新计划，无需手动点开设置。
  2. **网页端「记住 Token」**：在设置面板勾选「在此设备记住 Token」，跨天打开时前端自动识别新日期并拉取新单词。
  3. **单日内刷新保持进度**：作答过程中刷新页面，答题进度与题号精确持久化（如做至 `3/20` 刷新后仍为 `3/20`）；未作答或已完成刷新时自动重新乱序洗牌。
- **墨墨 & 欧路词典双平台同步**：通过轻量 Python 服务（支持 macOS 双击 `启动墨墨练习.command` 或 Docker 容器化运行）：
  - **墨墨背单词**：一键拉取当天**已完成**与**未完成（待背新词）**的全部计划词表（自动分页突破 1,000 词限制）；
  - **欧路词典（新增）**：支持连接欧路开放 API，获取**「我的生词本」**及所有自定义**单词本**（支持按单个词本或「全部词本合并」一键同步，自动解析欧路释义、音标与上下文例句）。
- **隐私与凭据安全**：服务端严格校验 Origin 与 Host 同源标头，杜绝跨站伪造；若不勾选记住 Token，Token 仅在当前会话内存中驻留。
- **中国传统色纸感视觉**：苍绿（`#223e36`）、青灰（`#2b333e`）、银白（`#f1f0ed`）与雪白（`#fffef9`），还原安静沉浸的纸质练习本体验。

---

### 三大核心页面功能详解

#### 1. 逐词默写、英美双音标、判分自动朗读与逐字母纠错对比

![逐词默写与逐字母差异纠错](./docs/screenshots/01-interactive-dictation.png)

- **看中默写 & 逐词听写双模式**：支持根据中文释义与挖空例句默写，或开启纯听音盲听拼写（作答前自动隐藏例句防剧透）。
- **专业美音 / 英音独立切换**：卡壳时可随时点击 **「美音」** 或 **「英音」** 听取真人发音，也可查看 **「首尾提示」**（如 `e ··· e 共 7 个字母`）或 **「音标提示」**。
- **判分自动朗读美音**：回车或点击「判分」提交后，系统**立即自动播放该单词纯正美音**，同时通过动态规划算法（Levenshtein Diff）精确用红删绿补标出漏写/多写字母，并支持 **「慢速跟读例句」**。

---

#### 2. 整卷批量默写、易混词对比筛查与错词一键导出

![整卷批量默写与易混词对比](./docs/screenshots/02-batch-sheet-confusables.png)

- **多维词库精准筛选**：支持按 **「今日全部 / 今日未完成 / 已完成 / 首遍忘词 / 熟悉词 / 易混词组 / 错词重测本」** 过滤，支持每组 `20` 或 `30` 词切分及一键乱序重排。
- **形近/派生易混词同屏辨析**：自动聚合词表中的高频易混词对（如 `strive / thrive`、`cave / carve`、`present / presence`、`adapt / adopt` 等），强化拼写差异。
- **整卷批改与墨墨云词本联动**：整组默写后一键批改计算正确率，错词自动存入本地持久化 **错词重测本**，并支持 **「复制本组错词」**（每行一词），直接粘贴导入墨墨背单词 App 集中强化。

---

#### 3. 每日自动同步、Docker 部署与书写排版定制

![墨墨今日计划同步与练习设置](./docs/screenshots/03-maimemo-sync-settings.png)

- **每日全自动静默刷新**：
  - 勾选「在此设备记住 Token」或在 Docker 中配置 `MAIMEMO_TOKEN`，系统每天首次打开时会自动检测本地日期；若跨入新的一天，自动拉取当天墨墨计划并重置题库，全程无需点开设置。
  - 同一天内刷新则自动保留未写完的题目进度与草稿，不中断正在进行的练习。
- **五款英文字体与字号无级调节**：默认采用清晰易读的 **无衬线体**，内置开源 **Agrave Pro 手写体** 与 **Kalam 手写体**（WOFF2/TTF 离线内嵌），另支持衬线体与等宽体，搭配 `18 px – 38 px` 实时字号滑块，完美适配手机竖屏与桌面宽屏。

---

### 快速开始

#### 方式一：Docker & Docker Compose 部署（最推荐）

适合群晖 NAS、威联通、Unraid、飞牛 fnOS、Linux 云服务器或本地常驻服务：

1. **配置 `docker-compose.yml`**：
   ```yaml
   version: '3.8'

   services:
     maimemo-spelling:
       build: .
       image: maimemo-spelling-workbook:latest
       container_name: maimemo-spelling
       restart: unless-stopped
       ports:
         - "18736:18736"
       environment:
         - HOST=0.0.0.0
         - PORT=18736
         - NO_BROWSER=1
         # 【推荐】配置墨墨 Token 或欧路词典 Token（二选一或同时配置），每日打开自动同步
         - MAIMEMO_TOKEN=your_maimemo_api_token_here
         # - EUDIC_TOKEN=NIS your_eudic_api_token_here
         # - EUDIC_LANGUAGE=en
   ```
2. **一键启动**：
   ```bash
   docker compose up -d
   ```
3. 打开浏览器访问 `http://<服务器IP或localhost>:18736` 即可开始练习，跨天自动静默获取当天新单词。

#### 方式二：直接离线体验（无需启动任何服务）
直接用 Chrome / Safari / Edge 等现代浏览器双击打开 [`maimemo_spelling_check.html`](./maimemo_spelling_check.html)，即可使用内置示例词表体验全部默写、听写、整卷测试与错词本功能。

#### 方式三：macOS / 本地 Python 启动
- **macOS**：双击运行根目录下的 [`启动墨墨练习.command`](./启动墨墨练习.command)；
- **Windows / Linux**：
  ```bash
  python3 server.py
  ```
  在打开的网页设置中勾选「在此设备记住 Token」，以后每天打开网页也会自动同步新计划。

---

### 仓库文件清单

| 文件路径 | 说明 |
| :--- | :--- |
| `maimemo_spelling_check.html` | 单文件交互式拼写练习簿（含手写字体、有道英美双发音、跨天自动刷新前端） |
| `server.py` | 跨平台 Python 3 HTTP 服务（支持 Docker 环境变量 `MAIMEMO_TOKEN` 与安全转发） |
| `启动墨墨练习.command` | macOS 用户专属快捷双击启动脚本 |
| `docker-compose.yml` | Docker Compose 编排配置文件 |
| `Dockerfile` | Alpine Python 超轻量容器镜像定义文件（约 50MB） |
| `docs/screenshots/` | 三张 `@2x` 高清核心页面功能介绍截图 |
| `README.md` / `README.en.md` | 中英文完整说明文档 |
| `LICENSE` | MIT 开源许可证 |

---

<a id="english"></a>

## English

### Overview

**MaiMemo Spelling Workbook** is an offline-first interactive spelling and dictation desk designed to bridge the gap between recognizing flashcard vocabulary and accurately writing it down:

- **Single-File & Zero Dependencies**: Open `maimemo_spelling_check.html` directly in any modern browser—embedded **Kalam** handwriting font and 1,000+ word offline dictionary included.
- **Natural Human US/UK Audio**: Word pronunciations are streamed directly via professional Youdao voice endpoints (**US `type=2`** & **UK `type=1`**). **American pronunciation plays automatically immediately upon submitting/grading** to reinforce phonological memory.
- **Dual-Platform Sync (MaiMemo & Eudic / 欧路词典)**:
  - **MaiMemo**: Fetches both completed and pending words from today's study plan (automatically subdividing plans over 1,000 words).
  - **Eudic (欧路词典)**: Connects to the Eudic Open API (`api.frdic.com`) to list and sync your default **New-Word Notebook (我的生词本)**, any custom vocabulary book, or all books combined—automatically parsing meanings, phonetics, and context sentences.
- **Automatic Daily Sync & Docker Integration**:
  1. Set `MAIMEMO_TOKEN` and/or `EUDIC_TOKEN` in `docker-compose.yml` for zero-touch, automatic daily updates.
  2. Or check "Remember Token on this device" in the web UI.
  3. Intelligently preserves active session progress within the same day (`3/20` remains `3/20` on reload), while automatically shuffling fresh batches on a new day.
- **Docker Ready**: First-class support for Docker and Docker Compose for 24/7 self-hosting on NAS, homelabs, or cloud servers.

---

### Core Screenshots & Features

#### 1. Interactive Card Dictation, Dual Accents & Edit-Distance Diff

![Interactive Card Dictation](./docs/screenshots/01-interactive-dictation.png)

- Independent **US Voice** and **UK Voice** audio buttons.
- Submitting an answer automatically triggers **instant American pronunciation playback**.
- Dynamic programming character-level diff highlights mistakes and unlocks contextual sentence shadowing.

#### 2. Full-Sheet Batch Exam & Confusable Word Pairs

![Full-Sheet Batch Exam & Confusables](./docs/screenshots/02-batch-sheet-confusables.png)

- Slices practice into 20/30-word worksheets with side-by-side confusable word drilling (`strive / thrive`, `cave / carve`, `adapt / adopt`).
- One-click grading with error persistence and one-click export (one word per line) for MaiMemo Cloud Notepad import.

#### 3. Automatic Daily Refresh, Docker Compose & Typography

![MaiMemo Sync & Settings](./docs/screenshots/03-maimemo-sync-settings.png)

- Automatically fetches fresh study plans upon date transition.
- Customize fonts (Sans-serif default, Agrave Pro handwriting, Kalam handwriting, Serif, Mono) and font sizes (`18px – 38px`).

---

### Docker Quickstart

```bash
# Clone and start in background
docker compose up -d

# Check status
docker compose ps
```
Access `http://<your-ip>:18736` in your browser.

---

### License

- Code released under the [MIT License](./LICENSE).
- Embedded **Agrave Pro** font (SIL Open Font License 1.1) and **Kalam** font © Indian Type Foundry (SIL Open Font License 1.1).
