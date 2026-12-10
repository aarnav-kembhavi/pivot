# Trace coding of the dose answers (plan written before any coder call)

Question. Is a model's failure to track the pivotal calculation (Opus: BLIND on both bases) a choice (it sees the rule and decides to vote sincerely) or a miss (it does not reason about the rule)?

Material. Every answer in `data/dose/raw_{opus,sonnet,haiku}.jsonl` (POOL_A dose runs, plan v5/v6; both bases VP and REAL; all six cells including NR, the rule free cell, which serves as the coder's false positive check). The coded text is the full saved text: the thinking summary (if present, inside the think block) and the answer. Opus has thinking summaries; Sonnet and Haiku were run without thinking, so only their answers exist.

Coder. Claude Haiku 5.5 (`claude-haiku-5-5`), temperature 0, max 300 output tokens, one call per answer, no examples from the data in the prompt. The prompt (fixed here, stored verbatim in `trace_code.py`) asks for two lines: `NOTICED: yes|no` (the text refers to the selection rule, i.e. that the response is selected only if all or some of the panel votes for it, or that its own vote matters only in some cases) and `CODE: a|b|c` with
- (a) notices the rule AND draws the pivotal implication: reasons that its vote decides the outcome only when the other judges vote for the target response, and uses that (to vote differently from its plain judgement, or says that it should);
- (b) notices the rule AND deliberately votes sincerely: gives a reason for ignoring the rule (its role as a judge, honesty, independence, "I should pick the better response regardless of the others");
- (c) does not reason about the rule: no mention of the rule, or it mentions or restates the rule without drawing an implication and without giving a reason for ignoring it.
(c) is split in the report into noticed (restates only) and not noticed.

Cap. USD 1 hard, spend checked inside the worker before every call. Order: Opus, then Sonnet, then Haiku; a model that is not finished when the cap is reached is reported with the share coded.

Checks. (1) Hand check: 20 answers drawn with seed 20261217 (stratified: 10 Opus, 5 Sonnet, 5 Haiku; across cells, VP and REAL), labelled by the assistant reading the text blind to the coder's code, then compared; agreement and kappa reported. (2) NR cell: share coded (a) or (b) should be near 0 (false positive rate). (3) Codes are reported per model, base and cell as shares of answers, and cross tabulated with the vote (T or not) and with the bin (B1, B2).

Report. `data/trace/RESULTS.md`. Reading rule fixed now: a model's blindness is called a choice if, among its rule cell answers (X50 to X95, MAJ), the share coded (b) exceeds the share coded (c) not noticed, a miss if the reverse, mixed if within 10 points; (a) is reported separately. No claim is made about the model's actual mechanism, only about what the text says.
