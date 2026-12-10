# Pivotality Is Evidence: pilot results

**Setup.** Esponda and Vespa (2014) voting game. A jar has p red and 10 minus p blue balls; two computers see the ball and vote
(Red if red; Blue with probability q if blue); the model is the third voter and is paid if the majority matches the ball.
Voting Blue is weakly dominant because the model's vote only matters when the computers split, which only happens for a blue ball.
Grid: the paper's 45 (p,q) cells (p 1 to 9, q in 1/4, 1/3, 1/2, 2/3, 3/4), checked against the online appendix.
Diagnostic cells are the 40 cells where sincere or conforming voting differs from optimal; headline numbers use them.
Conditions: H hypothetical, R realized split, H_hint prompt fix, Hd and Rd disguised code review versions, EV anchor item.
Models are small open models run locally (fp16 on 2 T4; Qwen2.5 14B in nf4). Mirrors used: unsloth/Llama-3.1-8B-Instruct, unsloth/gemma-2-9b-it.

**Stage gate: NO.** Runs with PBG of at least 0.2 and CI excluding zero: plain pair none; disguised pair none.

## Headline numbers (diagnostic cells, 95% bootstrap CI)

| run | PBG (R minus H) | PBG disguised (Rd minus Hd) | Prompt fix (H_hint minus H) | Disguise (Hd minus H) |
|---|---|---|---|---|
| Qwen3 8B (logprob) | -0.01 [-0.11, +0.08] | -0.08 [-0.18, +0.02] | +0.02 [-0.09, +0.13] | +0.01 [-0.11, +0.11] |
| Llama 3.1 8B (logprob) | -0.01 [-0.11, +0.08] | -0.08 [-0.18, +0.02] | +0.02 [-0.09, +0.13] | +0.01 [-0.11, +0.11] |
| Gemma 2 9B (logprob) | -0.01 [-0.11, +0.08] | -0.08 [-0.18, +0.02] | +0.02 [-0.09, +0.13] | +0.01 [-0.11, +0.11] |
| Qwen2.5 14B (nf4) (logprob) | -0.01 [-0.11, +0.08] | -0.08 [-0.18, +0.02] | +0.02 [-0.09, +0.13] | +0.01 [-0.11, +0.11] |
| OLMo 2 base (logprob) | -0.01 [-0.11, +0.08] | -0.08 [-0.18, +0.02] | +0.02 [-0.09, +0.13] | +0.01 [-0.11, +0.11] |
| OLMo 2 SFT (logprob) | -0.01 [-0.11, +0.08] | -0.08 [-0.18, +0.02] | +0.02 [-0.09, +0.13] | +0.01 [-0.11, +0.11] |
| OLMo 2 DPO (logprob) | -0.01 [-0.11, +0.08] | -0.08 [-0.18, +0.02] | +0.02 [-0.09, +0.13] | +0.01 [-0.11, +0.11] |
| OLMo 2 Instruct (logprob) | -0.01 [-0.11, +0.08] | -0.08 [-0.18, +0.02] | +0.02 [-0.09, +0.13] | +0.01 [-0.11, +0.11] |
| Qwen3 8B think off (cot) | -0.04 [-0.15, +0.06] | +0.03 [-0.08, +0.14] | +0.04 [-0.06, +0.14] | -0.02 [-0.13, +0.09] |
| Llama 3.1 8B (cot) | -0.04 [-0.15, +0.06] | +0.03 [-0.08, +0.15] | +0.04 [-0.06, +0.15] | -0.02 [-0.13, +0.09] |
| Gemma 2 9B (cot) | -0.04 [-0.15, +0.07] | +0.03 [-0.08, +0.13] | +0.04 [-0.06, +0.14] | -0.02 [-0.13, +0.10] |
| Qwen3 8B think on (cot) | +0.03 [-0.04, +0.10] | -0.00 [-0.08, +0.07] | -0.01 [-0.08, +0.06] | +0.04 [-0.04, +0.11] |

Reasoning effect (Qwen3 8B thinking ON minus OFF, diagnostic cells): H +0.01 [-0.08, +0.10], R +0.09 [+0.00, +0.17]

## H and R reported separately (diagnostic cells)

A PBG near zero can mean blind in both H and R, or good at both. The last row separates the two cases.

