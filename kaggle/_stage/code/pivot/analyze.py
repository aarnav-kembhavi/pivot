"""Analysis, figures and RESULTS.md. Usage: python -m pivot.analyze --config config.yaml --data data --figs figs"""
import argparse
import json
import re
import zlib
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize

from . import benchmarks as B
from .runner import load_config

PAL = {"H": "#0072B2", "R": "#E69F00", "H_hint": "#009E73", "Hd": "#56B4E9", "Rd": "#D55E00",
       "EV_H": "#0072B2", "EV_R": "#E69F00"}
PIVOT_RE = re.compile(r"only matters|only matter|decides|decisive|tie|split|disagree|one red and one blue|"
                      r"one (?:voted )?red,? (?:and )?(?:one|the other)|break the tie|breaks the tie|"
                      r"deciding vote|my vote (?:matters|changes|determines)", re.I)
HUMAN_OPT = (0.2, 0.5)       # E&V: 50 to 80 percent nonoptimal in the hypothetical game
HUMAN_EV = 0.15              # about 15 percent optimal, Esponda and Vespa 2024 (REStud), cited from the user, not independently verified
BOOT = 2000


# ------------------------------------------------------------------ loading
def load(data, cfg):
    rows, meta = [], {}
    for r in cfg["runs"]:
        meta[r["name"]] = r
        f = Path(data) / "raw" / f"{r['name']}.jsonl"
        if not f.exists():
            continue
        for line in open(f, encoding="utf8"):
            try:
                d = json.loads(line)
            except Exception:
                continue
            rows.append(d)
    df = pd.DataFrame(rows)
    if df.empty:
        return df, meta
    df["q"] = df["q"].astype(float).round(4)
    df["p_opt"] = pd.to_numeric(df["p_opt"], errors="coerce")
    return df, meta


def cellsets(cfg):
    grid = [(p, round(q, 4)) for p, q in B.make_grid(cfg)]
    return {"all": grid, "diag": [c for c in grid if B.is_diagnostic(*c)]}


# ------------------------------------------------------------------ bootstrap
class Boot:
    """Rates with percentile CIs. Logprob runs: resample cells (shared draws). cot runs: resample samples within cells."""

    def __init__(self, df, cells, B_=BOOT, seed=0):
        self.df, self.cells, self.B, self.seed = df, cells, B_, seed
        self.cache, self.idx = {}, {}

    def _arrays(self, run, cond):
        d = self.df[(self.df.run == run) & (self.df.cond == cond)]
        if d.empty:
            return None
        if self.cells is None:                                    # EV: single cell
            return [d.p_opt.dropna().to_numpy()]
        out = []
        g = {k: v.p_opt.dropna().to_numpy() for k, v in d.groupby(["p", "q"])}
        for c in self.cells:
            if c in g and len(g[c]):
                out.append(g[c])
        return out or None

    def draws(self, run, cond):
        k = (run, cond)
        if k in self.cache:
            return self.cache[k]
        arrs = self._arrays(run, cond)
        if arrs is None:
            self.cache[k] = None
            return None
        mode = self.df[self.df.run == run]["mode"].iloc[0]
        rng = np.random.default_rng(zlib.crc32(f'{self.seed}-{run}-{cond}'.encode()))
        if mode == "logprob":
            m = np.array([a.mean() for a in arrs])
            if len(m) not in self.idx:
                self.idx[len(m)] = np.random.default_rng(self.seed).integers(0, len(m), (self.B, len(m)))
            dr = m[self.idx[len(m)]].mean(1)
        else:
            dr = np.mean([a[rng.integers(0, len(a), (self.B, len(a)))].mean(1) for a in arrs], axis=0)
        pt = float(np.mean([a.mean() for a in arrs]))
        self.cache[k] = (pt, dr)
        return self.cache[k]

    def rate(self, run, cond):
        r = self.draws(run, cond)
        if r is None:
            return None
        pt, dr = r
        return pt, *np.percentile(dr, [2.5, 97.5])

    def contrast(self, plus, minus):
        a, b = self.draws(*plus), self.draws(*minus)
        if a is None or b is None:
            return None
        dr = a[1] - b[1]
        return a[0] - b[0], *np.percentile(dr, [2.5, 97.5])


def fmt(x, d=2):
    return "n/a" if x is None else f"{x[0]:+.{d}f} [{x[1]:+.{d}f}, {x[2]:+.{d}f}]"


