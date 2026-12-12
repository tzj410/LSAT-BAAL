# LSAT BAAL

Free standalone practice app. Download index.html and open it in a modern browser or serve this directory with `python3 -m http.server 8000` and visit http://localhost:8000. No account, build or paid API required.

## Study workflow

1. Use a fresh [official test through LSAC](https://www.lsac.org/lsat/prepare/official-lsat-practice-tests) to establish a baseline. Some exams require LawHub Advantage. In Tests, log scaled scores and record individual question numbers, skills and personal reflections.
2. Work through 22 short lessons with application exercises. Write a prediction before revealing the worked solution. The writing exercise saves a draft without grading it.
3. Drill one skill or mix topics. Smart selection combines recent mistakes, confidence, prior help, difficulty, novelty and spacing. Misses and assisted or uncertain answers return after 1, 3, 7, 14 and 30 days as you retry successfully. “Check with blind retry” offers a second pass after a miss while preserving the first result.
4. Use Ask for prepared hints, examples and choice comparisons. Pre-submission help is marked assisted. Progress separates first unassisted answers from aggregate accuracy.
5. Use the full simulation for pacing. The single 102-question form uses the same pool as drills. Three 25-question LR sections and a 27-question RC section are shuffled, with one LR section excluded from the 77-point raw count. A ten-minute break follows section two. Timed choices lock before optional blind review. Review the most recent timed set from Progress. Check readiness on unseen official tests.

## Limits and storage

Original, unofficial material with 510 choice rationales. Difficulty tiers are editorial estimates. The content has not been independently validated, equated with official exams or calibrated to predict a scaled score. No live tutoring, licensed test library or official score integration. Independent of LSAC and LSAT Demon.

Progress stays in browser local storage. The current timed session uses session storage for same-tab reloads where available. Deadlines continue during reloads. Leaving via the app discards unfinished sets. Clearing storage or changing origins can remove access to progress. Avoid shared browsers for private notes.

## Development

All code and data are in index.html. Keep existing question and lesson order to preserve stored IDs. Keyed answers come first in source and shuffle in the browser. If adding questions, update full-form selection and totals. Test the timers, score exclusions, blind review, reloads and narrow screens after changes.
