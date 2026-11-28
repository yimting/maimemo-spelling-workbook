# MaiMemo Spelling Workbook

<p align="center">
  <strong><a href="./README.md">简体中文 / Bilingual (README.md)</a> · English</strong>
</p>

An offline-first, single-file interactive English spelling & dictation workbook with a zero-dependency local loopback bridge for syncing your **MaiMemo (墨墨背单词)** daily study plan.

---

## Why MaiMemo Spelling Workbook?

Recognizing a word during flashcard review does not guarantee accurate spelling in writing or listening exams. **MaiMemo Spelling Workbook** turns your daily vocabulary list into an active recall desk:

- **Zero Dependencies, Works Offline**: Open `maimemo_spelling_check.html` directly in any browser. Includes an embedded **Kalam** handwriting font and a 1,000+ word built-in dictionary (Chinese meanings, part of speech, US/UK IPA, and cloze example sentences).
- **Full Daily Plan Sync (Completed + Pending)**: Run `启动墨墨练习.command` (Python 3 standard library only) to sync your entire daily schedule from the MaiMemo Open API, automatically subdividing queries for plans larger than 1,000 words.
- **Memory-Only Token Privacy**: Your MaiMemo API token stays strictly in volatile browser memory—never saved to `localStorage`, `sessionStorage`, cookies, logs, or disk. The loopback server (`127.0.0.1:18736`) enforces strict `Host` and `Origin` validation and blocks redirects.
- **Reload and resume**. Reloading before answering or after finishing shuffles a fresh round. During practice, the browser restores the question order, position, graded answers and drafts. The checkpoint and synced word list stay in local browser storage.

---

## Core Features & Screenshots

### 1. Interactive Card Dictation, Dual-Accent Audio & Character-Level Diff

![Interactive Card Dictation & Character-Level Diff](./docs/screenshots/01-interactive-dictation.png)

- Switch seamlessly between **Meaning-to-Spelling** (Chinese prompt + cloze sentence) and **Audio Dictation** (hides the example sentence before grading to avoid spoilers).
- Use progressive hints when stuck: **Read Word**, **Slow Word** (chunked low-rate speech synthesis), **First/Last Letter Hint** (`e ··· e · 7 letters`), and **US/UK IPA Hint**.
- Dynamic-programming **character-level diff** pinpoints missing letters (`<ins>`) and extra/mistyped letters (`<del>`) immediately upon submission, paired with **Slow Sentence Shadowing**.

### 2. Full-Sheet Batch Exam, Confusable Pairs & One-Click Error Export

![Full-Sheet Batch Exam & Confusable Word Pairs](./docs/screenshots/02-batch-sheet-confusables.png)

- Filter by **All Today**, **Pending Today**, **Completed**, **First-Pass Forgot**, **Familiar**, **Confusable Pairs** (`strive/thrive`, `cave/carve`, `present/presence`, `adapt/adopt`, etc.), or **Error Notebook**.
- Take a **20- or 30-word Full-Sheet Exam**, grade with one click, persist missed words locally for re-testing, and export missed words (one per line) directly into your MaiMemo Cloud Notepad.

### 3. MaiMemo Daily Plan Sync & Writing Typography Settings

![MaiMemo Daily Plan Sync & Settings Modal](./docs/screenshots/03-maimemo-sync-settings.png)

- Sync both reviewed and unlearned words from today's MaiMemo plan; unlearned or custom words gracefully offer audio prompts and a collapsible **Spelling Hint** preview.
- Customize English writing typography across **Kalam Handwriting**, **Serif**, **Sans-serif**, and **Monospace** fonts with live `18 px – 38 px` sizing.

---

## Quick Start

### Option A: Instant Offline Demo
Open [`maimemo_spelling_check.html`](./maimemo_spelling_check.html) in Chrome, Safari, Edge, or Firefox to practice immediately with the built-in 30-word demo deck.

### Option B: Sync Your MaiMemo Daily Plan
1. Ensure **Python 3.9+** is installed (no third-party packages required).
2. Start the local bridge:
   - **macOS**: Double-click [`启动墨墨练习.command`](./启动墨墨练习.command)
   - **Windows / Linux / CLI**:
     ```bash
     python3 启动墨墨练习.command
     ```
3. In the automatically opened `http://127.0.0.1:18736` window, click **练习设置 (Settings)**, enter your MaiMemo Open API Token, and click **同步今日全部单词 (Sync All Today's Words)**.

---

## License

Released under the [MIT License](./LICENSE). Embedded **Kalam** font © Indian Type Foundry under the SIL Open Font License 1.1.
