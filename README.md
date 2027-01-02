# PTE-Core

Practice for all 19 PTE Core tasks, a spelling trainer, and an exam mode: a website and an offline Android app. All texts, recordings and pictures are original.

- **Web:** https://amiri83.github.io/PTE-Core/
- **Android:** https://github.com/Amiri83/PTE-Core/raw/apk/core-practice-2.2.apk

Not affiliated with Pearson. No official test material, name or logo is used in the app.

| Part | Task (letter in the ids) | In one exam | Here |
|---|---|---|---|
| 1 Speaking & Writing | Read Aloud (a) | 6-7 | 18 |
| | Repeat Sentence (r) | 10-12 | 36 |
| | Describe Image (i) | 3-4 | 10 |
| | Respond to a Situation (t) | 2-4 | 8 |
| | Answer Short Question (q) | 5-6 | 24 |
| | Summarize Written Text (w) | 1-2 | 5 |
| | Write Email (m) | 2-3 | 7 |
| 2 Reading | Reading & Writing: Fill in the Blanks (b) | 5-6 | 12 |
| | Multiple Choice, Multiple Answers (c) | 1-2 | 4 |
| | Reorder Paragraph (o) | 2-3 | 8 |
| | Fill in the Blanks (f) | 4-5 | 12 |
| | Multiple Choice, Single Answer (g) | 1-2 | 4 |
| 3 Listening | Summarize Spoken Text (s) | 1-2 | 20 |
| | Multiple Choice, Multiple Answers (j) | 1-2 | 6 |
| | Fill in the Blanks (l) | 2-3 | 8 |
| | Multiple Choice, Single Answer (k) | 1-2 | 6 |
| | Select Missing Word (e) | 1-2 | 20 |
| | Highlight Incorrect Words (h) | 1-2 | 6 |
| | Write from Dictation (d) | 3-4 | 120 |
| Extra | Spelling words (z) | | 252 |

Numbers, order and scoring follow Pearson's [2026 score guide](https://www.pearsonpte.com/content/dam/ELL/pte/pearsonpte/pdfs/PTE-Core-Score-Guide-2026.pdf) and test format pages ([Part 1](https://www.pearsonpte.com/pte-core/test-format/speaking-writing/), [Part 2](https://www.pearsonpte.com/pte-core/test-format/reading.html), [Part 3](https://www.pearsonpte.com/pte-core/test-format/listening/)).

## On an Ubuntu computer
Installs or updates it in `~/core-practice` and starts it. Only Python 3 is needed.
```
mkdir -p ~/core-practice && curl -fL https://github.com/Amiri83/PTE-Core/archive/refs/heads/gh-pages.tar.gz | tar xz --strip-components=1 -C ~/core-practice && python3 ~/core-practice/pc.py --install
```
Later, open "Core Practice" in the applications menu or run `python3 ~/core-practice/pc.py`. It opens http://localhost:8765 and works offline.

- **Database:** `~/.local/share/core-practice/progress.db` (SQLite; table `answers`, one row per answer). Updates do not touch it.
- **Phone:** with both on the same Wi-Fi, open Progress in the phone app and type the address and code that `pc.py` shows. After that it syncs when the app opens and after each session, while `pc.py` is running. If it cannot connect: `sudo ufw allow 8765/tcp`. The connection is not encrypted, so use it only in a network you trust. `--local` switches phone access off.
- **Mistakes as text:** "My mistakes" on the first screen lists every question without full points, in all tasks. It can be seen, tried again, or saved as a text file.

## Exam mode
The full test or one part. Questions are drawn at random, least practised first. Recordings play once, there is no way back, and feedback comes at the end.

Part 1 has a time for each question: Read Aloud 30-40 s to prepare, Describe Image 25 s + 40 s, Respond to a Situation 20 s + 40 s, Short Question 10 s, Summarize Written Text 10 min, Email 9 min. A recording stops after 3 seconds of silence. Parts 2 and 3 have one clock, and Summarize Spoken Text has its own 8 minutes.

Not published by Pearson, so chosen here: the exact clock of a given test (only 27-37 and 22-37 minutes are official; the app goes from the shortest to the longest as the number of questions grows), the wait before some recordings, and the recording time of Read Aloud.

## Scoring in the app
- **Choices, gaps, order, wrong words, dictation:** as in the score guide, with -1 for a wrong choice in the multiple-answer and wrong-word tasks. Canadian, British and American spelling are accepted.
- **Speaking:** only the words. In Chrome on a computer, speech is turned into text by the browser (Chrome sends the sound to Google). Elsewhere, the user listens to the recording and chooses the score. Pronunciation and fluency are not scored. Recordings stay in the page and are gone when it is closed.
- **Summaries and email:** content (by keywords), length, and where the exam scores them spelling and email conventions. Grammar, vocabulary and organization are not scored: a button copies the text for an AI.

## Spelling
Words misspelled in dictations, gaps, summaries and emails are added to the user's list. A wrong word comes back in the same round, then after about 1, 3 and 7 days. "Commonly misspelled words" shows the words in `COMMON` in `content/spelling.py` with the usual mistake.

## Edit a test
Edit `tests/<id>/test.json` on GitHub and commit to `main`. The website and the app pick it up. Ids start with the letters in the table. Changing the spoken words does not change the recording: edit `content/` and record again.

## Files
- `content/`: the texts. `tts.py`: checks and records them. `pack.py`: builds `assets/`, `dist/` and `site/`
- `assets/index.html`: the shell, progress, and the s, e and d tasks. `assets/tasks.js`: all other tasks, spelling and exam mode. `words.txt`: spelling list, common words first (SCOWL, from the Debian wordlist packages)
- `android/`: WebView shell and downloader. `build.sh`: builds the APK without Gradle
- `pc.py`: the local server with the SQLite database. `check_pc.py`: tests it
- `check.py`: tests the page in a browser
- Branches: `main` source, `packs` updates for the app, `gh-pages` website, `apk` latest APK

## Build
```
python3 pack.py && KEYSTORE=/path/key.jks KEYPASS=... ./build.sh
```
Bump `versionCode` in `android/AndroidManifest.xml` for each release, and sign with the same key or the phone will refuse the update.

## Record
`pip install kokoro-onnx soundfile pocketsphinx`, then put `kokoro-v1.0.onnx` (saved as `k32.onnx`) and `voices-v1.0.bin` from the [kokoro-onnx releases](https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0) in `../tts/`. Run `python3 tts.py check`, then `python3 tts.py s21`.