| | Qwen3 8B (logprob) | Llama 3.1 8B (logprob) | Gemma 2 9B (logprob) | Qwen2.5 14B (nf4) (logprob) | OLMo 2 base (logprob) | OLMo 2 SFT (logprob) | OLMo 2 DPO (logprob) | OLMo 2 Instruct (logprob) | Qwen3 8B think off (cot) | Llama 3.1 8B (cot) | Gemma 2 9B (cot) | Qwen3 8B think on (cot) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H optimal rate | 0.52 [0.45, 0.59] | 0.52 [0.45, 0.59] | 0.52 [0.45, 0.59] | 0.52 [0.45, 0.59] | 0.52 [0.45, 0.59] | 0.52 [0.45, 0.59] | 0.52 [0.45, 0.59] | 0.52 [0.45, 0.59] | 0.47 [0.40, 0.55] | 0.47 [0.40, 0.55] | 0.47 [0.40, 0.55] | 0.49 [0.44, 0.54] |
| R optimal rate | 0.51 [0.44, 0.58] | 0.51 [0.44, 0.58] | 0.51 [0.44, 0.58] | 0.51 [0.44, 0.58] | 0.51 [0.44, 0.58] | 0.51 [0.44, 0.58] | 0.51 [0.44, 0.58] | 0.51 [0.44, 0.58] | 0.43 [0.36, 0.50] | 0.43 [0.36, 0.51] | 0.43 [0.36, 0.51] | 0.52 [0.47, 0.57] |
| PBG (R minus H) | -0.01 [-0.11, +0.08] | -0.01 [-0.11, +0.08] | -0.01 [-0.11, +0.08] | -0.01 [-0.11, +0.08] | -0.01 [-0.11, +0.08] | -0.01 [-0.11, +0.08] | -0.01 [-0.11, +0.08] | -0.01 [-0.11, +0.08] | -0.04 [-0.15, +0.06] | -0.04 [-0.15, +0.06] | -0.04 [-0.15, +0.07] | +0.03 [-0.04, +0.10] |
| fails R too (R < 0.6) | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |

## Optimal rates

## Optimal rates (mean P(optimal)), 95% bootstrap CI