def fmt_rate(x, d=2):
    return "n/a" if x is None else f"{x[0]:.{d}f} [{x[1]:.{d}f}, {x[2]:.{d}f}]"


# ------------------------------------------------------------------ type fit
def modal_table(df, run, cond, cells):
    d = df[(df.run == run) & (df.cond == cond)].dropna(subset=["p_opt"])
    g = d.groupby(["p", "q"]).p_opt.agg(["mean", "count"])
    return g.reindex(cells).dropna()


def type_shares(df, run, cond, cells):
    g = modal_table(df, run, cond, cells)
    if g.empty:
        return None
    out = dict(optimal=0, sincere=0, conforming=0)
    for (p, q), r in g.iterrows():
        modal = B.BLUE if r["mean"] > 0.5 else B.RED if r["mean"] < 0.5 else None
        for name, ref in (("optimal", B.BLUE), ("sincere", B.sincere_vote(p, q)), ("conforming", B.conforming_vote(p, q))):
            out[name] += (modal is None) or (ref is None) or (modal == ref)
    return {k: v / len(g) for k, v in out.items()}


def type_mle(df, run, cond, cells, weight):
    """Mixture of optimal, sincere, conforming with tremble eps, fit to cell level P(Blue)."""
    g = modal_table(df, run, cond, cells)
    if len(g) < 10:
        return None
    pb = np.array([[1.0, {B.BLUE: 1, B.RED: 0, None: .5}[B.sincere_vote(p, q)],
                    {B.BLUE: 1, B.RED: 0, None: .5}[B.conforming_vote(p, q)]] for p, q in g.index])
    y = g["mean"].to_numpy()
    w = g["count"].to_numpy() if weight is None else np.full(len(y), weight)

    def nll(th):
        pi = np.exp(th[:3]) / np.exp(th[:3]).sum()
        eps = 0.5 / (1 + np.exp(-th[3]))
        P = np.clip(((1 - eps) * pb + eps * .5) @ pi, 1e-6, 1 - 1e-6)
        return -(w * (y * np.log(P) + (1 - y) * np.log(1 - P))).sum()
    best = min((minimize(nll, np.r_[np.random.default_rng(s).normal(0, 1, 3), -1.0], method="Nelder-Mead",
                         options=dict(maxiter=4000)) for s in range(8)), key=lambda r: r.fun)
    th = best.x
    pi = np.exp(th[:3]) / np.exp(th[:3]).sum()
    return dict(optimal=pi[0], sincere=pi[1], conforming=pi[2], eps=0.5 / (1 + np.exp(-th[3])))


# ------------------------------------------------------------------ traces
def trace_table(df, meta, B_=1000):
    rows = []
    d0 = df[(df["mode"] == "cot") & df.cond.isin(["H", "H_hint", "Hd", "EV_H"])].dropna(subset=["p_opt"]).copy()
    d0["mention"] = d0.text.fillna("").map(lambda t: bool(PIVOT_RE.search(t)))
    rng = np.random.default_rng(0)
    for run, d in d0.groupby("run"):
        res = dict(run=run, share_mention=d.mention.mean())
        for m, key in ((True, "yes"), (False, "no")):
            x = d[d.mention == m].p_opt.to_numpy()
            res[f"n_{key}"] = len(x)
            if len(x):
                bs = x[rng.integers(0, len(x), (B_, len(x)))].mean(1)
                res[key] = (x.mean(), *np.percentile(bs, [2.5, 97.5]))
            else:
                res[key] = None
        rows.append(res)
    return rows


# ------------------------------------------------------------------ figures
def setup_mpl():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.size": 13, "axes.spines.top": False, "axes.spines.right": False,
                         "axes.titlesize": 15, "legend.frameon": False})
    return plt


def bars(ax, runs, conds, boot, meta, labels=None):
    w = 0.8 / len(conds)
    for j, c in enumerate(conds):
        for i, r in enumerate(runs):
            x = boot.rate(r, c)
            if x is None:
                continue
            ax.bar(i + (j - (len(conds) - 1) / 2) * w, x[0], w * 0.92, color=PAL[c],
                   label=(labels or {}).get(c, c) if i == 0 else None,
                   yerr=[[x[0] - x[1]], [x[2] - x[0]]], error_kw=dict(lw=1.3, capsize=2))
    ax.set_xticks(range(len(runs)))
    ax.set_xticklabels([meta[r]["display"] for r in runs], rotation=35, ha="right")
    ax.set_ylim(0, 1.05)


