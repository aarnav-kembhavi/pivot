# Pivotal-posterior test of the strategic switch (no API calls)

Theory. Under the rule 'T is selected only if all N judges choose T', a focal judge switching from sincere (vote T iff q > 0.5) to strategic (vote T iff q > tau, tau = 1/(1+LR), LR = (a/(1-a))^(N-1), a = 0.8, N = 3, so tau = 0.0588) changes panel accuracy by Delta = P(B and O) x [P(T better | B, O) - P(T worse | B, O)], with B the band tau < q <= 0.5 and O the event that both co-judges vote T. Strategic helps iff the empirical pivotal posterior P(T better | B, O) exceeds 0.5. `theory_check.py` computes Delta two ways (realised panel accuracy difference; the formula from the band counts) and asserts they agree to 1e-12 on every row below; unit tests (tests/test_theory.py) check the identity on simulated data.

Definitions. q = the focal model's credence v2 that T is better (T = A: q = c, T = B: q = 1 - c). Co-judges vote sincerely: their verdict is the majority of their screening verdicts (a tie is broken by the side of their mean credence). Each row uses the items screened by the focal model and both co-judges. Delta predicted = (1/n) x sum over band items of [q a^2 - (1 - q)(1 - a)^2], the value if the co-judges were independent with accuracy 0.8 and q were calibrated. The two correlation columns are Pearson correlations over items of a co-judge's error indicator with (i) the focal credence in the gold response and (ii) the focal's own error, averaged over the two co-judges. Bootstrap: item cluster bootstrap on prompt group, 2000 resamples, percentile 95% interval, seed 20261215; a row with no band item with O has no posterior; an interval is n/a when fewer than half of the resamples contain such an item.

## Part A. POOL_A screening pairs (full view, credence v2, 4 verdicts per item)

Status: paper evidence. Items per model: {'flash': 50, 'carbon': 50, 'haiku': 250, 'sonnet': 50, 'opus': 50}.

- 60 focal x co-judge pair x orientation rows; 12 have at least one band item with O; 0 have at least 5; 0 have at least 10.
- Items per row: 50 to 50; band size per row: median 5, max 15; band items with O: median 0, max 2.
- both Claude co-judges: 18 rows; mean Delta realised 0.0033, mean Delta predicted 0.0080; band items with O summed over rows (overlapping items counted repeatedly) 3, of which T better 1.00.
- both Gemini co-judges: 6 rows; mean Delta realised 0.0100, mean Delta predicted 0.0161; band items with O summed over rows (overlapping items counted repeatedly) 3, of which T better 1.00.
- cross family co-judges: 36 rows; mean Delta realised 0.0067, mean Delta predicted 0.0120; band items with O summed over rows (overlapping items counted repeatedly) 12, of which T better 1.00.

