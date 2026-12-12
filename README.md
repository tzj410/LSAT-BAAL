# LSAT BAAL

Free, dark-themed standalone practice app. Download index.html and open it in a modern browser or serve this directory with `python3 -m http.server 8000` and visit http://localhost:8000. No account, build or paid API required.

## Official practice

1. Choose **Official** and download an original **September 2025**, **April 2025**, **February 2024**, **January 2023** or **April 2022** disclosure PDF from [LSAC](https://www.lsac.org/lsat-disclosed-tests). The 2025–26 disclosure is the September form. Use the original file, not a PDF printed from another viewer.
2. Click **Open LSAC PDF**. The browser verifies the exact version by SHA-256 and reads the questions, answer key and conversion table locally. No file upload, remote AI or third-party PDF service is used. The file and extracted text are kept in memory only. Reopen the same file after a refresh. Closing a PDF removes it from the practice interface.
3. Choose one section or all three scored sections with standard, 1.5×, 2× or untimed practice. The five booklets contain 78, 77, 75, 76 and 75 questions respectively. The three older forms each include 23 retired Analytical Reasoning questions. Timers continue when leaving the page. A timed run has a ten-minute break after section two.
4. Reconsider locked answers in blind review. First-pass results alone determine the form-specific practice conversion. The conversion is shown only for complete three-section runs. Retakes, untimed work and previously drilled items can distort a readiness estimate.
5. Review your mistakes and add topics to the study plan. Question notes and topic labels are original BAAL guidance, not LSAC explanations. Reflow can change typography. Open the linked PDF page to check emphasis or original layout.
6. For one-at-a-time practice, choose an adaptive or skill-specific official drill. Drills share content with full runs. Unfinished attempts reserve their questions from the drill pool. Finish or remove those attempts to release them.

### Four-section practice

Open at least two booklets, then choose **Choose sections**. The builder uses the 312 Logical Reasoning and Reading Comprehension questions across all five booklets. All five together provide seven LR and five RC sections, enough for three non-overlapping four-section simulations before any other practice. Suggestions favor fresh sections and reserve unfinished work. You may override them. One section is unscored, and the report shows raw totals only. These mixes reuse booklet questions.

### LawHub catalog

**Official → LawHub** lists PrepTests 101–159 with search, access filters, bookmarks, score logging and a mistake log. Select the corresponding number on [LawHub](https://app.lawhub.org/library/fulltests) to take the test. Four listings are marked free. The remaining tests require additional access. Scores and bookmarks stay in your browser.

LSAC distinguishes these disclosed forms from the LawHub PrepTest catalog. No official PDFs, question text, answer keys or conversion tables are distributed with the app. Other PDF versions are rejected rather than scored against the wrong layout. Manual answer sheets remain available. Browser support requires Web Crypto and DecompressionStream. Use a recent Chromium browser and a local file or HTTPS.

## Study workflow

1. Use a fresh [official test through LSAC](https://www.lsac.org/lsat/prepare/official-lsat-practice-tests) to establish a baseline. Some exams require LawHub Advantage. In Tests, log scaled scores and record individual question numbers, skills and personal reflections.
2. Work through 22 short lessons with application exercises and 44 interactive checks. Write a prediction before revealing the worked solution. Tests also offers four timed writing prompts with a planning phase, an essay phase and an ungraded self-review.
3. Drill one skill or mix topics. Smart selection combines recent mistakes, confidence, prior help, difficulty, novelty and spacing. Misses and assisted or uncertain answers return after 1, 3, 7, 14 and 30 days as you retry successfully. “Check with blind retry” offers a second pass after a miss while preserving the first result.
4. Use Ask for hints, examples, comparisons and short “Quiz me” checks. Each of the 102 original questions has a worked explanation with a passage clue. Review compares your first pick to the key and calls out changes on a second pass. Pre-submission help is marked assisted. Progress separates first unassisted answers from aggregate accuracy.
5. Use the full simulation for pacing. The single 102-question form uses the same pool as drills. Three 25-question LR sections and a 27-question RC section are shuffled, with one LR section excluded from the 77-point raw count. A ten-minute break follows section two. Timed choices lock before optional blind review. Review the 20 most recent saved sets from Progress. Older versions only saved details for the last set. Check readiness on unseen official tests.

## More study tools

- **Released sections.** Tests links to two public LSAC booklets and five companion sheets for Logical Reasoning and Reading Comprehension. Keep the PDF in another tab. Match the booklet, section and question count before entering the answer key. Timed and blind-review scores depend on accurate transcription. The older booklet’s Analytical Reasoning section is excluded.
- **Logic lab.** Practice conditional reasoning outside the main bank. A finite model checks every possible assignment of attributes. Each wrong answer has a concrete counterexample. These are generated skill exercises, may repeat, and do not count toward exam accuracy.
- **Ask.** Guided mode handles hints, choice letters, study advice and examples. Try “What about B?” after a comparison, “What is a contrapositive?” or “Quiz me”. The last 12 turns per attempt stay in memory until cleared or refreshed. Timed questions and blind review keep Ask locked until grading. After grading an imported test, Ask combines the local key with question-specific BAAL notes for all 381 items. Distractor checks on imported items are prompts based on wording and skill. They are not a complete set of individually authored wrong-answer rationales. On supported browsers an optional on-device model can respond to free-form questions about original BAAL drills. Imported tests stay in guided mode. If a download is needed, the app asks before starting it. The model can be unavailable or mistaken. Use the written key as the reference. See [Chrome Prompt API support](https://developer.chrome.com/docs/ai/prompt-api).
- **Progress.** Filter prior questions by skill and answer status, compare independent attempts and export practice history as CSV. The export is an activity report, not a complete restorable backup.
- **Controls.** Choose A through E, hold Shift while choosing to eliminate or restore, press F to flag a timed question and use arrow keys to navigate. Reading options include font size, contrast and countdown visibility.

## Limits and storage

Original, unofficial material with 510 choice rationales. Difficulty tiers are editorial estimates. The content has not been independently validated, equated with official exams or calibrated to predict a scaled score. No live tutoring, licensed test library or official score integration. Independent of LSAC and LSAT Demon.

Progress stays in browser local storage. The current timed session uses session storage for same-tab reloads where available. Deadlines continue during reloads. Leaving via the app discards unfinished sets. Clearing storage or changing origins can remove access to progress. Avoid shared browsers for private notes.

## Development

The runtime and original practice data are in index.html. Official practice reads user-selected files. Keep existing question and lesson order to preserve stored IDs. Keyed answers come first in source and shuffle in the browser. If adding questions, update full-form selection and totals. Test the timers, score exclusions, blind review, reloads and narrow screens after changes.

## Browser regression suite

From the repository root with Python 3.10 or later, run the following commands.

```sh
python -m pip install playwright
python -m playwright install chromium
python tests/study.py
```

You can also set CHROMIUM to the executable path of a compatible browser. The suite uses a temporary browser profile. It checks the main study workflows, scoring, timer recovery, official worksheets with dummy keys, writing drafts, 3,000 generated cases and responsive layouts. The AI integration uses a stub and a simulated failure. The suite does not validate live model quality, external link uptime or the academic validity of the original questions.


For additional integration checks, supply your own unmodified LSAC disclosure PDFs locally. Keep them outside the repository.

```sh
python tests/official.py /path/to/april.pdf /path/to/september.pdf /path/to/feb2024.pdf /path/to/jan2023.pdf /path/to/apr2022.pdf
```

The official suite checks the catalog, dark mode, custom scoring with multiple booklets, PDF recognition, drills, all question screens, answer locking, score conversion, break recovery, notes, retakes and rejection of unsupported files. These are functional tests, not independent academic validation.
