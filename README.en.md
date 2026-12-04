# MaiMemo Spelling Workbook

<p align="center">
  <strong><a href="./README.md">简体中文 / Bilingual (README.md)</a> · English</strong>
</p>

An offline-first, single-file interactive English spelling & dictation workbook with native **Docker & Docker Compose** support for self-hosting and **automatic daily refresh** of your **MaiMemo (墨墨背单词)** daily study plan.

---

## Why MaiMemo Spelling Workbook?

Recognizing a word during flashcard review does not guarantee accurate spelling in writing or listening exams. **MaiMemo Spelling Workbook** turns your daily vocabulary list into an active recall desk:

- **Zero Dependencies, Works Offline**: Open `maimemo_spelling_check.html` directly in any browser. Includes an embedded **Kalam** handwriting font and a 1,000+ word built-in dictionary.
- **Natural Human Dual Audio (US & UK)**: Leverages Youdao voice streams (**US `type=2`** and **UK `type=1`**). **American voice plays automatically upon grading** for instantaneous auditory reinforcement.
- **Dual-Platform Sync (MaiMemo & Eudic)**:
  - **MaiMemo**: Fetches both completed and pending words from today's daily study plan.
  - **Eudic (欧路词典)**: Lists and syncs your default **New-Word Notebook (我的生词本)**, any custom vocabulary book, or all books merged via the Eudic Open API (`EUDIC_TOKEN` env var or web settings).
- **Automatic Daily Refresh**:
  1. *Docker setup*: Define `MAIMEMO_TOKEN` and/or `EUDIC_TOKEN` in `docker-compose.yml` for zero-click automatic daily updates.
  2. *Web client*: Check "Remember Token on this device".
  3. The app automatically detects local date transitions to pull fresh words, while preserving active mid-exercise progress within the same day.
- **Full Daily Plan Sync (Completed + Pending)**: Runs via `server.py` (or `docker compose up -d`) to fetch both completed and pending words from the MaiMemo Open API.
- **Memory-Only Token Privacy**: If preferred, your token can remain strictly in volatile memory.

---

## Core Features & Screenshots

### 1. Interactive Card Dictation, Dual-Accent Audio & Character-Level Diff

![Interactive Card Dictation & Character-Level Diff](./docs/screenshots/01-interactive-dictation.png)

- Independent **美音 (US Voice)** and **英音 (UK Voice)** buttons.
- Submitting an answer automatically triggers **instant American pronunciation playback**.
- Dynamic-programming **character-level diff** pinpoints missing letters (`<ins>`) and extra/mistyped letters (`<del>`) immediately upon submission, paired with contextual sentence shadowing.

### 2. Full-Sheet Batch Exam, Confusable Pairs & One-Click Error Export

![Full-Sheet Batch Exam & Confusable Word Pairs](./docs/screenshots/02-batch-sheet-confusables.png)

- Filter by **All Today**, **Pending Today**, **Completed**, **First-Pass Forgot**, **Familiar**, **Confusable Pairs** (`strive/thrive`, `cave/carve`, `adapt/adopt`, etc.), or **Error Notebook**.
- Take a **20- or 30-word Full-Sheet Exam**, grade with one click, persist missed words locally for re-testing, and export missed words (one per line) directly into your MaiMemo Cloud Notepad.

### 3. MaiMemo Daily Plan Sync & Writing Typography Settings

![MaiMemo Daily Plan Sync & Settings Modal](./docs/screenshots/03-maimemo-sync-settings.png)

- Automatically fetches fresh study plans upon date transition.
- Customize English writing typography across **Sans-serif** (default), **Agrave Pro Handwriting**, **Kalam Handwriting**, **Serif**, and **Monospace** fonts with live `18 px – 38 px` sizing.

---

## Quick Start

### Option A: Instant Offline Demo
Open [`maimemo_spelling_check.html`](./maimemo_spelling_check.html) in Chrome, Safari, Edge, or Firefox to practice immediately with the built-in demo deck.

### Option B: Docker Compose (Recommended for NAS / Cloud / Linux)
```bash
# Start container in background
docker compose up -d

# View status & logs
docker compose ps
docker compose logs -f
```
Open `http://<your-host-ip>:18736` in your browser. Configure `MAIMEMO_TOKEN` in `docker-compose.yml` to enable zero-touch daily sync.

### Option C: Native Python / macOS Launcher
- **macOS**: Double-click [`启动墨墨练习.command`](./启动墨墨练习.command)
- **Windows / Linux**:
  ```bash
  python3 server.py
  ```

---

## License

Released under the [MIT License](./LICENSE). Embedded **Agrave Pro** and **Kalam** fonts are licensed under the SIL Open Font License 1.1.