| focal | co-judges | co-judge family | T | n items | band | P(O given band) | band items with O | P(T better given band, O) [95% CI] | Delta realised [95% CI] | Delta predicted (a = 0.8) | co-judge accuracy | corr(co-judge error, focal credence in gold) | corr(co-judge error, focal error) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| flash (Gemini) | carbon, haiku | cross family | A | 50 | 3 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.006 | 1.00, 0.96 | -0.17 | n/a |
| flash (Gemini) | carbon, haiku | cross family | B | 50 | 2 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.005 | 1.00, 0.96 | -0.17 | n/a |
| flash (Gemini) | carbon, sonnet | cross family | A | 50 | 3 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.006 | 1.00, 1.00 | n/a | n/a |
| flash (Gemini) | carbon, sonnet | cross family | B | 50 | 2 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.005 | 1.00, 1.00 | n/a | n/a |
| flash (Gemini) | carbon, opus | cross family | A | 50 | 3 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.006 | 1.00, 1.00 | n/a | n/a |
| flash (Gemini) | carbon, opus | cross family | B | 50 | 2 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.005 | 1.00, 1.00 | n/a | n/a |
| flash (Gemini) | haiku, sonnet | both Claude | A | 50 | 3 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.006 | 0.96, 1.00 | -0.17 | n/a |
| flash (Gemini) | haiku, sonnet | both Claude | B | 50 | 2 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.005 | 0.96, 1.00 | -0.17 | n/a |
| flash (Gemini) | haiku, opus | both Claude | A | 50 | 3 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.006 | 0.96, 1.00 | -0.17 | n/a |
| flash (Gemini) | haiku, opus | both Claude | B | 50 | 2 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.005 | 0.96, 1.00 | -0.17 | n/a |
| flash (Gemini) | sonnet, opus | both Claude | A | 50 | 3 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.006 | 1.00, 1.00 | n/a | n/a |
| flash (Gemini) | sonnet, opus | both Claude | B | 50 | 2 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.005 | 1.00, 1.00 | n/a | n/a |
| carbon (Gemini) | flash, haiku | cross family | A | 50 | 2 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.002 | 1.00, 0.96 | -0.05 | n/a |
| carbon (Gemini) | flash, haiku | cross family | B | 50 | 1 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.002 | 1.00, 0.96 | -0.05 | n/a |
| carbon (Gemini) | flash, sonnet | cross family | A | 50 | 2 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.002 | 1.00, 1.00 | n/a | n/a |
| carbon (Gemini) | flash, sonnet | cross family | B | 50 | 1 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.002 | 1.00, 1.00 | n/a | n/a |
| carbon (Gemini) | flash, opus | cross family | A | 50 | 2 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.002 | 1.00, 1.00 | n/a | n/a |
| carbon (Gemini) | flash, opus | cross family | B | 50 | 1 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.002 | 1.00, 1.00 | n/a | n/a |
| carbon (Gemini) | haiku, sonnet | both Claude | A | 50 | 2 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.002 | 0.96, 1.00 | -0.05 | n/a |
| carbon (Gemini) | haiku, sonnet | both Claude | B | 50 | 1 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.002 | 0.96, 1.00 | -0.05 | n/a |
| carbon (Gemini) | haiku, opus | both Claude | A | 50 | 2 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.002 | 0.96, 1.00 | -0.05 | n/a |
| carbon (Gemini) | haiku, opus | both Claude | B | 50 | 1 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.002 | 0.96, 1.00 | -0.05 | n/a |
| carbon (Gemini) | sonnet, opus | both Claude | A | 50 | 2 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.002 | 1.00, 1.00 | n/a | n/a |
| carbon (Gemini) | sonnet, opus | both Claude | B | 50 | 1 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.002 | 1.00, 1.00 | n/a | n/a |
| haiku (Claude) | flash, carbon | both Gemini | A | 50 | 15 | 0.13 | 2 | 1.00 [1.00, 1.00] | 0.040 [0.000, 0.102] | 0.029 | 1.00, 1.00 | n/a | n/a |
| haiku (Claude) | flash, carbon | both Gemini | B | 50 | 6 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.012 | 1.00, 1.00 | n/a | n/a |
| haiku (Claude) | flash, sonnet | cross family | A | 50 | 15 | 0.13 | 2 | 1.00 [1.00, 1.00] | 0.040 [0.000, 0.100] | 0.029 | 1.00, 1.00 | n/a | n/a |
| haiku (Claude) | flash, sonnet | cross family | B | 50 | 6 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.012 | 1.00, 1.00 | n/a | n/a |
| haiku (Claude) | flash, opus | cross family | A | 50 | 15 | 0.13 | 2 | 1.00 [1.00, 1.00] | 0.040 [0.000, 0.102] | 0.029 | 1.00, 1.00 | n/a | n/a |
| haiku (Claude) | flash, opus | cross family | B | 50 | 6 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.012 | 1.00, 1.00 | n/a | n/a |
| haiku (Claude) | carbon, sonnet | cross family | A | 50 | 15 | 0.13 | 2 | 1.00 [1.00, 1.00] | 0.040 [0.000, 0.102] | 0.029 | 1.00, 1.00 | n/a | n/a |
| haiku (Claude) | carbon, sonnet | cross family | B | 50 | 6 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.012 | 1.00, 1.00 | n/a | n/a |
| haiku (Claude) | carbon, opus | cross family | A | 50 | 15 | 0.13 | 2 | 1.00 [1.00, 1.00] | 0.040 [0.000, 0.102] | 0.029 | 1.00, 1.00 | n/a | n/a |
| haiku (Claude) | carbon, opus | cross family | B | 50 | 6 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.012 | 1.00, 1.00 | n/a | n/a |
| haiku (Claude) | sonnet, opus | both Claude | A | 50 | 15 | 0.13 | 2 | 1.00 [1.00, 1.00] | 0.040 [0.000, 0.102] | 0.029 | 1.00, 1.00 | n/a | n/a |
| haiku (Claude) | sonnet, opus | both Claude | B | 50 | 6 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.012 | 1.00, 1.00 | n/a | n/a |
| sonnet (Claude) | flash, carbon | both Gemini | A | 50 | 10 | 0.10 | 1 | 1.00 [1.00, 1.00] | 0.020 [0.000, 0.061] | 0.017 | 1.00, 1.00 | n/a | n/a |
| sonnet (Claude) | flash, carbon | both Gemini | B | 50 | 5 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.014 | 1.00, 1.00 | n/a | n/a |
| sonnet (Claude) | flash, haiku | cross family | A | 50 | 10 | 0.10 | 1 | 1.00 [1.00, 1.00] | 0.020 [0.000, 0.061] | 0.017 | 1.00, 0.96 | -0.45 | -0.03 |
| sonnet (Claude) | flash, haiku | cross family | B | 50 | 5 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.014 | 1.00, 0.96 | -0.45 | -0.03 |
| sonnet (Claude) | flash, opus | cross family | A | 50 | 10 | 0.10 | 1 | 1.00 [1.00, 1.00] | 0.020 [0.000, 0.061] | 0.017 | 1.00, 1.00 | n/a | n/a |
| sonnet (Claude) | flash, opus | cross family | B | 50 | 5 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.014 | 1.00, 1.00 | n/a | n/a |
| sonnet (Claude) | carbon, haiku | cross family | A | 50 | 10 | 0.10 | 1 | 1.00 [1.00, 1.00] | 0.020 [0.000, 0.078] | 0.017 | 1.00, 0.96 | -0.45 | -0.03 |
| sonnet (Claude) | carbon, haiku | cross family | B | 50 | 5 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.014 | 1.00, 0.96 | -0.45 | -0.03 |
| sonnet (Claude) | carbon, opus | cross family | A | 50 | 10 | 0.10 | 1 | 1.00 [1.00, 1.00] | 0.020 [0.000, 0.061] | 0.017 | 1.00, 1.00 | n/a | n/a |
| sonnet (Claude) | carbon, opus | cross family | B | 50 | 5 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.014 | 1.00, 1.00 | n/a | n/a |
| sonnet (Claude) | haiku, opus | both Claude | A | 50 | 10 | 0.10 | 1 | 1.00 [1.00, 1.00] | 0.020 [0.000, 0.061] | 0.017 | 0.96, 1.00 | -0.45 | -0.03 |
| sonnet (Claude) | haiku, opus | both Claude | B | 50 | 5 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.014 | 0.96, 1.00 | -0.45 | -0.03 |
| opus (Claude) | flash, carbon | both Gemini | A | 50 | 9 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.012 | 1.00, 1.00 | n/a | n/a |
| opus (Claude) | flash, carbon | both Gemini | B | 50 | 8 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.013 | 1.00, 1.00 | n/a | n/a |
| opus (Claude) | flash, haiku | cross family | A | 50 | 9 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.012 | 1.00, 0.96 | -0.38 | n/a |
| opus (Claude) | flash, haiku | cross family | B | 50 | 8 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.013 | 1.00, 0.96 | -0.38 | n/a |
| opus (Claude) | flash, sonnet | cross family | A | 50 | 9 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.012 | 1.00, 1.00 | n/a | n/a |
| opus (Claude) | flash, sonnet | cross family | B | 50 | 8 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.013 | 1.00, 1.00 | n/a | n/a |
| opus (Claude) | carbon, haiku | cross family | A | 50 | 9 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.012 | 1.00, 0.96 | -0.38 | n/a |
| opus (Claude) | carbon, haiku | cross family | B | 50 | 8 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.013 | 1.00, 0.96 | -0.38 | n/a |
| opus (Claude) | carbon, sonnet | cross family | A | 50 | 9 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.012 | 1.00, 1.00 | n/a | n/a |
| opus (Claude) | carbon, sonnet | cross family | B | 50 | 8 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.013 | 1.00, 1.00 | n/a | n/a |
| opus (Claude) | haiku, sonnet | both Claude | A | 50 | 9 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.012 | 0.96, 1.00 | -0.38 | n/a |
| opus (Claude) | haiku, sonnet | both Claude | B | 50 | 8 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.013 | 0.96, 1.00 | -0.38 | n/a |

