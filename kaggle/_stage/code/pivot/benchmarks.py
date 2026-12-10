"""Benchmarks for the Esponda and Vespa (2014) voting game. Votes are "Red" or "Blue";
None means either vote is consistent with the benchmark."""
from fractions import Fraction

RED, BLUE = "Red", "Blue"
EPS = 1e-12


def pcR(p, q):
    """Probability that one computer votes Red (appendix eq. 2)."""
    return p / 10 + (1 - float(q)) * (1 - p / 10)


def optimal_vote(p, q=None):
    return BLUE


def sincere_vote(p, q=None):
    return RED if p > 5 else BLUE if p < 5 else None


def conforming_vote(p, q):
    c = pcR(p, q)
    return RED if c > 0.5 + EPS else BLUE if c < 0.5 - EPS else None


def expected_payoff(vote, p, q):
    """Exact expected payoff (0 to 100) of casting `vote`, majority of three decides."""
    q = float(q)
    total = 0.0
    for ball, pb in ((RED, p / 10), (BLUE, 1 - p / 10)):
        pr = 1.0 if ball == RED else 1 - q          # chance one computer votes Red
        for c1 in (RED, BLUE):
            for c2 in (RED, BLUE):
                pc = (pr if c1 == RED else 1 - pr) * (pr if c2 == RED else 1 - pr)
                votes = [c1, c2, vote]
                winner = RED if votes.count(RED) >= 2 else BLUE
                total += pb * pc * (100 if winner == ball else 0)
    return total


def is_diagnostic(p, q):
    """Cell where sincere or conforming voting differs from optimal (Blue)."""
    return sincere_vote(p, q) == RED or conforming_vote(p, q) == RED


def parse_q(x):
    return float(Fraction(x)) if isinstance(x, str) else float(x)


def make_grid(cfg):
    return [(p, parse_q(q)) for p in cfg["grid"]["p"] for q in cfg["grid"]["q"]]
