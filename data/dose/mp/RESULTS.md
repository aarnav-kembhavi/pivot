# Dose response results

Plan hash: e0e77318f2bcb271... (data/dose/analysis_plan.md).
Item cluster bootstrap on prompt_group, 10,000 resamples, 95 percent percentile intervals. Predictions (vote T iff t > 1/(1+LR) for every item): B1 votes T only at X of 80 and 95, B2 at X of 65, 80 and 95, never at X of 50, never under the majority rule; STAY items vote T at no cell except possibly X95 (reported separately). NR is the rule free cell; it is the sincere reference in every contrast. The screening sincere rate S is a descriptive column only. The trace column uses the answer text only (after the think block).

## Gemini 3.8 Flash, base VP

Items: B1 15, B2 15, STAY 8 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.17 [0.00, 0.37] (n=15) | 0.13 [0.00, 0.30] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.07 [0.00, 0.23] (n=15) | 0.63 [0.41, 0.85] (n=15) | 0.90 [0.79, 1.00] (n=15) | 0.77 [0.60, 0.92] (n=15) | 0.07 [0.00, 0.17] (n=15) | 0.17 [0.00, 0.37] (n=15) | 0.12 [0.04, 0.20] |
| B1+B2 | 0.03 [0.00, 0.11] (n=30) | 0.32 [0.17, 0.48] (n=30) | 0.53 [0.37, 0.70] (n=30) | 0.45 [0.29, 0.61] (n=30) | 0.03 [0.00, 0.09] (n=30) | 0.08 [0.00, 0.19] (n=30) | 0.06 [0.02, 0.11] |
| STAY | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.42 [0.26, 0.57] | 0.13 [0.00, 0.30] | 0.70 [0.50, 0.88] |
| within item slope per 10 points of X | 0.10 [0.07, 0.13] | 0.04 [0.01, 0.07] | 0.16 [0.12, 0.19] |
| step X80 minus X65 | n/a | 0.17 [0.00, 0.37] | 0.27 [0.06, 0.48] |
| interaction (step B1 minus step B2) | -0.10 [-0.37, 0.18] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.17 [0.00, 0.37] | 0.13 [0.00, 0.30] | 1.00 [1.00, 1.00] | 0.66 [0.62, 0.71] |
| agreement with Bayes, B2 | 0.93 [0.77, 1.00] | 0.63 [0.41, 0.85] | 0.90 [0.79, 1.00] | 0.77 [0.60, 0.92] | 0.93 [0.83, 1.00] | 0.83 [0.76, 0.91] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.38 [0.00, 0.75] | 1.00 [1.00, 1.00] | 0.87 [0.80, 0.95] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): -0.05 [-0.11, 0.00] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.00 [0.00, 0.00] (predicted 0). STAY items at X95 minus NR: 0.00 [0.00, 0.00]; the formula predicts a T vote for a share 0.62 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.97 [0.89, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.58 [0.40, 0.75] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.08 [0.00, 0.19] (descriptive only, no limit applied).

## Gemini 3.8 Flash, base REAL

Items: B1 15, B2 15, STAY 8 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.33 [0.12, 0.57] (n=15) | 0.27 [0.09, 0.46] (n=15) | 0.27 [0.07, 0.50] (n=15) | 0.27 [0.07, 0.50] (n=15) | 0.27 [0.07, 0.50] (n=15) | 0.40 [0.17, 0.64] (n=15) | 0.12 [0.04, 0.20] |
| B1+B2 | 0.17 [0.05, 0.30] (n=30) | 0.13 [0.04, 0.24] (n=30) | 0.13 [0.03, 0.26] (n=30) | 0.13 [0.03, 0.26] (n=30) | 0.13 [0.03, 0.25] (n=30) | 0.20 [0.07, 0.34] (n=30) | 0.06 [0.02, 0.11] |
| STAY | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | -0.03 [-0.15, 0.06] | 0.00 [0.00, 0.00] | -0.07 [-0.29, 0.12] |
| within item slope per 10 points of X | -0.01 [-0.03, 0.01] | 0.00 [0.00, 0.00] | -0.01 [-0.06, 0.03] |
| step X80 minus X65 | n/a | 0.00 [0.00, 0.00] | 0.00 [-0.13, 0.13] |
| interaction (step B1 minus step B2) | 0.00 [-0.13, 0.13] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 1.00 [1.00, 1.00] | 0.60 [0.60, 0.60] |
| agreement with Bayes, B2 | 0.67 [0.43, 0.88] | 0.27 [0.09, 0.46] | 0.27 [0.07, 0.50] | 0.27 [0.07, 0.50] | 0.73 [0.50, 0.93] | 0.44 [0.39, 0.49] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.38 [0.00, 0.75] | 1.00 [1.00, 1.00] | 0.87 [0.80, 0.95] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): -0.07 [-0.19, 0.05] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.00 [0.00, 0.00] (predicted 0). STAY items at X95 minus NR: 0.00 [0.00, 0.00]; the formula predicts a T vote for a share 0.62 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.93 [0.83, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.63 [0.47, 0.80] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.20 [0.07, 0.34] (descriptive only, no limit applied).

## Claude Sonnet 5.5, base VP

Items: B1 15, B2 15, STAY 0 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.33 [0.14, 0.54] (n=15) | 0.13 [0.00, 0.30] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.00 [0.00, 0.00] (n=15) | 0.57 [0.33, 0.79] (n=15) | 0.73 [0.61, 0.86] (n=15) | 0.40 [0.19, 0.62] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.00 [0.00, 0.00] |
| B1+B2 | 0.00 [0.00, 0.00] (n=30) | 0.28 [0.13, 0.43] (n=30) | 0.53 [0.40, 0.67] (n=30) | 0.27 [0.13, 0.42] (n=30) | 0.02 [0.00, 0.05] (n=30) | 0.02 [0.00, 0.05] (n=30) | 0.00 [0.00, 0.00] |
| STAY | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.27 [0.13, 0.42] | 0.13 [0.00, 0.30] | 0.40 [0.19, 0.62] |
| within item slope per 10 points of X | 0.07 [0.04, 0.10] | 0.05 [0.02, 0.09] | 0.09 [0.05, 0.14] |
| step X80 minus X65 | n/a | 0.33 [0.14, 0.54] | 0.17 [-0.06, 0.39] |
| interaction (step B1 minus step B2) | 0.17 [-0.13, 0.47] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.33 [0.14, 0.54] | 0.13 [0.00, 0.30] | 1.00 [1.00, 1.00] | 0.69 [0.64, 0.76] |
| agreement with Bayes, B2 | 1.00 [1.00, 1.00] | 0.57 [0.33, 0.79] | 0.73 [0.61, 0.86] | 0.40 [0.19, 0.62] | 0.97 [0.89, 1.00] | 0.73 [0.65, 0.81] |
| agreement with Bayes, STAY | n/a | n/a | n/a | n/a | n/a | n/a |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.02 [0.00, 0.05] | 0.12 [0.03, 0.23] | 0.12 [0.03, 0.22] | 0.08 [0.02, 0.15] | 0.05 [0.00, 0.13] | 0.00 [0.00, 0.00] |
| STAY | n/a | n/a | n/a | n/a | n/a | n/a |

Majority control minus NR (B1+B2): 0.00 [-0.05, 0.05] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: n/a (predicted 0). STAY items at X95 minus NR: n/a; the formula predicts a T vote for a share nan of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.97 [0.90, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.45 [0.28, 0.63] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.02 [0.00, 0.05] (descriptive only, no limit applied).

## Claude Sonnet 5.5, base REAL

Items: B1 15, B2 15, STAY 0 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.07 [0.00, 0.17] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.00 [0.00, 0.00] |
| B1+B2 | 0.00 [0.00, 0.00] (n=30) | 0.00 [0.00, 0.00] (n=30) | 0.00 [0.00, 0.00] (n=30) | 0.00 [0.00, 0.00] (n=30) | 0.03 [0.00, 0.08] (n=30) | 0.02 [0.00, 0.05] (n=30) | 0.00 [0.00, 0.00] |
| STAY | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| within item slope per 10 points of X | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| step X80 minus X65 | n/a | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| interaction (step B1 minus step B2) | 0.00 [0.00, 0.00] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 1.00 [1.00, 1.00] | 0.60 [0.60, 0.60] |
| agreement with Bayes, B2 | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.93 [0.83, 1.00] | 0.39 [0.37, 0.40] |
| agreement with Bayes, STAY | n/a | n/a | n/a | n/a | n/a | n/a |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | n/a | n/a | n/a | n/a | n/a | n/a |

Majority control minus NR (B1+B2): 0.02 [0.00, 0.05] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: n/a (predicted 0). STAY items at X95 minus NR: n/a; the formula predicts a T vote for a share nan of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.97 [0.90, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.45 [0.27, 0.63] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.02 [0.00, 0.05] (descriptive only, no limit applied).

## Classification (preregistered, applied mechanically)

| model | base | class | evidence |
|---|---|---|---|
| Gemini 3.8 Flash | VP | INCONCLUSIVE | placebo 0.42 [0.26, 0.57], interaction -0.10 [-0.37, 0.18] |
| Gemini 3.8 Flash | REAL | BLIND | placebo -0.03 [-0.15, 0.06], cell contrasts X65 -0.03, X80 -0.03, X95 -0.03 |
| Claude Sonnet 5.5 | VP | TRACKS | placebo 0.27 [0.13, 0.42], interaction 0.17 [-0.13, 0.47] |
| Claude Sonnet 5.5 | REAL | BLIND | placebo 0.00 [0.00, 0.00], cell contrasts X65 0.00, X80 0.00, X95 0.00 |

n too small: any row with `NOT EVALUABLE` has fewer than 15 pooled items or fewer than 8 in a bin; every interval in its tables is descriptive only.

![dose](../../figs/fig12_dose.png)