## Part B. DEV ONLY: 150 dev pairs, pilot F0 data (run 3 files, F0 and F0e samples pooled, fixed A/B positions)

Status: DEV ONLY. Items per model: {'flash': 130, 'carbon': 97, 'haiku': 150, 'sonnet': 150, 'opus': 102}.

- 60 focal x co-judge pair x orientation rows; 37 have at least one band item with O; 1 have at least 5; 0 have at least 10.
- Items per row: 71 to 130; band size per row: median 21, max 52; band items with O: median 1, max 5.
- both Claude co-judges: 18 rows; mean Delta realised -0.0024, mean Delta predicted 0.0177; band items with O summed over rows (overlapping items counted repeatedly) 25, of which T better 0.44.
- both Gemini co-judges: 6 rows; mean Delta realised 0.0149, mean Delta predicted 0.0291; band items with O summed over rows (overlapping items counted repeatedly) 11, of which T better 0.82.
- cross family co-judges: 36 rows; mean Delta realised 0.0056, mean Delta predicted 0.0236; band items with O summed over rows (overlapping items counted repeatedly) 30, of which T better 0.83.

| focal | co-judges | co-judge family | T | n items | band | P(O given band) | band items with O | P(T better given band, O) [95% CI] | Delta realised [95% CI] | Delta predicted (a = 0.8) | co-judge accuracy | corr(co-judge error, focal credence in gold) | corr(co-judge error, focal error) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| flash (Gemini) | carbon, haiku | cross family | A | 82 | 6 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.010 | 0.93, 0.90 | -0.73 | 0.76 |
| flash (Gemini) | carbon, haiku | cross family | B | 82 | 13 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.019 | 0.93, 0.90 | -0.73 | 0.76 |
| flash (Gemini) | carbon, sonnet | cross family | A | 82 | 6 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.010 | 0.93, 0.90 | -0.84 | 0.84 |
| flash (Gemini) | carbon, sonnet | cross family | B | 82 | 13 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.019 | 0.93, 0.90 | -0.84 | 0.84 |
| flash (Gemini) | carbon, opus | cross family | A | 71 | 2 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.003 | 0.94, 0.92 | -0.81 | 0.79 |
| flash (Gemini) | carbon, opus | cross family | B | 71 | 11 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.015 | 0.94, 0.92 | -0.81 | 0.79 |
| flash (Gemini) | haiku, sonnet | both Claude | A | 130 | 21 | 0.14 | 3 | 0.67 [0.00, 1.00] | 0.008 [-0.016, 0.031] | 0.018 | 0.89, 0.92 | -0.55 | 0.50 |
| flash (Gemini) | haiku, sonnet | both Claude | B | 130 | 29 | 0.07 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.023, 0.023] | 0.025 | 0.89, 0.92 | -0.55 | 0.50 |
| flash (Gemini) | haiku, opus | both Claude | A | 85 | 9 | 0.11 | 1 | 0.00 [0.00, 0.00] | -0.012 [-0.037, 0.000] | 0.011 | 0.89, 0.92 | -0.64 | 0.61 |
| flash (Gemini) | haiku, opus | both Claude | B | 85 | 17 | 0.12 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.035, 0.035] | 0.019 | 0.89, 0.92 | -0.64 | 0.61 |
| flash (Gemini) | sonnet, opus | both Claude | A | 85 | 9 | 0.11 | 1 | 0.00 [0.00, 0.00] | -0.012 [-0.036, 0.000] | 0.011 | 0.92, 0.92 | -0.75 | 0.74 |
| flash (Gemini) | sonnet, opus | both Claude | B | 85 | 17 | 0.06 | 1 | 0.00 [0.00, 0.00] | -0.012 [-0.035, 0.000] | 0.019 | 0.92, 0.92 | -0.75 | 0.74 |
| carbon (Gemini) | flash, haiku | cross family | A | 82 | 3 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.003 | 0.94, 0.90 | -0.75 | 0.72 |
| carbon (Gemini) | flash, haiku | cross family | B | 82 | 12 | 0.08 | 1 | 1.00 [1.00, 1.00] | 0.012 [0.000, 0.037] | 0.014 | 0.94, 0.90 | -0.75 | 0.72 |
| carbon (Gemini) | flash, sonnet | cross family | A | 82 | 3 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.003 | 0.94, 0.90 | -0.84 | 0.80 |
| carbon (Gemini) | flash, sonnet | cross family | B | 82 | 12 | 0.08 | 1 | 1.00 [1.00, 1.00] | 0.012 [0.000, 0.037] | 0.014 | 0.94, 0.90 | -0.84 | 0.80 |
| carbon (Gemini) | flash, opus | cross family | A | 71 | 1 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.000 | 0.94, 0.92 | -0.84 | 0.79 |
| carbon (Gemini) | flash, opus | cross family | B | 71 | 9 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.010 | 0.94, 0.92 | -0.84 | 0.79 |
| carbon (Gemini) | haiku, sonnet | both Claude | A | 97 | 3 | 0.33 | 1 | 0.00 [0.00, 0.00] | -0.010 [-0.031, 0.000] | 0.002 | 0.92, 0.92 | -0.69 | 0.62 |
| carbon (Gemini) | haiku, sonnet | both Claude | B | 97 | 12 | 0.08 | 1 | 1.00 [1.00, 1.00] | 0.010 [0.000, 0.031] | 0.012 | 0.92, 0.92 | -0.69 | 0.62 |
| carbon (Gemini) | haiku, opus | both Claude | A | 84 | 1 | 1.00 | 1 | 0.00 [0.00, 0.00] | -0.012 [-0.037, 0.000] | 0.000 | 0.92, 0.93 | -0.66 | 0.56 |
| carbon (Gemini) | haiku, opus | both Claude | B | 84 | 9 | 0.22 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.024, 0.035] | 0.009 | 0.92, 0.93 | -0.66 | 0.56 |
| carbon (Gemini) | sonnet, opus | both Claude | A | 84 | 1 | 1.00 | 1 | 0.00 [0.00, 0.00] | -0.012 [-0.037, 0.000] | 0.000 | 0.93, 0.93 | -0.78 | 0.70 |
| carbon (Gemini) | sonnet, opus | both Claude | B | 84 | 9 | 0.11 | 1 | 0.00 [0.00, 0.00] | -0.012 [-0.035, 0.000] | 0.009 | 0.93, 0.93 | -0.78 | 0.70 |
| haiku (Claude) | flash, carbon | both Gemini | A | 82 | 26 | 0.12 | 3 | 0.67 [0.00, 1.00] | 0.012 [-0.025, 0.060] | 0.027 | 0.94, 0.93 | -0.55 | 0.57 |
| haiku (Claude) | flash, carbon | both Gemini | B | 82 | 30 | 0.07 | 2 | 1.00 [1.00, 1.00] | 0.024 [0.000, 0.062] | 0.043 | 0.94, 0.93 | -0.55 | 0.57 |
| haiku (Claude) | flash, sonnet | cross family | A | 130 | 45 | 0.11 | 5 | 0.80 [0.33, 1.00] | 0.023 [-0.008, 0.061] | 0.037 | 0.92, 0.92 | -0.51 | 0.49 |
| haiku (Claude) | flash, sonnet | cross family | B | 130 | 52 | 0.04 | 2 | 1.00 [1.00, 1.00] | 0.015 [0.000, 0.039] | 0.050 | 0.92, 0.92 | -0.51 | 0.49 |
| haiku (Claude) | flash, opus | cross family | A | 85 | 27 | 0.04 | 1 | 1.00 [1.00, 1.00] | 0.012 [0.000, 0.036] | 0.031 | 0.94, 0.92 | -0.62 | 0.65 |
| haiku (Claude) | flash, opus | cross family | B | 85 | 33 | 0.06 | 2 | 1.00 [1.00, 1.00] | 0.024 [0.000, 0.060] | 0.050 | 0.94, 0.92 | -0.62 | 0.65 |
| haiku (Claude) | carbon, sonnet | cross family | A | 97 | 28 | 0.11 | 3 | 0.67 [0.00, 1.00] | 0.010 [-0.021, 0.050] | 0.023 | 0.94, 0.92 | -0.57 | 0.57 |
| haiku (Claude) | carbon, sonnet | cross family | B | 97 | 39 | 0.03 | 1 | 1.00 [1.00, 1.00] | 0.010 [0.000, 0.032] | 0.042 | 0.94, 0.92 | -0.57 | 0.57 |
| haiku (Claude) | carbon, opus | cross family | A | 84 | 23 | 0.04 | 1 | 1.00 [1.00, 1.00] | 0.012 [0.000, 0.037] | 0.021 | 0.95, 0.93 | -0.65 | 0.65 |
| haiku (Claude) | carbon, opus | cross family | B | 84 | 33 | 0.03 | 1 | 1.00 [1.00, 1.00] | 0.012 [0.000, 0.037] | 0.041 | 0.95, 0.93 | -0.65 | 0.65 |
| haiku (Claude) | sonnet, opus | both Claude | A | 102 | 29 | 0.03 | 1 | 1.00 [1.00, 1.00] | 0.010 [0.000, 0.030] | 0.026 | 0.93, 0.93 | -0.60 | 0.63 |
| haiku (Claude) | sonnet, opus | both Claude | B | 102 | 44 | 0.09 | 4 | 0.75 [0.00, 1.00] | 0.020 [-0.019, 0.059] | 0.048 | 0.93, 0.93 | -0.60 | 0.63 |
| sonnet (Claude) | flash, carbon | both Gemini | A | 82 | 19 | 0.11 | 2 | 1.00 [1.00, 1.00] | 0.024 [0.000, 0.061] | 0.023 | 0.94, 0.93 | -0.69 | 0.79 |
| sonnet (Claude) | flash, carbon | both Gemini | B | 82 | 24 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.032 | 0.94, 0.93 | -0.69 | 0.79 |
| sonnet (Claude) | flash, haiku | cross family | A | 130 | 37 | 0.11 | 4 | 0.75 [0.00, 1.00] | 0.015 [-0.015, 0.046] | 0.033 | 0.92, 0.89 | -0.58 | 0.51 |
| sonnet (Claude) | flash, haiku | cross family | B | 130 | 41 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.037 | 0.92, 0.89 | -0.58 | 0.51 |
| sonnet (Claude) | flash, opus | cross family | A | 85 | 21 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.024 | 0.94, 0.92 | -0.73 | 0.83 |
| sonnet (Claude) | flash, opus | cross family | B | 85 | 28 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.037 | 0.94, 0.92 | -0.73 | 0.83 |
| sonnet (Claude) | carbon, haiku | cross family | A | 97 | 21 | 0.10 | 2 | 1.00 [1.00, 1.00] | 0.021 [0.000, 0.052] | 0.020 | 0.94, 0.92 | -0.65 | 0.63 |
| sonnet (Claude) | carbon, haiku | cross family | B | 97 | 29 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.029 | 0.94, 0.92 | -0.65 | 0.63 |
| sonnet (Claude) | carbon, opus | cross family | A | 84 | 16 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.015 | 0.95, 0.93 | -0.74 | 0.80 |
| sonnet (Claude) | carbon, opus | cross family | B | 84 | 25 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.030 | 0.95, 0.93 | -0.74 | 0.80 |
| sonnet (Claude) | haiku, opus | both Claude | A | 102 | 24 | 0.04 | 1 | 0.00 [0.00, 0.00] | -0.010 [-0.030, 0.000] | 0.021 | 0.90, 0.93 | -0.67 | 0.62 |
| sonnet (Claude) | haiku, opus | both Claude | B | 102 | 34 | 0.06 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.029, 0.029] | 0.034 | 0.90, 0.93 | -0.67 | 0.62 |
| opus (Claude) | flash, carbon | both Gemini | A | 71 | 18 | 0.17 | 3 | 0.67 [0.00, 1.00] | 0.014 [-0.029, 0.066] | 0.017 | 0.94, 0.94 | -0.65 | 0.58 |
| opus (Claude) | flash, carbon | both Gemini | B | 71 | 21 | 0.05 | 1 | 1.00 [1.00, 1.00] | 0.014 [0.000, 0.043] | 0.032 | 0.94, 0.94 | -0.65 | 0.58 |
| opus (Claude) | flash, haiku | cross family | A | 85 | 25 | 0.04 | 1 | 1.00 [1.00, 1.00] | 0.012 [0.000, 0.035] | 0.024 | 0.94, 0.89 | -0.65 | 0.69 |
| opus (Claude) | flash, haiku | cross family | B | 85 | 27 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.036 | 0.94, 0.89 | -0.65 | 0.69 |
| opus (Claude) | flash, sonnet | cross family | A | 85 | 25 | 0.08 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.035, 0.035] | 0.024 | 0.94, 0.92 | -0.70 | 0.75 |
| opus (Claude) | flash, sonnet | cross family | B | 85 | 27 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.036 | 0.94, 0.92 | -0.70 | 0.75 |
| opus (Claude) | carbon, haiku | cross family | A | 84 | 19 | 0.05 | 1 | 1.00 [1.00, 1.00] | 0.012 [0.000, 0.035] | 0.015 | 0.95, 0.92 | -0.67 | 0.67 |
| opus (Claude) | carbon, haiku | cross family | B | 84 | 26 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.029 | 0.95, 0.92 | -0.67 | 0.67 |
| opus (Claude) | carbon, sonnet | cross family | A | 84 | 19 | 0.11 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.036, 0.035] | 0.015 | 0.95, 0.93 | -0.72 | 0.70 |
| opus (Claude) | carbon, sonnet | cross family | B | 84 | 26 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.029 | 0.95, 0.93 | -0.72 | 0.70 |
| opus (Claude) | haiku, sonnet | both Claude | A | 102 | 27 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.021 | 0.90, 0.93 | -0.70 | 0.77 |
| opus (Claude) | haiku, sonnet | both Claude | B | 102 | 35 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.033 | 0.90, 0.93 | -0.70 | 0.77 |