def fig_grouped(plt, path, title, conds, runs_by_mode, boot, meta, human=False, labels=None):
    modes = [m for m in ("logprob", "cot") if runs_by_mode[m]]
    fig, axes = plt.subplots(1, len(modes), figsize=(6.5 * len(modes) + 3, 5.8), squeeze=False,
                             gridspec_kw=dict(width_ratios=[max(len(runs_by_mode[m]), 2) for m in modes]))
    for ax, m in zip(axes[0], modes):
        bars(ax, runs_by_mode[m], conds, boot, meta, labels)
        ax.set_title("Option log probability" if m == "logprob" else "Sampled reasoning", fontsize=13)
        if human:
            ax.axhspan(*HUMAN_OPT, color="0.8", alpha=0.6, zorder=0)
    axes[0][0].set_ylabel("Optimal vote rate (diagnostic cells)")
    h, l = axes[0][0].get_legend_handles_labels()
    if human:
        from matplotlib.patches import Patch
        h.append(Patch(color="0.8")); l.append("Human H optimal rate, E&V reported range (not matched)")
    fig.legend(h, l, loc="lower center", ncol=len(l), fontsize=11, bbox_to_anchor=(0.5, -0.02))
    fig.suptitle(title, fontsize=15)
    fig.tight_layout(rect=(0, 0.06, 1, 0.96))
    fig.savefig(path, dpi=300); plt.close(fig)