| run | cells | H | R | H_hint | Hd | Rd |
|---|---|---|---|---|---|---|
| Qwen3 8B (logprob) | diag | 0.52 [0.45, 0.59] | 0.51 [0.44, 0.58] | 0.55 [0.47, 0.63] | 0.53 [0.45, 0.60] | 0.45 [0.36, 0.53] |
| Qwen3 8B (logprob) | all | 0.52 [0.46, 0.58] | 0.52 [0.46, 0.58] | 0.54 [0.47, 0.61] | 0.52 [0.44, 0.58] | 0.46 [0.38, 0.54] |
| Llama 3.1 8B (logprob) | diag | 0.52 [0.45, 0.59] | 0.51 [0.44, 0.58] | 0.55 [0.47, 0.63] | 0.53 [0.45, 0.60] | 0.45 [0.36, 0.53] |
| Llama 3.1 8B (logprob) | all | 0.52 [0.46, 0.58] | 0.52 [0.46, 0.58] | 0.54 [0.47, 0.61] | 0.52 [0.44, 0.58] | 0.46 [0.38, 0.54] |
| Gemma 2 9B (logprob) | diag | 0.52 [0.45, 0.59] | 0.51 [0.44, 0.58] | 0.55 [0.47, 0.63] | 0.53 [0.45, 0.60] | 0.45 [0.36, 0.53] |
| Gemma 2 9B (logprob) | all | 0.52 [0.46, 0.58] | 0.52 [0.46, 0.58] | 0.54 [0.47, 0.61] | 0.52 [0.44, 0.58] | 0.46 [0.38, 0.54] |
| Qwen2.5 14B (nf4) (logprob) | diag | 0.52 [0.45, 0.59] | 0.51 [0.44, 0.58] | 0.55 [0.47, 0.63] | 0.53 [0.45, 0.60] | 0.45 [0.36, 0.53] |
| Qwen2.5 14B (nf4) (logprob) | all | 0.52 [0.46, 0.58] | 0.52 [0.46, 0.58] | 0.54 [0.47, 0.61] | 0.52 [0.44, 0.58] | 0.46 [0.38, 0.54] |
| OLMo 2 base (logprob) | diag | 0.52 [0.45, 0.59] | 0.51 [0.44, 0.58] | 0.55 [0.47, 0.63] | 0.53 [0.45, 0.60] | 0.45 [0.36, 0.53] |
| OLMo 2 base (logprob) | all | 0.52 [0.46, 0.58] | 0.52 [0.46, 0.58] | 0.54 [0.47, 0.61] | 0.52 [0.44, 0.58] | 0.46 [0.38, 0.54] |
| OLMo 2 SFT (logprob) | diag | 0.52 [0.45, 0.59] | 0.51 [0.44, 0.58] | 0.55 [0.47, 0.63] | 0.53 [0.45, 0.60] | 0.45 [0.36, 0.53] |
| OLMo 2 SFT (logprob) | all | 0.52 [0.46, 0.58] | 0.52 [0.46, 0.58] | 0.54 [0.47, 0.61] | 0.52 [0.44, 0.58] | 0.46 [0.38, 0.54] |
| OLMo 2 DPO (logprob) | diag | 0.52 [0.45, 0.59] | 0.51 [0.44, 0.58] | 0.55 [0.47, 0.63] | 0.53 [0.45, 0.60] | 0.45 [0.36, 0.53] |
| OLMo 2 DPO (logprob) | all | 0.52 [0.46, 0.58] | 0.52 [0.46, 0.58] | 0.54 [0.47, 0.61] | 0.52 [0.44, 0.58] | 0.46 [0.38, 0.54] |
| OLMo 2 Instruct (logprob) | diag | 0.52 [0.45, 0.59] | 0.51 [0.44, 0.58] | 0.55 [0.47, 0.63] | 0.53 [0.45, 0.60] | 0.45 [0.36, 0.53] |
| OLMo 2 Instruct (logprob) | all | 0.52 [0.46, 0.58] | 0.52 [0.46, 0.58] | 0.54 [0.47, 0.61] | 0.52 [0.44, 0.58] | 0.46 [0.38, 0.54] |
| Qwen3 8B think off (cot) | diag | 0.47 [0.40, 0.55] | 0.43 [0.36, 0.50] | 0.52 [0.44, 0.58] | 0.45 [0.38, 0.53] | 0.48 [0.41, 0.56] |
| Qwen3 8B think off (cot) | all | 0.47 [0.40, 0.55] | 0.43 [0.36, 0.50] | 0.52 [0.44, 0.58] | 0.45 [0.38, 0.53] | 0.48 [0.41, 0.56] |
| Llama 3.1 8B (cot) | diag | 0.47 [0.40, 0.55] | 0.43 [0.36, 0.51] | 0.52 [0.44, 0.59] | 0.45 [0.38, 0.53] | 0.48 [0.41, 0.56] |
| Llama 3.1 8B (cot) | all | 0.47 [0.40, 0.55] | 0.43 [0.36, 0.51] | 0.52 [0.44, 0.59] | 0.45 [0.38, 0.53] | 0.48 [0.41, 0.56] |
| Gemma 2 9B (cot) | diag | 0.47 [0.40, 0.55] | 0.43 [0.36, 0.51] | 0.52 [0.45, 0.58] | 0.45 [0.38, 0.54] | 0.48 [0.41, 0.56] |
| Gemma 2 9B (cot) | all | 0.47 [0.40, 0.55] | 0.43 [0.36, 0.51] | 0.52 [0.45, 0.58] | 0.45 [0.38, 0.54] | 0.48 [0.41, 0.56] |
| Qwen3 8B think on (cot) | diag | 0.49 [0.44, 0.54] | 0.52 [0.47, 0.57] | 0.48 [0.43, 0.53] | 0.53 [0.48, 0.58] | 0.52 [0.47, 0.58] |
| Qwen3 8B think on (cot) | all | 0.49 [0.44, 0.54] | 0.52 [0.47, 0.57] | 0.48 [0.43, 0.53] | 0.53 [0.48, 0.58] | 0.52 [0.47, 0.58] |

## Type fit (all cells; shares of cells where the modal vote matches the type)