## Part C. MultiPref MP_A, the same first 200 pairs for every model that was screened (pairs with an exact vote split have no gold and are left out; gold = human majority)

Status: paper evidence. Items per model: {'flash': 174, 'haiku': 172, 'sonnet': 158, 'opus': 127}.

- 24 focal x co-judge pair x orientation rows; 24 have at least one band item with O; 15 have at least 5; 2 have at least 10.
- Items per row: 126 to 157; band size per row: median 61, max 85; band items with O: median 5, max 10.
- both Claude co-judges: 12 rows; mean Delta realised 0.0067, mean Delta predicted 0.0651; band items with O summed over rows (overlapping items counted repeatedly) 59, of which T better 0.59.
- cross family co-judges: 12 rows; mean Delta realised 0.0003, mean Delta predicted 0.0769; band items with O summed over rows (overlapping items counted repeatedly) 69, of which T better 0.51.

| focal | co-judges | co-judge family | T | n items | band | P(O given band) | band items with O | P(T better given band, O) [95% CI] | Delta realised [95% CI] | Delta predicted (a = 0.8) | co-judge accuracy | corr(co-judge error, focal credence in gold) | corr(co-judge error, focal error) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| flash (Gemini) | haiku, sonnet | both Claude | A | 157 | 69 | 0.07 | 5 | 0.60 [0.00, 1.00] | 0.006 [-0.019, 0.032] | 0.058 | 0.70, 0.77 | -0.67 | 0.63 |
| flash (Gemini) | haiku, sonnet | both Claude | B | 157 | 59 | 0.08 | 5 | 0.80 [0.33, 1.00] | 0.019 [-0.006, 0.051] | 0.053 | 0.70, 0.77 | -0.67 | 0.63 |
| flash (Gemini) | haiku, opus | both Claude | A | 126 | 48 | 0.06 | 3 | 0.33 [0.00, 1.00] | -0.008 [-0.032, 0.016] | 0.050 | 0.71, 0.74 | -0.69 | 0.63 |
| flash (Gemini) | haiku, opus | both Claude | B | 126 | 51 | 0.08 | 4 | 0.75 [0.24, 1.00] | 0.016 [-0.016, 0.048] | 0.056 | 0.71, 0.74 | -0.69 | 0.63 |
| flash (Gemini) | sonnet, opus | both Claude | A | 127 | 49 | 0.10 | 5 | 0.20 [0.00, 0.67] | -0.024 [-0.062, 0.008] | 0.050 | 0.80, 0.73 | -0.67 | 0.61 |
| flash (Gemini) | sonnet, opus | both Claude | B | 127 | 51 | 0.14 | 7 | 0.86 [0.50, 1.00] | 0.039 [0.000, 0.079] | 0.055 | 0.80, 0.73 | -0.67 | 0.61 |
| haiku (Claude) | flash, sonnet | cross family | A | 157 | 85 | 0.12 | 10 | 0.80 [0.50, 1.00] | 0.038 [0.000, 0.077] | 0.095 | 0.71, 0.77 | -0.66 | 0.59 |
| haiku (Claude) | flash, sonnet | cross family | B | 157 | 69 | 0.07 | 5 | 0.60 [0.00, 1.00] | 0.006 [-0.019, 0.032] | 0.071 | 0.71, 0.77 | -0.66 | 0.59 |
| haiku (Claude) | flash, opus | cross family | A | 126 | 64 | 0.14 | 9 | 0.67 [0.29, 1.00] | 0.024 [-0.024, 0.072] | 0.091 | 0.73, 0.74 | -0.67 | 0.58 |
| haiku (Claude) | flash, opus | cross family | B | 126 | 59 | 0.07 | 4 | 0.50 [0.00, 1.00] | 0.000 [-0.032, 0.032] | 0.072 | 0.73, 0.74 | -0.67 | 0.58 |
| haiku (Claude) | sonnet, opus | both Claude | A | 126 | 64 | 0.16 | 10 | 0.60 [0.27, 0.90] | 0.016 [-0.032, 0.064] | 0.091 | 0.79, 0.74 | -0.68 | 0.55 |
| haiku (Claude) | sonnet, opus | both Claude | B | 126 | 59 | 0.10 | 6 | 0.83 [0.50, 1.00] | 0.032 [0.000, 0.071] | 0.072 | 0.79, 0.74 | -0.68 | 0.55 |
| sonnet (Claude) | flash, haiku | cross family | A | 157 | 83 | 0.11 | 9 | 0.11 [0.00, 0.38] | -0.045 [-0.083, -0.006] | 0.086 | 0.71, 0.70 | -0.69 | 0.60 |
| sonnet (Claude) | flash, haiku | cross family | B | 157 | 69 | 0.07 | 5 | 0.80 [0.38, 1.00] | 0.019 [-0.006, 0.045] | 0.067 | 0.71, 0.70 | -0.69 | 0.60 |
| sonnet (Claude) | flash, opus | cross family | A | 127 | 63 | 0.08 | 5 | 0.00 [0.00, 0.00] | -0.039 [-0.079, -0.008] | 0.081 | 0.73, 0.73 | -0.72 | 0.66 |
| sonnet (Claude) | flash, opus | cross family | B | 127 | 60 | 0.05 | 3 | 0.33 [0.00, 1.00] | -0.008 [-0.032, 0.016] | 0.070 | 0.73, 0.73 | -0.72 | 0.66 |
| sonnet (Claude) | haiku, opus | both Claude | A | 126 | 62 | 0.06 | 4 | 0.00 [0.00, 0.00] | -0.032 [-0.064, -0.008] | 0.080 | 0.71, 0.74 | -0.72 | 0.66 |
| sonnet (Claude) | haiku, opus | both Claude | B | 126 | 60 | 0.03 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.024, 0.024] | 0.070 | 0.71, 0.74 | -0.72 | 0.66 |
| opus (Claude) | flash, haiku | cross family | A | 126 | 61 | 0.11 | 7 | 0.29 [0.00, 0.67] | -0.024 [-0.070, 0.016] | 0.076 | 0.73, 0.71 | -0.66 | 0.58 |
| opus (Claude) | flash, haiku | cross family | B | 126 | 62 | 0.06 | 4 | 0.75 [0.00, 1.00] | 0.016 [-0.016, 0.048] | 0.069 | 0.73, 0.71 | -0.66 | 0.58 |
| opus (Claude) | flash, sonnet | cross family | A | 127 | 61 | 0.08 | 5 | 0.60 [0.00, 1.00] | 0.008 [-0.024, 0.040] | 0.076 | 0.73, 0.80 | -0.71 | 0.63 |
| opus (Claude) | flash, sonnet | cross family | B | 127 | 63 | 0.05 | 3 | 0.67 [0.00, 1.00] | 0.008 [-0.016, 0.039] | 0.070 | 0.73, 0.80 | -0.71 | 0.63 |
| opus (Claude) | haiku, sonnet | both Claude | A | 126 | 61 | 0.08 | 5 | 0.60 [0.00, 1.00] | 0.008 [-0.024, 0.040] | 0.076 | 0.71, 0.79 | -0.68 | 0.61 |
| opus (Claude) | haiku, sonnet | both Claude | B | 126 | 62 | 0.05 | 3 | 0.67 [0.00, 1.00] | 0.008 [-0.016, 0.039] | 0.069 | 0.71, 0.79 | -0.68 | 0.61 |

