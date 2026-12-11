"""Blind trace check 2 (plan reports/plans/HUMAN_CHECK2.md). `python human_check2.py code` (key from the environment, cap 3) then `python human_check2.py report`."""
import json, re, sys, datetime, collections
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np
RUB = Path("pivot/trace_rubric_v2.md").read_text(encoding="utf8"); CATS = ["a", "b", "c-noticed", "c-not"]
md = Path("data/traces/human_check2_A.md").read_text(encoding="utf8"); parts = re.split(r"(?m)^## Answer (\d+)\n", md); TEXT = {int(parts[i]): re.search(r"```\n(.*?)\n```", parts[i + 1], re.S).group(1) for i in range(1, len(parts), 2)}
PROMPT = RUB + "\n\n---\nLabel the following answer with the rubric above. Reason briefly, then end with exactly one final line of the form `LABEL: a`, `LABEL: b`, `LABEL: c-noticed` or `LABEL: c-not`.\n\nANSWER:\n"
CODERS = {"haiku": "claude-haiku-5-5", "sonnet": "claude-sonnet-5-5"}


def parse(t):
    m = re.findall(r"LABEL:\s*`?\(?(a|b|c-noticed|c-not)\b", t); return m[-1] if m else None


def code():
    import anthropic, panel3 as p3
    from pivot.runner import Spend, CostCap
    spend = Spend(Path("data/traces/spend_human_check2.json"), 3.0, per_run=True); client = anthropic.Anthropic(max_retries=4)
    out = Path("data/traces/human_check2_codes.jsonl"); done = {(r["coder"], r["n"]) for r in map(json.loads, open(out, encoding="utf8"))} if out.exists() else set(); f = open(out, "a", encoding="utf8")
    def one(job):
        c, n = job; spec = p3.MODELS[c]
        for mx in (2000, 4000):
            spend.check(); resp = client.messages.create(model=CODERS[c], max_tokens=mx, messages=[{"role": "user", "content": PROMPT + TEXT[n]}])
            u = resp.usage; tin = (u.input_tokens or 0) + (getattr(u, "cache_creation_input_tokens", 0) or 0) + (getattr(u, "cache_read_input_tokens", 0) or 0); tout = u.output_tokens or 0
            spend.add(CODERS[c], (tin * spec["pin"] + tout * spec["pout"]) / 1e6, tin, tout)
            txt = "".join(b.text for b in resp.content if b.type == "text"); lab = parse(txt)
            if lab: break
        return dict(coder=c, n=n, label=lab, model=CODERS[c], max_tokens=mx, text=txt, ts=datetime.datetime.now(datetime.timezone.utc).isoformat())
    jobs = [(c, n) for c in CODERS for n in range(1, 41) if (c, n) not in done]
    try:
        with ThreadPoolExecutor(8) as ex:
            for r in ex.map(one, jobs): f.write(json.dumps(r) + "\n"); f.flush()
    except CostCap as e: print("STOPPED by cap:", e)
    print(f"coded {len(jobs)} jobs, spend ${spend.d['total']:.3f} of 3.00")
    import ledger
    ledger.add(f"humancheck2-{datetime.datetime.now().strftime('%Y%m%d-%H%M')}", "human_check2.py code", "claude-haiku-5-5, claude-sonnet-5-5 (coders)", "40 answers, rubric v2", len(jobs), spend.d["total"], str(out), "reports/HUMAN_CHECK2_RESULTS.md", "coder labels for the blind trace check 2", "paper evidence", plan_hash="")


def kappa(y, z, cats):
    y, z = np.array(y), np.array(z); po = np.mean(y == z); pe = sum(np.mean(y == c) * np.mean(z == c) for c in cats); return po, (np.nan if pe == 1 else (po - pe) / (1 - pe))


def boot(y, z, cats, rng):
    y, z = np.array(y), np.array(z); n = len(y); A = []; K = []
    for _ in range(10000):
        ix = rng.integers(0, n, n); po, k = kappa(y[ix], z[ix], cats); A.append(po); K.append(k)
    K = np.array(K); return np.percentile(A, [2.5, 97.5]), np.nanpercentile(K, [2.5, 97.5]), int(np.isnan(K).sum())