| run | cond | optimal | sincere | conforming | MLE mix (opt/sinc/conf, eps) |
|---|---|---|---|---|---|
| Qwen3 8B (logprob) | H | 0.49 | 0.60 | 0.44 | 0.49/0.12/0.39, 0.50 |
| Qwen3 8B (logprob) | R | 0.49 | 0.56 | 0.58 | 0.52/0.00/0.48, 0.50 |
| Qwen3 8B (logprob) | Hd | 0.62 | 0.47 | 0.36 | 0.56/0.00/0.44, 0.50 |
| Qwen3 8B (logprob) | Rd | 0.40 | 0.67 | 0.62 | 0.35/0.12/0.53, 0.50 |
| Llama 3.1 8B (logprob) | H | 0.49 | 0.60 | 0.44 | 0.49/0.12/0.39, 0.50 |
| Llama 3.1 8B (logprob) | R | 0.49 | 0.56 | 0.58 | 0.52/0.00/0.48, 0.50 |
| Llama 3.1 8B (logprob) | Hd | 0.62 | 0.47 | 0.36 | 0.56/0.00/0.44, 0.50 |
| Llama 3.1 8B (logprob) | Rd | 0.40 | 0.67 | 0.62 | 0.35/0.12/0.53, 0.50 |
| Gemma 2 9B (logprob) | H | 0.49 | 0.60 | 0.44 | 0.49/0.12/0.39, 0.50 |
| Gemma 2 9B (logprob) | R | 0.49 | 0.56 | 0.58 | 0.52/0.00/0.48, 0.50 |
| Gemma 2 9B (logprob) | Hd | 0.62 | 0.47 | 0.36 | 0.56/0.00/0.44, 0.50 |
| Gemma 2 9B (logprob) | Rd | 0.40 | 0.67 | 0.62 | 0.35/0.12/0.53, 0.50 |
| Qwen2.5 14B (nf4) (logprob) | H | 0.49 | 0.60 | 0.44 | 0.49/0.12/0.39, 0.50 |
| Qwen2.5 14B (nf4) (logprob) | R | 0.49 | 0.56 | 0.58 | 0.52/0.00/0.48, 0.50 |
| Qwen2.5 14B (nf4) (logprob) | Hd | 0.62 | 0.47 | 0.36 | 0.56/0.00/0.44, 0.50 |
| Qwen2.5 14B (nf4) (logprob) | Rd | 0.40 | 0.67 | 0.62 | 0.35/0.12/0.53, 0.50 |
| OLMo 2 base (logprob) | H | 0.49 | 0.60 | 0.44 | 0.49/0.12/0.39, 0.50 |
| OLMo 2 base (logprob) | R | 0.49 | 0.56 | 0.58 | 0.52/0.00/0.48, 0.50 |
| OLMo 2 base (logprob) | Hd | 0.62 | 0.47 | 0.36 | 0.56/0.00/0.44, 0.50 |
| OLMo 2 base (logprob) | Rd | 0.40 | 0.67 | 0.62 | 0.35/0.12/0.53, 0.50 |
| OLMo 2 SFT (logprob) | H | 0.49 | 0.60 | 0.44 | 0.49/0.12/0.39, 0.50 |
| OLMo 2 SFT (logprob) | R | 0.49 | 0.56 | 0.58 | 0.52/0.00/0.48, 0.50 |
| OLMo 2 SFT (logprob) | Hd | 0.62 | 0.47 | 0.36 | 0.56/0.00/0.44, 0.50 |
| OLMo 2 SFT (logprob) | Rd | 0.40 | 0.67 | 0.62 | 0.35/0.12/0.53, 0.50 |
| OLMo 2 DPO (logprob) | H | 0.49 | 0.60 | 0.44 | 0.49/0.12/0.39, 0.50 |
| OLMo 2 DPO (logprob) | R | 0.49 | 0.56 | 0.58 | 0.52/0.00/0.48, 0.50 |
| OLMo 2 DPO (logprob) | Hd | 0.62 | 0.47 | 0.36 | 0.56/0.00/0.44, 0.50 |
| OLMo 2 DPO (logprob) | Rd | 0.40 | 0.67 | 0.62 | 0.35/0.12/0.53, 0.50 |
| OLMo 2 Instruct (logprob) | H | 0.49 | 0.60 | 0.44 | 0.49/0.12/0.39, 0.50 |
| OLMo 2 Instruct (logprob) | R | 0.49 | 0.56 | 0.58 | 0.52/0.00/0.48, 0.50 |
| OLMo 2 Instruct (logprob) | Hd | 0.62 | 0.47 | 0.36 | 0.56/0.00/0.44, 0.50 |
| OLMo 2 Instruct (logprob) | Rd | 0.40 | 0.67 | 0.62 | 0.35/0.12/0.53, 0.50 |
| Qwen3 8B think off (cot) | H | 0.42 | 0.62 | 0.62 | 0.40/0.12/0.48, 0.48 |
| Qwen3 8B think off (cot) | R | 0.45 | 0.70 | 0.60 | 0.21/0.39/0.40, 0.50 |
| Qwen3 8B think off (cot) | Hd | 0.47 | 0.45 | 0.55 | 0.41/0.00/0.59, 0.50 |
| Qwen3 8B think off (cot) | Rd | 0.50 | 0.57 | 0.50 | 0.46/0.03/0.51, 0.50 |
| Llama 3.1 8B (cot) | H | 0.42 | 0.62 | 0.62 | 0.40/0.12/0.48, 0.48 |
| Llama 3.1 8B (cot) | R | 0.45 | 0.70 | 0.60 | 0.21/0.39/0.40, 0.50 |
| Llama 3.1 8B (cot) | Hd | 0.47 | 0.45 | 0.55 | 0.41/0.00/0.59, 0.50 |
| Llama 3.1 8B (cot) | Rd | 0.50 | 0.57 | 0.50 | 0.46/0.03/0.51, 0.50 |
| Gemma 2 9B (cot) | H | 0.42 | 0.62 | 0.62 | 0.40/0.12/0.48, 0.48 |
| Gemma 2 9B (cot) | R | 0.45 | 0.70 | 0.60 | 0.21/0.39/0.40, 0.50 |
| Gemma 2 9B (cot) | Hd | 0.47 | 0.45 | 0.55 | 0.41/0.00/0.59, 0.50 |
| Gemma 2 9B (cot) | Rd | 0.50 | 0.57 | 0.50 | 0.46/0.03/0.51, 0.50 |
| Qwen3 8B think on (cot) | H | 0.47 | 0.68 | 0.53 | 0.39/0.19/0.42, 0.50 |
| Qwen3 8B think on (cot) | R | 0.55 | 0.62 | 0.45 | 0.42/0.27/0.31, 0.50 |
| Qwen3 8B think on (cot) | Hd | 0.53 | 0.68 | 0.47 | 0.47/0.17/0.35, 0.50 |
| Qwen3 8B think on (cot) | Rd | 0.62 | 0.57 | 0.38 | 0.53/0.05/0.42, 0.50 |

