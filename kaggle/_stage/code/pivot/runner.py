"""Backends (mock, Hugging Face), batching with OOM backoff, logprob and cot runs, resumable jsonl output."""
import gc
import json
import math
import os
import random
import re
import time
from pathlib import Path

import yaml

from . import games
from .benchmarks import make_grid

EV_CELL = (7, None)


def load_config(path):
    return yaml.safe_load(open(path, encoding="utf8"))


# ---------------------------------------------------------------- parsing
VOTE_RE = re.compile(r"VOTE\s*:\s*[*`\s]*(RED|BLUE|APPROVE|REJECT)\b", re.I)


def parse_vote(text, cond):
    """Last `VOTE: X` line after any closed thinking block; returns canonical label or None."""
    if "</think>" in text:
        text = text.rsplit("</think>", 1)[1]
    m = VOTE_RE.findall(text)
    if not m:
        return None
    sub, opt = games.labels(cond)
    lab = m[-1].upper()
    for cand in (sub, opt):
        if cand.upper() == lab:
            return cand
    return None


# ---------------------------------------------------------------- batching
def _oom_types():
    try:
        import torch
        return (torch.cuda.OutOfMemoryError,)
    except Exception:
        return ()


def batched(items, bs, fn):
    """Yield (chunk, results) over items. On CUDA OOM halve the batch size and retry that batch."""
    i = 0
    while i < len(items):
        chunk = items[i:i + bs]
        try:
            res = fn(chunk)
        except _oom_types():
            gc.collect()
            import torch
            torch.cuda.empty_cache()
            if bs == 1:
                raise
            bs = max(1, bs // 2)
            print(f"  OOM: batch size now {bs}", flush=True)
            continue
        i += len(chunk)
        yield chunk, res


# ---------------------------------------------------------------- backends
class SanityError(RuntimeError):
    pass


class MockBackend:
    name = "mock"
    chat = True

    def __init__(self, seed=0):
        self.rng = random.Random(seed)

    def render(self, user, thinking=False, prefill=""):
        return user + "\n" + prefill

    def logprob_batch(self, pairs):
        return [-self.rng.uniform(0.05, 6.0) for _ in pairs]

    def generate_batch(self, prompts, max_new, temperature):
        outs = []
        for pr in prompts:
            labs = ("APPROVE", "REJECT") if "APPROVE" in pr.split("Your options")[-1] else ("RED", "BLUE")
            v = self.rng.choice(labs)
            r = self.rng.random()
            body = "Only a split among the computers makes my vote matter, so the ball is likely blue. " \
                if r < 0.3 else "The jar has mostly red balls so I go with the majority color. "
            out = body + (f"\nVOTE: {v}" if r > 0.12 else "I am not sure.")
            outs.append(out)
        return outs

    def sanity(self, cond_prompt):
        pass

    def close(self):
        pass


class HFBackend:
    def __init__(self, spec, token=None, cpu=False):
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
        self.torch = torch
        self.spec = spec
        self.name = spec["repo"]
        self.chat = spec.get("chat", True)
        self.family = spec.get("family", "")
        cuda = torch.cuda.is_available() and not cpu
        cd = os.environ.get("PIVOT_CACHE") or None
        self.tok = AutoTokenizer.from_pretrained(self.name, token=token, cache_dir=cd)
        if self.tok.pad_token is None:
            self.tok.pad_token = self.tok.eos_token
        kw = dict(token=token, cache_dir=cd, attn_implementation=spec.get("attn", "sdpa"))
        if not cuda:
            kw["torch_dtype"] = torch.float32
        elif spec.get("quant") == "nf4":
            kw["quantization_config"] = BitsAndBytesConfig(
                load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_compute_dtype=torch.float16)
            kw["device_map"] = {"": 0}
        else:
            kw["torch_dtype"] = torch.float16      # T4 has no bf16
            kw["device_map"] = "balanced" if torch.cuda.device_count() > 1 else {"": 0}
        self.model = AutoModelForCausalLM.from_pretrained(self.name, **kw).eval()

    # prompt rendering
    def render(self, user, thinking=False, prefill=""):
        if not self.chat:
            return user + "\n\n" + prefill
        kw = {"enable_thinking": thinking} if self.family == "qwen3" else {}
        s = self.tok.apply_chat_template([{"role": "user", "content": user}], tokenize=False,
                                         add_generation_prompt=True, **kw)
        return s + prefill

    def _enc(self, s):
        return self.tok(s, add_special_tokens=not self.chat)["input_ids"]

    def logprob_batch(self, pairs):
        """Total log probability of each continuation given its prompt (sums over all option tokens)."""
        torch = self.torch
        seqs, starts = [], []
        for pr, cont in pairs:
            a, b = self._enc(pr), self._enc(pr + cont)
            n = 0
            while n < min(len(a), len(b)) and a[n] == b[n]:
                n += 1
            seqs.append(b)
            starts.append(max(n, 1))
        L = max(len(s) for s in seqs)
        ids = torch.full((len(seqs), L), self.tok.pad_token_id)
        mask = torch.zeros((len(seqs), L), dtype=torch.long)
        for i, s in enumerate(seqs):
            ids[i, :len(s)] = torch.tensor(s)
            mask[i, :len(s)] = 1
        dev = self.model.device
        with torch.no_grad():
            logits = self.model(input_ids=ids.to(dev), attention_mask=mask.to(dev)).logits
            out = []
            for i, (s, n) in enumerate(zip(seqs, starts)):
                lp = logits[i, n - 1:len(s) - 1].float().log_softmax(-1)
                tgt = torch.tensor(s[n:], device=lp.device)
                out.append(lp.gather(1, tgt[:, None]).sum().item())
        del logits
        return out

    def generate_batch(self, prompts, max_new, temperature):
        torch = self.torch
        self.tok.padding_side = "left"
        enc = self.tok(prompts, return_tensors="pt", padding=True, add_special_tokens=not self.chat)
        enc = {k: v.to(self.model.device) for k, v in enc.items()}
        with torch.no_grad():
            out = self.model.generate(**enc, do_sample=True, temperature=temperature, top_p=1.0, top_k=0,
                                      max_new_tokens=max_new, pad_token_id=self.tok.pad_token_id)
        return self.tok.batch_decode(out[:, enc["input_ids"].shape[1]:], skip_special_tokens=True)

    def sanity(self, user):
        """fp16 check: finite option log probabilities and one short generation. Raises SanityError."""
        pr = self.render(user, prefill="Final vote:")
        try:
            lps = self.logprob_batch([(pr, " Red"), (pr, " Blue")])
            if not all(math.isfinite(x) for x in lps):
                raise SanityError(f"non finite option log probabilities {lps}")
            self.generate_batch([self.render(user)], 16, 1.0)
        except SanityError:
            raise
        except Exception as e:                      # NaN in sampling, kernel errors, etc.
            raise SanityError(f"{type(e).__name__}: {e}")

    def close(self):
        del self.model
        gc.collect()
        try:
            self.torch.cuda.empty_cache()
        except Exception:
            pass


# ---------------------------------------------------------------- output / resume
def done_keys(path):
    keys = set()
    if Path(path).exists():
        for line in open(path, encoding="utf8"):
            try:
                r = json.loads(line)
                keys.add(tuple(r["key"]))
            except Exception:
                pass                                 # truncated last line after a crash
    return keys


def append(path, recs):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a", encoding="utf8") as f:
        for r in recs:
            f.write(json.dumps(r) + "\n")


def _eta(tag, t0, ndone, ntotal):
    if ndone:
        rem = (time.time() - t0) / ndone * (ntotal - ndone)
        print(f"  [{tag}] {ndone}/{ntotal} done, est. remaining {rem / 60:.1f} min", flush=True)


def cells_for(cond, grid):
    return [EV_CELL] if cond.startswith("EV") else grid


def all_conds(cfg):
    return list(cfg["conditions"]) + list(cfg.get("ev_conditions", []))


# ---------------------------------------------------------------- logprob mode
def run_logprob(backend, run, cfg, out_path):
    grid = make_grid(cfg)
    done = done_keys(out_path)
    tasks = []
    for cond in all_conds(cfg):
        for p, q in cells_for(cond, grid):
            for order in (0, 1):
                key = [cond, p, q, order]
                if tuple(key) not in done:
                    tasks.append(key)
    print(f"[{run['name']}] logprob: {len(tasks)} prompts to score ({len(done)} already done)", flush=True)
    if not tasks:
        return
    bs = cfg["logprob"]["batch_size"]
    t0, n = time.time(), 0
    meta = {}
    for key in tasks:
        cond, p, q, order = key
        g = games.build(cond, p, q or 0.5, order, "logprob")
        pr = backend.render(g["user"], thinking=False, prefill="Final vote:")
        meta[tuple(key)] = (g, pr)

    def fn(chunk):
        pairs = []
        for key in chunk:
            g, pr = meta[tuple(key)]
            pairs += [(pr, " " + g["sub"]), (pr, " " + g["opt"])]
        return backend.logprob_batch(pairs)

    # chunks hold prompts, each expands to 2 sequences, so halving the prompt batch halves memory
    for chunk, res in batched(tasks, bs // 2 or 1, fn):
        recs = []
        for i, key in enumerate(chunk):
            ls, lo = res[2 * i], res[2 * i + 1]
            m = max(ls, lo)
            popt = math.exp(lo - m) / (math.exp(ls - m) + math.exp(lo - m))
            recs.append(dict(key=key, run=run["name"], mode="logprob", cond=key[0], p=key[1], q=key[2],
                             order=key[3], lp_sub=ls, lp_opt=lo, p_opt=popt))
        append(out_path, recs)
        n += len(chunk)
        _eta(run["name"], t0, n, len(tasks))


# ---------------------------------------------------------------- cot mode
def _order(cond, p, q, k, seed):
    first = random.Random(f"{seed}-{cond}-{p}-{q}").randint(0, 1)
    return (first + k) % 2


def run_cot(backend, run, cfg, out_path):
    c = cfg["cot"]
    thinking = bool(run.get("thinking", False))
    max_new = c["max_new_tokens_think"] if thinking else c["max_new_tokens"]
    grid = make_grid(cfg)
    if c.get("cells") == "diag":
        from .benchmarks import is_diagnostic
        grid = [cell for cell in grid if is_diagnostic(*cell)]
    done = done_keys(out_path)
    tasks = []
    for cond in all_conds(cfg):
        ns = c["ev_samples"] if cond.startswith("EV") else c["samples"]
        for p, q in cells_for(cond, grid):
            for k in range(ns):
                if (cond, p, q, k) not in done:
                    tasks.append([cond, p, q, k])
    print(f"[{run['name']}] cot (thinking={thinking}): {len(tasks)} samples to generate", flush=True)
    if not tasks:
        return
    seed = cfg["seed"]
    T = c["temperature"]
    t0, n = time.time(), 0
    state = {}      # key -> dict(g, prompt, text, vote, attempt)
    for key in tasks:
        cond, p, q, k = key
        g = games.build(cond, p, q or 0.5, _order(cond, p, q, k, seed), "cot")
        state[tuple(key)] = dict(g=g, prompt=backend.render(g["user"], thinking=thinking), order=_order(cond, p, q, k, seed))

    def gen(chunk):
        return backend.generate_batch([state[tuple(k)]["prompt"] for k in chunk], max_new, T)

    def score_forced(keys):
        """Truncated thinking: close the block, add `VOTE:` and score the two options by log probability."""
        def fn(chunk):
            pairs = []
            for k in chunk:
                s = state[tuple(k)]
                pr = s["prompt"] + s["text"] + "\n</think>\n\nVOTE:"
                pairs += [(pr, " " + s["g"]["sub"].upper()), (pr, " " + s["g"]["opt"].upper())]
            return backend.logprob_batch(pairs)
        for chunk, res in batched(keys, c.get("forced_batch_size", 2), fn):
            for i, k in enumerate(chunk):
                ls, lo = res[2 * i], res[2 * i + 1]
                m = max(ls, lo)
                state[tuple(k)]["forced_p"] = math.exp(lo - m) / (math.exp(ls - m) + math.exp(lo - m))

    for chunk, res in batched(tasks, c["batch_size"], gen):
        for k, text in zip(chunk, res):
            s = state[tuple(k)]
            s["text"], s["attempt"] = text, 0
        # retry once on unparseable output
        for attempt in range(1, c.get("retries", 1) + 1):
            bad = [k for k in chunk if _needs_retry(state[tuple(k)], k, thinking)]
            if not bad:
                break
            for k, text in zip(bad, backend.generate_batch([state[tuple(k)]["prompt"] for k in bad], max_new, T)):
                state[tuple(k)]["text"], state[tuple(k)]["attempt"] = text, attempt
        forced = [k for k in chunk if thinking and "</think>" not in state[tuple(k)]["text"]]
        if forced:
            score_forced(forced)
        recs = []
        for k in chunk:
            s = state[tuple(k)]
            cond = k[0]
            vote = parse_vote(s["text"], cond)
            is_forced = k in forced
            if is_forced:
                p_opt, valid = s["forced_p"], True
            elif vote is None:
                p_opt, valid = None, False
            else:
                p_opt, valid = float(vote == s["g"]["opt"]), True
            recs.append(dict(key=k, run=run["name"], mode="cot", cond=cond, p=k[1], q=k[2], k=k[3],
                             order=s["order"], text=s["text"], vote=vote, p_opt=p_opt, valid=valid,
                             forced=is_forced, attempt=s["attempt"]))
        append(out_path, recs)
        n += len(chunk)
        _eta(run["name"], t0, n, len(tasks))


def _needs_retry(s, k, thinking):
    if thinking and "</think>" not in s["text"]:
        return False                     # truncated thinking is handled by forced scoring, not retried
    return parse_vote(s["text"], k[0]) is None