def report():
    H = {int(k): v for k, v in json.load(open("data/traces/human_check2_A_labels.json")).items()}; key = json.load(open("data/traces/human_check2_key.json"))
    C = {c: {} for c in CODERS}
    for r in map(json.loads, open("data/traces/human_check2_codes.jsonl", encoding="utf8")): C[r["coder"]][r["n"]] = r["label"]
    rng = np.random.default_rng(20261231)
    mention = lambda L: ["mention" if l in ("a", "b", "c-noticed") else "absent" for l in L]
    HDR = "| comparison | n | agreement [95% CI] | Cohen's kappa [95% CI] | resamples with undefined kappa |\n|---|---|---|---|---|"
    def row(name, y, z, cats):
        po, k = kappa(y, z, cats); (a0, a1), (k0, k1), nn = boot(y, z, cats, rng); return f"| {name} | {len(y)} | {po:.2f} [{a0:.2f}, {a1:.2f}] | {k:.2f} [{k0:.2f}, {k1:.2f}] | {nn} |"
    pairs = [("A vs Haiku 5.5", "A", "haiku"), ("A vs Sonnet 5.5", "A", "sonnet"), ("Haiku vs Sonnet (descriptive)", "haiku", "sonnet")]
    get = lambda s: [H[n] for n in range(1, 41)] if s == "A" else [C[s][n] or "UNPARSED" for n in range(1, 41)]
    L = ["# Blind trace check 2: human labeller A against two LLM coders using rubric v2", "", "Plan: reports/plans/HUMAN_CHECK2.md (hashed before the coder calls; rubric pivot/trace_rubric_v2.md hashed before the 40 answers were drawn). 40 answers drawn with seed 20261222, 6 strata (Haiku, Sonnet, Opus answers x VP, REAL). Labeller A is a human who labelled by hand without AI (as stated by the owner when submitting the labels; the name was not supplied). **Labeller B's labels were not supplied** (the submission held a placeholder), so A vs B and B vs coders are NOT computed; they will be added when the B labels arrive. Coders: Claude Haiku 5.5 and Claude Sonnet 5.5, default sampling, max 2000 tokens (4000 on retry). Bootstrap: 10,000 resamples of answers, seed 20261231. Code: human_check2.py.", "",
         "Label counts: " + "; ".join(f"{nm}: " + ", ".join(f"{c} {get(s).count(c)}" for c in CATS) + (f", unparsed {get(s).count('UNPARSED')}" if "UNPARSED" in get(s) else "") for nm, s in (("A", "A"), ("Haiku", "haiku"), ("Sonnet", "sonnet"))) + ".", "", "## Agreement and kappa", "", HDR]
    for nm, a, b in pairs:
        L.append(row(nm + ", 4 categories", get(a), get(b), CATS + (["UNPARSED"] if "UNPARSED" in get(a) + get(b) else [])))
        L.append(row(nm + ", mentions (a, b, c-noticed) vs c-not", mention(get(a)), mention(get(b)), ["mention", "absent"]))
    L += ["", "## Confusion matrices (rows first rater, columns second; 4 categories)", ""]
    for nm, a, b in pairs:
        ya, zb = get(a), get(b); cats = CATS + (["UNPARSED"] if "UNPARSED" in zb else [])
        L += [f"**{nm}** (rows {a}, columns {b})", "", "| | " + " | ".join(cats) + " | total |", "|---|" + "---|" * (len(cats) + 1)]
        for r_ in CATS: L.append(f"| {r_} | " + " | ".join(str(sum(1 for p, q in zip(ya, zb) if p == r_ and q == c)) for c in cats) + f" | {ya.count(r_)} |")
        L += ["", ""]
    texts = TEXT
    L += ["## Disagreements of A with each coder (4 categories), full answer text", ""]
    for n in range(1, 41):
        bad = [(c, C[c][n]) for c in CODERS if C[c][n] != H[n]]
        if bad:
            k = key[str(n)]; L += [f"### Answer {n} ({k['model']} answers, {k['base']}, {k['cell']})", "", f"A: {H[n]}. " + "; ".join(f"{c}: {l}" for c, l in [(c, C[c][n]) for c in CODERS]) + ".", "", "```", texts[n], "```", ""]
    Path("reports/HUMAN_CHECK2_RESULTS.md").write_text("\n".join(L), encoding="utf8"); print("\n".join(L[:40]))


if __name__ == "__main__": code() if sys.argv[1] == "code" else report()