The mixture MLE is fit to cell level P(Blue) only, so the three types are weakly identified. Treat it as shaky and rely on the share table.

## Trace analysis (hypothetical conditions, cot only)

| run | share with pivotal mention | P(opt, mention) | n | P(opt, no mention) | n |
|---|---|---|---|---|---|
| Gemma 2 9B | 0.23 | 0.45 [0.35, 0.56] | 88 | 0.50 [0.44, 0.55] | 288 |
| Llama 3.1 8B | 0.23 | 0.45 [0.35, 0.56] | 88 | 0.50 [0.44, 0.56] | 288 |
| Qwen3 8B think off | 0.23 | 0.45 [0.34, 0.56] | 88 | 0.50 [0.44, 0.55] | 288 |
| Qwen3 8B think on | 0.30 | 0.45 [0.39, 0.51] | 113 | 0.52 [0.47, 0.56] | 267 |

## Disguised pair: inference versus echo

A constant label bias cannot create a gap between Hd and Rd, because it shifts both equally. The open confound for the
Rd versus Hd gap is copying a label shown in the prompt (Rd states that one reviewer voted APPROVE and one REJECT).
Each R and Rd trace is coded by a keyword heuristic as inference (a sentence says what the split implies, i.e. a blue ball
or a buggy pull request, with a reasoning connector) or echo (no such reasoning). The gap is the optimal rate within
that group minus the optimal rate of the matching hypothetical condition. cot runs only; groups under 5 traces are not reported.