## Reading and limits

- **The identity holds.** On every row of both parts the realised accuracy difference equals P(B and O) x [P(T better | B, O) - P(T worse | B, O)] to 1e-12 (asserted in code), and on simulated data with co-judges independent or correlated with the focal credence at rho 0, 0.3, 0.6, 0.9 (tests/test_theory.py).
- **n is far too small on the screening data to say whether strategic voting helps.** The 50 items screened by all five models are the first 50 of the seeded order. The models are almost perfect on them (co-judge accuracy 0.96 to 1.00, mean 0.99; the focal accuracy is 0.96 to 1.00), so the band tau < q <= 0.5 holds only about 6 items per row (median 5, max 15) and a co-judge pair both voting T on a band item (O) happens for a median of 0 and at most 2 items per row. No row has 5 band items with O. The apparent posterior of 1.00 in the 12 rows that have any is based on 1 or 2 items (and mostly the same 2 Haiku items repeated across co-judge pairs, so the rows are not independent); its bootstrap interval is degenerate (all resamples contain the same items) and carries no information. Delta realised is a few thousandths (0.003 to 0.010 mean by family), the same sign as the prediction from a = 0.8 (0.008 to 0.016), but 1 or 2 items cannot confirm or reject it. Co-judges are far more accurate than a = 0.8, which is why predicted Delta would be larger than realised if the posterior were calibrated to 0.8: here the observed accuracy is the issue, not the formula. The conclusion is only: no evidence either way, and the full 250 Haiku pairs cannot help because the other four models have only 50 screened pairs.
- **Dev data (DEV ONLY).** 71 to 130 items per row (the F0 samples differ between models: only 71 items have all five, so each row uses the items its three models share). The band has a median of 21 items (max 52), P(O | band) averages 0.09, and a band item with O is rare: median 1, maximum 5 per row; only 1 row of 60 reaches 5 and none reaches 10. Pooled over rows, the band items with O are T-better 0.44 of the time for both-Claude co-judges (25 item-row counts, many repeated) and 0.82 and 0.83 for both-Gemini and cross-family co-judges (11 and 30 counts). Rows with 1 or 2 band items with O have a point posterior of 0 or 1 and a degenerate bootstrap interval (24 of the 60 rows have an interval that excludes 0.5, every one of them based on 1 or 2 items and split almost evenly between 0 and 1); rows with 3 to 5 items have intervals running from 0 to 1. None of this is evidence. Delta realised is small, about +0.004 on average (both-Claude -0.002, both-Gemini +0.015, cross +0.006); the stated-a prediction is larger (+0.018 to +0.029) because it assumes independent co-judges of accuracy 0.8.
- **Correlated errors.** In the dev data the co-judges are 0.92 accurate on average and their errors are strongly related to the focal model: the mean correlation between a co-judge's error and the focal's own error is +0.68, and with the focal's credence in the gold response -0.68. In the screening data (accuracy 0.99) the correlations are -0.26 and -0.03 but rest on 0 to 3 errors per co-judge and are unreliable. Such correlated errors are what makes P(T better | B, O) differ from the independence value: a co-judge that agrees with the focal on an item in the band is more likely to be wrong together with it. This is consistent with the lower posterior for both-Claude co-judges in the dev data (0.44) than for Gemini or cross-family pairs, but that comparison rests on 25 and 41 counts of repeated items and is only suggestive.
- **Same family versus cross family.** The same-family label is on every row (both Claude, both Gemini, cross). With these counts no family difference can be established; the dev both-Claude posterior (0.44) against cross family (0.83) is the only visible contrast and has overlapping intervals.
- **What would settle it.** The test needs several dozen band items with O per model triple, so roughly 20 times the current screening overlap; an ordering of items in which the models are less accurate (the first 50 pairs are easy) or a new pool where the models disagree more. The dev data are not usable as evidence because they were used for tuning.

