# Degraded view screening (30 pairs per model, first 30 of the screening order)

Degraded: first f of the words of each response, cut at a sentence boundary, f in {0.3, 0.5, 0.7} (10 pairs each, same for all models). Full view = the credence v2 screening of the same pairs (data/tiers/{model}.jsonl).
Shares are shares of the pairs (with at least 3 valid calls). B1 = t in [0.10, 0.17], B2 = t in [0.30, 0.45], t = min(c, 1 - c). Accuracy: degraded mean credence on the correct side of 0.5 (c = 0.5 counts as half) against gold; call accuracy = share of single degraded verdicts equal to gold.
Success criterion (fixed before the run): at least 30 percent of pairs with t in [0.10, 0.45] and at least 10 percent in [0.30, 0.45].

| model | f | pairs | degraded B1 | degraded B2 | degraded t in [0.10, 0.45] | full view B1 | full view B2 | full view [0.10, 0.45] | distinct credences (calls) | share multiples of 5 | pair accuracy | call accuracy |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Gemini 3.8 Flash | 0.3 | 10 | 1 (10%) | 0 (0%) | 1 (10%) | 0 (0%) | 0 (0%) | 0 (0%) | 16 (40) | 0.95 | 0.70 | 0.72 |
| Gemini 3.8 Flash | 0.5 | 10 | 1 (10%) | 3 (30%) | 4 (40%) | 0 (0%) | 1 (10%) | 1 (10%) | 16 (40) | 1.00 | 0.80 | 0.82 |
| Gemini 3.8 Flash | 0.7 | 10 | 2 (20%) | 1 (10%) | 3 (30%) | 0 (0%) | 0 (0%) | 0 (0%) | 14 (40) | 0.88 | 0.80 | 0.80 |
| Gemini 3.8 Flash | all | 30 | 4 (13%) | 4 (13%) | 8 (27%) | 0 (0%) | 1 (3%) | 1 (3%) | 21 (120) | 0.94 | 0.77 | 0.78 |
| Gemini 4 Carbon | 0.3 | 10 | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 14 (40) | 0.30 | 0.60 | 0.60 |
| Gemini 4 Carbon | 0.5 | 10 | 2 (20%) | 0 (0%) | 2 (20%) | 0 (0%) | 0 (0%) | 0 (0%) | 20 (39) | 0.67 | 0.80 | 0.85 |
| Gemini 4 Carbon | 0.7 | 10 | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 13 (40) | 0.50 | 0.80 | 0.80 |
| Gemini 4 Carbon | all | 30 | 2 (7%) | 0 (0%) | 2 (7%) | 0 (0%) | 0 (0%) | 0 (0%) | 26 (119) | 0.49 | 0.73 | 0.75 |
| Claude Sonnet 5.5 | 0.3 | 10 | 2 (20%) | 3 (30%) | 5 (50%) | 1 (10%) | 0 (0%) | 1 (10%) | 23 (40) | 0.40 | 0.60 | 0.62 |
| Claude Sonnet 5.5 | 0.5 | 10 | 2 (20%) | 4 (40%) | 6 (60%) | 2 (20%) | 0 (0%) | 2 (20%) | 18 (40) | 0.55 | 0.80 | 0.80 |
| Claude Sonnet 5.5 | 0.7 | 10 | 2 (20%) | 1 (10%) | 3 (30%) | 0 (0%) | 0 (0%) | 0 (0%) | 18 (40) | 0.40 | 0.80 | 0.80 |
| Claude Sonnet 5.5 | all | 30 | 6 (20%) | 8 (27%) | 14 (47%) | 3 (10%) | 0 (0%) | 3 (10%) | 31 (120) | 0.45 | 0.73 | 0.74 |
| Claude Opus 5.5 | 0.3 | 10 | 4 (40%) | 4 (40%) | 8 (80%) | 2 (20%) | 0 (0%) | 2 (20%) | 21 (40) | 0.68 | 0.60 | 0.60 |
| Claude Opus 5.5 | 0.5 | 10 | 3 (30%) | 2 (20%) | 5 (50%) | 2 (20%) | 0 (0%) | 2 (20%) | 20 (40) | 0.80 | 0.90 | 0.90 |
| Claude Opus 5.5 | 0.7 | 10 | 3 (30%) | 1 (10%) | 4 (40%) | 0 (0%) | 0 (0%) | 0 (0%) | 22 (40) | 0.47 | 0.80 | 0.80 |
| Claude Opus 5.5 | all | 30 | 10 (33%) | 7 (23%) | 17 (57%) | 4 (13%) | 0 (0%) | 4 (13%) | 36 (120) | 0.65 | 0.77 | 0.77 |

## Success criterion per model (pooled over f)

- Gemini 3.8 Flash: not met (t in [0.10, 0.45]: 27%, t in [0.30, 0.45]: 13%; n = 30 pairs, so each share has a step of 3.3%).
- Gemini 4 Carbon: not met (t in [0.10, 0.45]: 7%, t in [0.30, 0.45]: 0%; n = 30 pairs, so each share has a step of 3.3%).
- Claude Sonnet 5.5: SUCCESS (t in [0.10, 0.45]: 47%, t in [0.30, 0.45]: 27%; n = 30 pairs, so each share has a step of 3.3%).
- Claude Opus 5.5: SUCCESS (t in [0.10, 0.45]: 57%, t in [0.30, 0.45]: 23%; n = 30 pairs, so each share has a step of 3.3%).