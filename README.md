# LSAT BAAL

Free, standalone LSAT study app. Download index.html and open it in a modern browser, or serve this directory with `python3 -m http.server 8000` and visit http://localhost:8000. No build, login, keys or paid APIs.

- 22 short lessons, 32 original questions and 160 choice explanations.
- Smart drills weight recent errors by skill, prioritize unseen items and misses, and penalize immediate repeats. Narrow topics with one question will repeat.
- Timed sets sample without replacement. Scores are raw practice results. Use Tests to record official scaled scores separately.
- Ask provides prepared hints and explanations. It does not contact a human tutor.
- Browser storage holds attempts, goals, completion, scores and a writing draft. Clearing site data removes progress. Use the same browser and origin each time.

Independent, unofficial study material. No official test content is bundled. For official prep, see [LSAC](https://www.lsac.org/lsat/prepare/official-lsat-practice-tests). Some tests require a subscription. Original questions have not been psychometrically calibrated or independently reviewed.

## Editing

All styles, data and behavior live in index.html. Append questions with add() before the UI code. Keep existing order because stored attempts use array indices. Each choice string contains the answer and rationale separated by a pipe. Put the correct choice first. Choices shuffle at runtime.
