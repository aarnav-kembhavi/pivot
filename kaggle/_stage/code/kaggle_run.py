"""Single driver. `python kaggle_run.py --config config.yaml --out /kaggle/working/data` (or --mock on CPU).
Order: all logprob runs, then non thinking cot, then thinking cot. Each model is loaded once per group,
sanity checked in fp16, run, then freed and (optionally) deleted from the HF cache."""
import argparse
import gc
import json
import os
import shutil
import sys
import time
import traceback
from itertools import groupby
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from pivot import games                                   # noqa: E402
from pivot.runner import (HFBackend, MockBackend, SanityError, load_config, run_cot,   # noqa: E402
                          run_logprob)


def phase(r):
    return 0 if r["mode"] == "logprob" else (2 if r.get("thinking") else 1)


def ordered_groups(cfg, only=None):
    runs = [r for r in cfg["runs"] if not only or r["name"] in only or r["model"] in only]
    runs = sorted(runs, key=phase)                         # stable
    return [(k, list(g)) for k, g in groupby(runs, key=lambda r: (phase(r), r["model"]))]


def log_json(path, key, value):
    d = json.load(open(path)) if Path(path).exists() else {}
    d[key] = value
    json.dump(d, open(path, "w"), indent=1)


def pick_cache():
    """Choose a writable cache dir with the most free space; print df. Sets PIVOT_CACHE."""
    best = None
    for base in ("/kaggle/tmp", "/tmp", "/kaggle/working", os.environ.get("HF_HOME", "")):
        if not base or not os.path.isdir(base):
            continue
        d = Path(base) / "pivot_hf"
        try:
            d.mkdir(parents=True, exist_ok=True)
            t = d / ".w"
            t.write_text("x")
            t.unlink()
            free = shutil.disk_usage(d).free / 1e9
        except Exception as e:
            print(f"  cache candidate {base} unusable: {e}", flush=True)
            continue
        print(f"  cache candidate {base}: {free:.0f} GB free", flush=True)
        if best is None or free > best[0]:
            best = (free, d)
    if best:
        os.environ["PIVOT_CACHE"] = str(best[1])
    return best


def delete_cache(repo):
    root = os.environ.get("PIVOT_CACHE")
    if not root:
        return
    shutil.rmtree(Path(root) / ("models--" + repo.replace("/", "--")), ignore_errors=True)


def adapt_to_gpus(cfg, out, cpu):
    """If the machine is not 2 GPUs, 8B and 9B fp16 models cannot fit: switch them to nf4 and record it."""
    if cpu:
        return
    try:
        import torch
        n = torch.cuda.device_count()
        names = [torch.cuda.get_device_name(i) for i in range(n)]
    except Exception:
        return
    note = {"gpus": names}
    if n < 2:
        sw = [m for m, sp in cfg["models"].items() if sp.get("quant") is None and sp.get("chat") is not None
              and any(k in sp["repo"].lower() for k in ("8b", "9b", "7b"))]
        for m in sw:
            cfg["models"][m]["quant"] = "nf4"
        note["switched_to_nf4"] = sw
    print("GPU adaptation:", note, flush=True)
    log_json(Path(out) / "gpu_note.json", "gpu", note)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="config.yaml")
    ap.add_argument("--out", default="data")
    ap.add_argument("--mock", action="store_true")
    ap.add_argument("--cpu", action="store_true")
    ap.add_argument("--only", default="", help="comma separated run or model names")
    ap.add_argument("--phase", default="all", choices=["all", "logprob", "cot"])
    a = ap.parse_args()
    cfg = load_config(a.config)
    out = Path(a.out)
    (out / "raw").mkdir(parents=True, exist_ok=True)
    only = set(filter(None, a.only.split(",")))
    if a.phase != "all":
        cfg["runs"] = [r for r in cfg["runs"] if (r["mode"] == "logprob") == (a.phase == "logprob")]
    adapt_to_gpus(cfg, out, a.mock or a.cpu)
    token = os.environ.get("HF_TOKEN") or None
    skipped, timing = out / "skipped.json", out / "timing.json"
    sanity_user = games.build("H", 7, 0.5, 0, "logprob")["user"]
    t_all = time.time()
    for (ph, model), runs in ordered_groups(cfg, only):
        spec = cfg["models"][model]
        t0 = time.time()
        print(f"\n=== phase {ph}: {model} ({spec['repo']}) runs={[r['name'] for r in runs]}", flush=True)
        backend = None
        if not (a.mock or a.cpu):
            pick_cache()
        try:
            backend = MockBackend(cfg["seed"]) if a.mock else HFBackend(spec, token, cpu=a.cpu)
            backend.sanity(sanity_user)
        except Exception as e:
            reason = f"{type(e).__name__}: {e}"
            print(f"  SKIP {model}: {reason}", flush=True)
            if not isinstance(e, SanityError):
                traceback.print_exc()
            log_json(skipped, f"{model}@phase{ph}", reason)
            if backend is not None:
                backend.close()
            gc.collect()
            if cfg.get("delete_hf_cache") and not a.mock:
                delete_cache(spec["repo"])
            continue
        for r in runs:
            path = out / "raw" / f"{r['name']}.jsonl"
            t1 = time.time()
            try:
                (run_logprob if r["mode"] == "logprob" else run_cot)(backend, r, cfg, path)
            except Exception as e:
                print(f"  RUN FAILED {r['name']}: {type(e).__name__}: {e}", flush=True)
                traceback.print_exc()
                log_json(skipped, r["name"], f"{type(e).__name__}: {e}")
            log_json(timing, r["name"], round(time.time() - t1, 1))
        backend.close()
        del backend
        gc.collect()
        if cfg.get("delete_hf_cache") and not a.mock:
            delete_cache(spec["repo"])
        print(f"  group time {(time.time() - t0) / 60:.1f} min, total {(time.time() - t_all) / 60:.1f} min", flush=True)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()        # never fail the kernel: partial results are already on disk
    sys.exit(0)
