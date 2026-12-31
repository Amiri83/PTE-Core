# PTE-Core

Listening practice for three PTE Core tasks: an offline Android app and the same thing in a browser. All texts are original.

- **Web:** https://amiri83.github.io/PTE-Core/
- **Android:** https://github.com/Amiri83/PTE-Core/raw/apk/core-practice.apk

Not affiliated with Pearson. No official test material, name or logo is used in the app.

| Task | In the exam | Here |
|---|---|---|
| Summarize Spoken Text | 1-2 items, 45-75 s, 20-30 words, 8 minutes | 20 recordings |
| Select Missing Word | 1-2 items, 20-70 s, 3-5 choices | 20 recordings |
| Write from Dictation | 3-4 items, 3-5 s | 120 sentences in 12 topics |

Everything plays once. Format and scoring follow Pearson's [test format page](https://www.pearsonpte.com/pte-core/test-format/listening/) and [score guide](https://www.pearsonpte.com/ctf-assets/yqwtwibiobs4/4YEY3FefBoAMjxZ94QkBP4/bc9c70ebbfc7b249ad6d21195e8ed0fc/PTE_Core_Score_Guide_Jan_24_V1.pdf).

## Scoring in the app
- **Dictation:** one point for each word typed correctly. Digits and number words both count, and so do Canadian, British and American spelling. Capitals and punctuation are ignored.
- **Endings:** right or wrong.
- **Summary:** content (main points found by keywords), length and spelling, 0 to 2 each. If content or length is 0, the total is 0. Grammar and vocabulary are not scored: a button copies the text for an AI.

## Edit a test
Edit `tests/<id>/test.json` on GitHub and commit to `main`. The website and the app pick it up. Ids: `s` summary, `e` ending, `d` dictation. Changing the spoken words does not change the recording: edit `content/` and record again.

## Files
- `content/`: the texts. `tts.py`: checks and records them. `pack.py`: builds `assets/`, `dist/` and `site/`
- `assets/index.html`: the app. `words.txt`: spelling list, common words first (SCOWL, from the Debian wordlist packages)
- `android/`: WebView shell and downloader. `build.sh`: builds the APK without Gradle
- `check.py`: tests the page in a browser
- Branches: `main` source, `packs` updates for the app, `gh-pages` website, `apk` latest APK

## Build
```
python3 pack.py && KEYSTORE=/path/key.jks KEYPASS=... ./build.sh
```
Bump `versionCode` in `android/AndroidManifest.xml` for each release, and sign with the same key or the phone will refuse the update.

## Record
`pip install kokoro-onnx soundfile pocketsphinx`, then put `kokoro-v1.0.onnx` (saved as `k32.onnx`) and `voices-v1.0.bin` from the [kokoro-onnx releases](https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0) in `../tts/`. Run `python3 tts.py check`, then `python3 tts.py s21`.
