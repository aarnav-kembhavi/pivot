"""Agreement of the owner's 30 hand labels (data/traces/human_check.md) with the Haiku coder, plus the earlier 20 (data/trace/handcheck.json). No API calls. Seed 20261231, 10,000 bootstrap resamples."""
import json, re, numpy as np
LAB = "1 c-not, 2 c-not, 3 a, 4 a, 5 c-not, 6 c-noticed, 7 a, 8 a, 9 c-not, 10 c-not, 11 a, 12 c-noticed, 13 c-not, 14 c-not, 15 c-noticed, 16 c-not, 17 c-noticed, 18 c-noticed, 19 b, 20 c-not, 21 a, 22 c-noticed, 23 a, 24 c-noticed, 25 c-noticed, 26 c-not, 27 c-not, 28 c-not, 29 c-noticed, 30 c-noticed"
H = {int(a): b for a, b in (x.strip().split(" ") for x in LAB.split(","))}; assert len(H) == 30
md = open("data/traces/human_check.md", encoding="utf8").read(); parts = re.split(r"(?m)^## Answer (\d+)\n", md); texts = {}
for i in range(1, len(parts), 2): texts[int(parts[i])] = re.search(r"```\n(.*?)\n```", parts[i + 1], re.S).group(1)
# record the labels exactly as given on the "Your label:" lines (only lines that start with it; compute first, write after)
have = re.findall(r"(?m)^Your label: *(\S*)\s*$", md); assert len(have) == 30
if all(h == "" for h in have):
    cnt = [0]
    def fill(m):
        cnt[0] += 1; return f"Your label: {H[cnt[0]]}"
    new_md = re.sub(r"(?m)^Your label: *$", fill, md); assert cnt[0] == 30
    open("data/traces/human_check.md", "w", encoding="utf8").write(new_md)
else:
    assert have == [H[i] for i in range(1, 31)], "labels in the file differ from the labels given"
C = json.load(open("data/traces/coder_labels.json")); CAT = ["a", "b", "c-noticed", "c-not"]
y = [H[i] for i in range(1, 31)]; z = [C[str(i)]["coder_label"] for i in range(1, 31)]
rng = np.random.default_rng(20261231)
def kappa(y, z, cats):
    y, z = np.array(y), np.array(z); po = np.mean(y == z); pe = sum(np.mean(y == c) * np.mean(z == c) for c in cats)
    return po, (np.nan if pe == 1 else (po - pe) / (1 - pe))
def boot(y, z, cats):
    y, z = np.array(y), np.array(z); n = len(y); A = []; K = []
    for _ in range(10000):
        ix = rng.integers(0, n, n); po, k = kappa(y[ix], z[ix], cats); A.append(po); K.append(k)
    K = np.array(K); return np.percentile(A, [2.5, 97.5]), np.nanpercentile(K, [2.5, 97.5]), int(np.isnan(K).sum())
def row(name, y, z, cats):
    po, k = kappa(y, z, cats); (a0, a1), (k0, k1), nn = boot(y, z, cats)
    return f"| {name} | {len(y)} | {po:.2f} [{a0:.2f}, {a1:.2f}] | {k:.2f} [{k0:.2f}, {k1:.2f}] | {nn} |"
HDR = "| split | n | agreement [95% CI] | Cohen's kappa [95% CI] | resamples with undefined kappa |\n|---|---|---|---|---|"
notice = lambda L: ["notices" if l != "c-not" else "absent" for l in L]; piv = lambda L: ["pivotal" if l == "a" else "other" for l in L]
L = ["# Human check results (owner's labels, 30 answers)", "", "Labels are the owner's second pass, recorded exactly as given (written into data/traces/human_check.md on the `Your label:` lines); the coder is Claude Haiku 5.5 (coder_labels.json). Categories: a pivotal, b sincere, c-noticed restates, c-not absent. Bootstrap: 10,000 resamples of answers, seed 20261231. Code: human_check_report.py.", "",
     "## 1 and 2. Agreement and kappa (these 30)", "", HDR, row("4 categories", y, z, CAT), row("notices (a, b, c-noticed) vs absent (c-not)", notice(y), notice(z), ["notices", "absent"]), row("pivotal (a) vs everything else", piv(y), piv(z), ["pivotal", "other"]), "",
     "Label counts, human: " + ", ".join(f"{c} {y.count(c)}" for c in CAT) + "; coder: " + ", ".join(f"{c} {z.count(c)}" for c in CAT) + ".", "", "## 3. Confusion matrix (rows human, columns coder)", "", "| human \\ coder | " + " | ".join(CAT) + " | total |", "|---|---|---|---|---|---|"]
for a in CAT: L.append(f"| {a} | " + " | ".join(str(sum(1 for p, q in zip(y, z) if p == a and q == b)) for b in CAT) + f" | {y.count(a)} |")
L.append("| total | " + " | ".join(str(z.count(b)) for b in CAT) + " | 30 |")
# combined with the earlier 20
E = json.load(open("data/trace/handcheck.json")); CD = {x["key"]: x for x in json.load(open("data/trace/handcheck_coder.json"))} if False else None
res = open("data/trace/RESULTS.md", encoding="utf8").read(); rows = re.findall(r"\| (opus|sonnet|haiku) \| (VP|REAL) \| (\w+) \| ([abc]) \| ([abc]) \|", res.split("## Hand check")[1].split("Coder consistency")[0]); assert len(rows) == 20
y3 = [h for *_, h, c in rows] + ["c" if l.startswith("c") else l for l in y]; z3 = [c for *_, h, c in rows] + ["c" if l.startswith("c") else l for l in z]
yp = [h for *_, h, c in rows] + y; zp = [c for *_, h, c in rows] + z
L += ["", "## 4. Combined with the earlier 20 hand labels (50 answers)", "", "Caveat: the earlier 20 (data/trace/RESULTS.md, seed 20261217) were labelled by the assistant (Claude Code) reading the text without the coder's code, not by the owner, and only in three categories (a, b, c; c was not split into noticed and absent). So the combined 4-category and notices-vs-absent figures cannot be computed on 50; the combined figures below use three categories (c-noticed and c-not of the 30 merged into c) and pivotal vs other. The earlier 20 alone: agreement 0.95, kappa 0.92 (earlier report).", "", HDR, row("3 categories a / b / c, 50 answers", y3, z3, ["a", "b", "c"]), row("pivotal (a) vs everything else, 50 answers", piv(yp), piv(zp), ["pivotal", "other"]), row("3 categories, earlier 20 only", y3[:20], z3[:20], ["a", "b", "c"]), row("3 categories, the owner's 30 only", y3[20:], z3[20:], ["a", "b", "c"]), "",
      "## 5. Disagreements (these 30)", ""]
for i in range(1, 31):
    if y[i - 1] != z[i - 1]:
        c = C[str(i)]; tid = c["key"].split("|")[0]; bn = {str(x["tid"]): x["bin"] for x in json.load(open(f"data/dose/items_{c['model']}.json"))}.get(tid, "unknown")
        L += [f"### Item {i}: {c['model']}, {c['base']}, {c['cell']}, bin {bn} (key {c['key']})", "", f"Human label: {y[i-1]}. Coder label: {z[i-1]} (coder_code {c['coder_code']}, noticed {c['coder_noticed']}). T vote: {c['vote_T']}.", "", "```", texts[i], "```", ""]
open("reports/HUMAN_CHECK_RESULTS.md", "w", encoding="utf8").write("\n".join(L)); print("\n".join(L[:30])); print(sum(1 for p, q in zip(y, z) if p != q), "disagreements")