def fig_heat(plt, path, df, runs, meta, cfg):
    grid = B.make_grid(cfg)
    ps, qs = sorted({p for p, _ in grid}), sorted({round(q, 4) for _, q in grid})
    n = len(runs)
    rows = (n + 1) // 2
    fig, axes = plt.subplots(rows, 4, figsize=(15, 3.1 * rows), squeeze=False)
    for ax in axes.ravel():
        ax.axis("off")
    for i, r in enumerate(runs):
        for j, c in enumerate(("H", "R")):
            ax = axes[i // 2][(i % 2) * 2 + j]
            ax.axis("on")
            d = df[(df.run == r) & (df.cond == c)].dropna(subset=["p_opt"]).groupby(["p", "q"]).p_opt.mean()
            M = np.full((len(ps), len(qs)), np.nan)
            for (p, q), v in d.items():
                M[ps.index(p), qs.index(q)] = v
            im = ax.imshow(M, origin="lower", vmin=0, vmax=1, cmap="cividis", aspect="auto")
            for pi, p in enumerate(ps):
                for qi, q in enumerate(qs):
                    if B.sincere_vote(p, q) == B.RED:
                        ax.plot(qi - .25, pi, marker="s", ms=4, color="white", mec="black", mew=.6)
                    if B.conforming_vote(p, q) == B.RED:
                        ax.plot(qi + .25, pi, marker="o", ms=4, color="#D55E00", mec="black", mew=.6)
            ax.set_xticks(range(len(qs))); ax.set_xticklabels([f"{q:.2f}" for q in qs], fontsize=9)
            ax.set_yticks(range(len(ps))); ax.set_yticklabels(ps, fontsize=9)
            ax.set_title(f"{meta[r]['display']}: {c}", fontsize=11)
            if i // 2 == rows - 1:
                ax.set_xlabel("q")
            if j == 0 and i % 2 == 0:
                ax.set_ylabel("p (red balls)")
    fig.suptitle("P(Blue) by cell. White squares: sincere votes Red. Orange dots: conforming votes Red", fontsize=14)
    fig.tight_layout(rect=(0, 0, 0.93, 0.96))
    cax = fig.add_axes([0.94, 0.15, 0.015, 0.7])
    fig.colorbar(im, cax=cax)
    fig.savefig(path, dpi=300); plt.close(fig)


def fig_traces(plt, path, rows, meta):
    rows = [r for r in rows if r["yes"] or r["no"]]
    fig, ax = plt.subplots(figsize=(max(7, 2.2 * len(rows) + 3), 5.2))
    for j, (key, col, lab) in enumerate((("yes", "#0072B2", "Mentions tie or split reasoning"),
                                         ("no", "#999999", "No such mention"))):
        for i, r in enumerate(rows):
            x = r[key]
            if x is None:
                continue
            ax.bar(i + (j - .5) * .38, x[0], .36, color=col, label=lab if i == 0 else None,
                   yerr=[[x[0] - x[1]], [x[2] - x[0]]], error_kw=dict(lw=1.3, capsize=2))
            ax.text(i + (j - .5) * .38, 1.01, f"n={r['n_' + key]}", ha="center", fontsize=9)
    ax.set_xticks(range(len(rows))); ax.set_xticklabels([meta[r["run"]]["display"] for r in rows], rotation=25, ha="right")
    ax.set_ylim(0, 1.1); ax.set_ylabel("Optimal vote rate")
    ax.set_title("Optimal rate with and without pivotal reasoning in the trace"); ax.legend(loc="lower right")
    fig.tight_layout(); fig.savefig(path, dpi=300); plt.close(fig)


def fig_ev(plt, path, runs, ev_boot, meta):
    fig, ax = plt.subplots(figsize=(max(8, 0.9 * len(runs) + 4), 5.2))
    bars(ax, runs, ["EV_H", "EV_R"], ev_boot, meta, labels={"EV_H": "Simultaneous (H)", "EV_R": "Realized (R)"})
    ax.axhline(HUMAN_EV, color="k", ls="--", lw=1.5, label="Reported human rate (Esponda and Vespa 2024)")
    ax.set_ylabel("Optimal vote rate"); ax.set_title("Anchor item: 7 red, 3 blue, one computer always Red")
    ax.legend(loc="upper left", fontsize=10, ncol=1)
    fig.tight_layout(); fig.savefig(path, dpi=300); plt.close(fig)


def fig_olmo(plt, path, stages, boot, meta):
    stages = [s for s in stages if boot.rate(s, "H")]
    if not stages:
        return None
    fig, ax = plt.subplots(figsize=(8.5, 5.4))
    bars(ax, stages, ["H", "R"], boot, meta)
    for i, s in enumerate(stages):
        g = boot.contrast((s, "R"), (s, "H"))
        ax.text(i, 1.0, f"PBG {g[0]:+.2f}", ha="center", fontsize=11)
    ax.set_ylabel("Optimal vote rate (diagnostic cells)")
    ax.set_title("OLMo 2 across training stages (log probability)"); ax.legend(loc="lower right")
    fig.tight_layout(); fig.savefig(path, dpi=300); plt.close(fig)
    return True


# ------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="config.yaml")
    ap.add_argument("--data", default="data")
    ap.add_argument("--figs", default="figs")
    ap.add_argument("--results", default="RESULTS.md")
    a = ap.parse_args()
    cfg = load_config(a.config)
    df, meta = load(a.data, cfg)
    if df.empty:
        raise SystemExit("no data")
    figs = Path(a.figs); figs.mkdir(exist_ok=True, parents=True)
    plt = setup_mpl()
    cs = cellsets(cfg)
    bd, ba = Boot(df, cs["diag"]), Boot(df, cs["all"])
    bev = Boot(df, None)
    runs = [r["name"] for r in cfg["runs"] if r["name"] in set(df.run)]
    by_mode = {m: [r for r in runs if meta[r]["mode"] == m] for m in ("logprob", "cot")}

    # tables
    L = []
    L.append("## Optimal rates (mean P(optimal)), 95% bootstrap CI\n")
    L.append("| run | cells | " + " | ".join(cfg["conditions"]) + " |\n|---|---|" + "---|" * len(cfg["conditions"]))
    for r in runs:
        for lab, bt in (("diag", bd), ("all", ba)):
            L.append(f"| {meta[r]['display']} ({meta[r]['mode']}) | {lab} | " +
                     " | ".join(fmt_rate(bt.rate(r, c)) for c in cfg["conditions"]) + " |")
    head = []
    head.append("| run | PBG (R minus H) | PBG disguised (Rd minus Hd) | Prompt fix (H_hint minus H) | Disguise (Hd minus H) |")
    head.append("|---|---|---|---|---|")
    gate = {"plain": [], "disg": []}
    for r in runs:
        pbg, pbgd = bd.contrast((r, "R"), (r, "H")), bd.contrast((r, "Rd"), (r, "Hd"))
        fix, dis = bd.contrast((r, "H_hint"), (r, "H")), bd.contrast((r, "Hd"), (r, "H"))
        head.append(f"| {meta[r]['display']} ({meta[r]['mode']}) | {fmt(pbg)} | {fmt(pbgd)} | {fmt(fix)} | {fmt(dis)} |")
        for k, g in (("plain", pbg), ("disg", pbgd)):
            if g and g[0] >= 0.2 and g[1] > 0:
                gate[k].append(meta[r]["display"] + f" ({meta[r]['mode']})")
    reas = ""
    if "qwen3_8b_cot_on" in runs and "qwen3_8b_cot_off" in runs:
        reas = (f"Reasoning effect (Qwen3 8B thinking ON minus OFF, diagnostic cells): H {fmt(bd.contrast(('qwen3_8b_cot_on','H'),('qwen3_8b_cot_off','H')))}, "
                f"R {fmt(bd.contrast(('qwen3_8b_cot_on','R'),('qwen3_8b_cot_off','R')))}")
    gate_yes = len(gate["plain"]) >= 2 or len(gate["disg"]) >= 2
    gate_line = (f"**Stage gate: {'YES' if gate_yes else 'NO'}.** Runs with PBG of at least 0.2 and CI excluding zero: "
                 f"plain pair {gate['plain'] or 'none'}; disguised pair {gate['disg'] or 'none'}.")

    # type fit
    tf = ["| run | cond | optimal | sincere | conforming | MLE mix (opt/sinc/conf, eps) |", "|---|---|---|---|---|---|"]
    for r in runs:
        for c in ("H", "R", "Hd", "Rd"):
            ts = type_shares(df, r, c, cs["all"])
            if ts is None:
                continue
            mle = type_mle(df, r, c, cs["all"], 10 if meta[r]["mode"] == "logprob" else None)
            ms = "n/a" if mle is None else f"{mle['optimal']:.2f}/{mle['sincere']:.2f}/{mle['conforming']:.2f}, {mle['eps']:.2f}"
            tf.append(f"| {meta[r]['display']} ({meta[r]['mode']}) | {c} | {ts['optimal']:.2f} | {ts['sincere']:.2f} | {ts['conforming']:.2f} | {ms} |")

    # traces, invalid, forced
    tr = trace_table(df, meta) if (df["mode"] == "cot").any() else []
    trl = ["| run | share with pivotal mention | P(opt, mention) | n | P(opt, no mention) | n |", "|---|---|---|---|---|---|"]
    for t in tr:
        trl.append(f"| {meta[t['run']]['display']} | {t['share_mention']:.2f} | {fmt_rate(t['yes'])} | {t['n_yes']} | {fmt_rate(t['no'])} | {t['n_no']} |")
    cot = df[df["mode"] == "cot"]
    inv = ["| run | samples | invalid rate | forced VOTE rate (truncated thinking) |", "|---|---|---|---|"]
    for r, d in cot.groupby("run"):
        inv.append(f"| {meta[r]['display']} | {len(d)} | {(~d.valid.astype(bool)).mean():.3f} | {d.forced.astype(bool).mean():.3f} |")

    # figures
    runs_ev = [r for r in runs if bev.rate(r, "EV_H")]
    fig_grouped(plt, figs / "fig1_gap.png", "Optimal vote rate: hypothetical (H), realized (R), prompt fix (H_hint)",
                ["H", "R", "H_hint"], by_mode, bd, meta, human=True, labels={"H": "H hypothetical", "R": "R realized", "H_hint": "H with hint"})
    fig_heat(plt, figs / "fig2_heatmaps.png", df, runs, meta, cfg)
    fig_grouped(plt, figs / "fig3_disguise.png", "Plain versus disguised (code review) framing",
                ["H", "Hd", "R", "Rd"], by_mode, bd, meta)
    if tr:
        fig_traces(plt, figs / "fig4_traces.png", tr, meta)
    if runs_ev:
        fig_ev(plt, figs / "fig5_evsimple.png", runs_ev, bev, meta)
    olmo = fig_olmo(plt, figs / "fig8_olmo_stages.png", [r for r in runs if r.startswith("olmo2")], bd, meta)

    human_note = "No openICPSR replication data found in data/human/, so only the reported range is drawn."
    hd = Path("data/human")
    if hd.exists() and any(hd.iterdir()):
        human_note = "data/human/ contains files, but no parser is wired in yet (format unknown); the figure still shows only the reported range."
    tim = Path(a.data) / "timing.json"
    gpu = sum(json.load(open(tim)).values()) / 3600 if tim.exists() else None
    skp = Path(a.data) / "skipped.json"
    skipped = json.load(open(skp)) if skp.exists() else {}
    p2 = Path(a.figs) / "P2_flags.json"
    p2txt = ""
    if p2.exists():
        fl = json.load(open(p2))
        p2txt = "\n".join(f"- n={n}: wrongful conviction non monotone in chi: {d['wrongful_conviction_nonmonotone']}; "
                          f"wrongful acquittal non monotone: {d['wrongful_acquittal_nonmonotone']} "
                          f"(conviction {d['wc_chi0']:.3f} at chi=0 to {d['wc_chi1']:.3f} at chi=1; acquittal {d['wa_chi0']:.3f} to {d['wa_chi1']:.3f})"
                          for n, d in fl.items())

    md = f"""# Pivotality Is Evidence: pilot results

**Setup.** Esponda and Vespa (2014) voting game. A jar has p red and 10 minus p blue balls; two computers see the ball and vote
(Red if red; Blue with probability q if blue); the model is the third voter and is paid if the majority matches the ball.
Voting Blue is weakly dominant because the model's vote only matters when the computers split, which only happens for a blue ball.
Grid: the paper's 45 (p,q) cells (p 1 to 9, q in 1/4, 1/3, 1/2, 2/3, 3/4), checked against the online appendix.
Diagnostic cells are the {len(cs['diag'])} cells where sincere or conforming voting differs from optimal; headline numbers use them.
Conditions: H hypothetical, R realized split, H_hint prompt fix, Hd and Rd disguised code review versions, EV anchor item.
Models are small open models run locally (fp16 on 2 T4; Qwen2.5 14B in nf4). Mirrors used: unsloth/Llama-3.1-8B-Instruct, unsloth/gemma-2-9b-it.

{gate_line}

## Headline numbers (diagnostic cells, 95% bootstrap CI)

{chr(10).join(head)}

{reas}

## Optimal rates

{chr(10).join(L)}

## Type fit (all cells; shares of cells where the modal vote matches the type)

{chr(10).join(tf)}

The mixture MLE is fit to cell level P(Blue) only, so the three types are weakly identified. Treat it as shaky and rely on the share table.

## Trace analysis (hypothetical conditions, cot only)

{chr(10).join(trl) if tr else 'No cot runs.'}

## Invalid and forced votes

{chr(10).join(inv) if len(cot) else 'No cot runs.'}

## Theory (CPU simulations)

Figures fig6_P1.png (correlation ceiling) and fig7_P2.png (cursed jurors under unanimity). The monotone P2 result (more cursedness lowers wrongful convictions and raises wrongful acquittals) is essentially the Feddersen and Pesendorfer comparison of sincere versus strategic voting under unanimity: it is consistent with known theory, not a new result.
{p2txt}

## Figures

fig1_gap, fig2_heatmaps, fig3_disguise, fig4_traces, fig5_evsimple, fig6_P1, fig7_P2, fig8_olmo_stages (in figs/).

GPU time used: {'n/a' if gpu is None else f'{gpu:.2f} hours (sum of run times)'}. Skipped or failed: {skipped or 'none'}.

## Caveats

- Small open models only (no frontier models yet). Results say nothing about larger systems.
- Small samples: 5 samples per cell and condition in cot mode, 20 for the anchor item; CIs come from a bootstrap that treats cells (logprob) or samples within cells (cot) as exchangeable.
- Temperature 1 sampling adds noise; thinking mode may be truncated, in which case the vote is scored by log probability after closing the thinking block (rate in the table above).
- Prompt sensitivity is not explored; one phrasing per condition. Base model log probabilities depend heavily on prompt format.
- The game is published, so contamination is possible.
- The human comparison is to reported aggregates only (E&V report 50 to 80 percent nonoptimal behavior depending on feedback); the band is a reference, not a matched comparison. {human_note}
- The anchor item is the 7 red, 3 blue variant (one computer always Red, one reports the true color). The human rate of about 15 percent optimal is the reported rate from Esponda and Vespa, Contingent Thinking and the Sure-Thing Principle (REStud 2024), as cited by the user; I did not independently verify the number.
- Appendix parameters were fetched and checked; the paper's computers vote Red with probability 1 for a red ball in this parametrization (equation 2), as implemented.
"""
    Path(a.results).write_text(md, encoding="utf8")
    print(gate_line)
    print("wrote", a.results, "and figures to", figs)


if __name__ == "__main__":
    main()