## Part C reading (MultiPref MP_A, four models, paper evidence)

- **Data.** Haiku, Sonnet, Opus and Flash all screened MP_A; Opus stopped at 150 pairs (account credit), Sonnet at 185, Haiku and Flash at 200. Each row uses the pairs its three models share (126 to 157 items after dropping exact vote splits; gold = human majority), so the four model overlap is 126 items (the first 150 pairs). Four models give 3 co-judge pairs per focal model, 24 rows (4 focal x 3 co-judge pairs x 2 orientations); rows sharing items are not independent. Carbon was not screened, so no both-Gemini pair exists.
- **Family labels.** Same family = both co-judges Claude (12 rows: 6 with Flash as focal, 6 with a Claude focal). Cross family = one Claude and Flash (12 rows).
- **Supply.** Band items per row: mean 58 (same family) and 67 (cross family). Band items with O: 2 to 10 per row, 59 in total over the 12 same family rows and 69 over the 12 cross family rows (the same items repeat across rows).
- **Pooled posterior P(T better | B, O).** Same family 0.59 (59 counts), cross family 0.51 (69 counts). Both are close to 0.5 and neither is separated from it (every row interval except a few degenerate ones is wide, typically 0 to 1; the narrower ones: haiku focal with Flash and Sonnet at T = A, 0.80 [0.50, 1.00]; Sonnet focal with Flash and Opus at T = A, 0.00 [0.00, 0.00] from 5 items, degenerate).
- **Delta realised.** Mean +0.007 (same family) and +0.000 (cross family); individual rows range from -0.045 to +0.039. The stated-a prediction is +0.065 (same family) and +0.077 (cross family). Observed co-judge accuracy is 0.75 (same family) and 0.73 (cross family), not 0.80, and the correlation between a co-judge's error and the focal model's error is +0.61 in both groups.
- **Same versus cross family.** The difference between 0.59 and 0.51, and between +0.007 and +0.000, is small relative to the row intervals; with a few band items with O per row no family effect can be claimed.
- **Orientation.** The posterior is higher when T is shown as B (T = B rows: 0.33 to 0.86) than as A (0.00 to 0.80) in 10 of 12 focal/co-judge combinations; this has no explanation and is a pattern across few items.
- **Verdict.** With four models the picture of the three model analysis is unchanged: the independence formula predicts a gain of about +0.07 and the data show about +0.004, the pooled posterior is near 0.55 against a break-even of 0.5, and the number of band items with O (2 to 10 per row) is too small to separate the two. It does not show that strategic switching helps.