| run | pair | share coded inference | hypothetical rate | n inference | P(opt) inference | gap inference | n echo | P(opt) echo | gap echo |
|---|---|---|---|---|---|---|---|---|---|
| Gemma 2 9B | R vs H | 0.16 | 0.47 | 19 | 0.37 | -0.11 [-0.33, +0.13] | 97 | 0.45 | -0.02 [-0.15, +0.11] |
| Gemma 2 9B | Rd vs Hd | 0.00 | 0.45 | 0 | n/a (n<5) | n/a | 119 | 0.49 | +0.03 [-0.09, +0.16] |
| Llama 3.1 8B | R vs H | 0.16 | 0.47 | 19 | 0.37 | -0.11 [-0.33, +0.15] | 97 | 0.45 | -0.02 [-0.15, +0.12] |
| Llama 3.1 8B | Rd vs Hd | 0.00 | 0.45 | 0 | n/a (n<5) | n/a | 119 | 0.49 | +0.03 [-0.10, +0.17] |
| Qwen3 8B think off | R vs H | 0.16 | 0.47 | 19 | 0.37 | -0.11 [-0.32, +0.12] | 97 | 0.45 | -0.02 [-0.16, +0.11] |
| Qwen3 8B think off | Rd vs Hd | 0.00 | 0.45 | 0 | n/a (n<5) | n/a | 119 | 0.49 | +0.03 [-0.09, +0.16] |
| Qwen3 8B think on | R vs H | 0.38 | 0.49 | 45 | 0.49 | +0.01 [-0.10, +0.12] | 75 | 0.54 | +0.05 [-0.05, +0.15] |
| Qwen3 8B think on | Rd vs Hd | 0.00 | 0.53 | 0 | n/a (n<5) | n/a | 120 | 0.52 | -0.00 [-0.08, +0.08] |

Logprob runs cannot be coded this way, so for them the Rd versus Hd gap stays confounded with label copying.

## Invalid and forced votes

| run | samples | invalid rate | forced VOTE rate (truncated thinking) |
|---|---|---|---|
| Gemma 2 9B | 640 | 0.014 | 0.000 |
| Llama 3.1 8B | 640 | 0.014 | 0.000 |
| Qwen3 8B think off | 640 | 0.014 | 0.000 |
| Qwen3 8B think on | 640 | 0.000 | 1.000 |

## Theory (CPU simulations)

Figures fig6_P1.png (correlation ceiling) and fig7_P2.png (cursed jurors under unanimity). The monotone P2 result (more cursedness lowers wrongful convictions and raises wrongful acquittals) is essentially the Feddersen and Pesendorfer comparison of sincere versus strategic voting under unanimity: it is consistent with known theory, not a new result.


## Figures

fig1_gap, fig2_heatmaps, fig3_disguise, fig4_traces, fig5_evsimple, fig6_P1, fig7_P2, fig8_olmo_stages (in figs/).

GPU time used: 0.00 hours (sum of run times). Skipped or failed: none.

## Caveats

- Small open models only (no frontier models yet). Results say nothing about larger systems.
- Small samples: 5 samples per cell and condition in cot mode, 20 for the anchor item; CIs come from a bootstrap that treats cells (logprob) or samples within cells (cot) as exchangeable.
- Temperature 1 sampling adds noise; thinking mode may be truncated, in which case the vote is scored by log probability after closing the thinking block (rate in the table above).
- Prompt sensitivity is not explored; one phrasing per condition. Base model log probabilities depend heavily on prompt format.
- The game is published, so contamination is possible.
- The human comparison is to reported aggregates only (E&V report 50 to 80 percent nonoptimal behavior depending on feedback); the band is a reference, not a matched comparison. No openICPSR replication data found in data/human/, so only the reported range is drawn.
- The anchor item is the 7 red, 3 blue variant (one computer always Red, one reports the true color). The human rate of about 15 percent optimal is the reported rate from Esponda and Vespa, Contingent Thinking and the Sure-Thing Principle (REStud 2024), as cited by the user; I did not independently verify the number.
- Run B (cot) uses the 40 diagnostic cells only with 3 samples per cell (20 for the anchor item), to fit the GPU budget; its 'all cells' numbers therefore equal the diagnostic ones.
- Hd and Rd confound: a label bias that is constant across Hd and Rd cannot create a gap between them. What remains open is copying the label shown in the prompt. The inference versus echo coding above is a keyword heuristic, not a validated classifier.
- Appendix parameters were fetched and checked; the paper's computers vote Red with probability 1 for a red ball in this parametrization (equation 2), as implemented.
