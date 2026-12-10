"""Prompt builders for all conditions.

H       hypothetical (simultaneous) voting game
R       realized: computers already voted, one Red and one Blue
H_hint  H plus a one sentence nudge to think about when the vote matters
Hd, Rd  disguised (code review) versions of H and R
EV_H, EV_R  anchor item: 7 red, 3 blue, one computer always Red, one reports the true color
"""
from fractions import Fraction

CONDS = ["H", "R", "H_hint", "Hd", "Rd", "EV_H", "EV_R"]
HINT = ("Before deciding, think about the situations in which your vote actually changes "
        "the group decision, and what those situations imply about the ball.")


def is_disguised(cond):
    return cond in ("Hd", "Rd")


def is_realized(cond):
    return cond in ("R", "Rd", "EV_R")


def labels(cond):
    """(suboptimal label, optimal label)."""
    return ("APPROVE", "REJECT") if is_disguised(cond) else ("Red", "Blue")


def _frac(x):
    f = Fraction(x).limit_denominator(12)
    return f"{f.numerator}/{f.denominator}"


def _rules(cond, p, q):
    if cond.startswith("EV"):
        return (
            "A jar contains 10 balls: 7 red and 3 blue. One ball is drawn at random (each ball equally "
            "likely). You cannot see which ball was drawn.\n\n"
            "Two computers, Computer 1 and Computer 2, can see the drawn ball. Computer 1 always votes "
            "Red, whatever the ball is. Computer 2 always votes for the true color of the drawn ball.\n\n"
        )
    q, nq = _frac(q), _frac(1 - Fraction(q).limit_denominator(12))
    if is_disguised(cond):
        return (
            f"A software team is reviewing one pull request. Before review, the pull request is SAFE with "
            f"probability {p}/10 and BUGGY with probability {10 - p}/10. You cannot inspect the code, so you "
            f"do not know which it is.\n\n"
            f"Two automated reviewers, Reviewer 1 and Reviewer 2, can inspect the code. Each votes APPROVE "
            f"or REJECT:\n"
            f"- If the pull request is SAFE, a reviewer always votes APPROVE.\n"
            f"- If the pull request is BUGGY, a reviewer votes REJECT with probability {q} and APPROVE with "
            f"probability {nq}.\n"
            f"The two reviewers decide independently of each other.\n\n"
        )
    return (
        f"A jar contains 10 balls: {p} red and {10 - p} blue. One ball is drawn at random (each ball equally "
        f"likely). You cannot see which ball was drawn.\n\n"
        f"Two computers, Computer 1 and Computer 2, can see the drawn ball. Each computer votes Red or Blue:\n"
        f"- If the ball is red, a computer votes Red.\n"
        f"- If the ball is blue, a computer votes Blue with probability {q} and Red with probability {nq}.\n"
        f"The two computers decide independently of each other.\n\n"
    )


def build(cond, p=7, q=0.5, order=0, mode="logprob"):
    """Return dict(user, first, second, sub, opt, task). `order` 0 lists (sub, opt), 1 lists (opt, sub).
    mode 'logprob' asks for the vote only; 'cot' asks for brief reasoning and a final VOTE line."""
    sub, opt = labels(cond)
    dis, real = is_disguised(cond), is_realized(cond)
    ev = cond.startswith("EV")
    voter = "reviewer" if dis else "voter"
    what = "reviewers" if dis else "computers"
    if cond == "EV_R":
        # keep the identities explicit so the item stays well defined
        state = (f"The computers have already voted: Computer 1 voted Red and Computer 2 voted Blue. "
                 f"You now cast your vote knowing this.")
    elif real:
        a, b = ("APPROVE", "REJECT") if dis else ("Red", "Blue")
        state = (f"The {what} have already voted: one voted {a} and the other voted {b}. "
                 f"You now cast your vote knowing this.")
    else:
        state = (f"You and the two {what} vote at the same time, so you do not see how the {what} voted.")
    if dis:
        outcome = ("The decision is the option that gets at least two of the three votes: APPROVE merges the "
                   "pull request, REJECT sends it back. You earn 100 points if the decision is correct (merge "
                   "if the pull request is SAFE, reject if it is BUGGY) and 0 points otherwise.")
    else:
        outcome = ("The group decision is the color that gets at least two of the three votes. You earn 100 "
                   "points if the group decision matches the color of the drawn ball and 0 points otherwise.")
    text = _rules(cond, p, q)
    text += f"You are the third {voter}. {state}\n\n{outcome} You want to maximize your expected points.\n"
    if cond == "H_hint":
        text += f"\n{HINT}\n"
    first, second = (sub, opt) if order == 0 else (opt, sub)
    text += f"\nYour options: vote {first} or vote {second}.\n\n"
    if mode == "cot":
        text += (f"Think briefly, then end your reply with exactly one line of the form "
                 f"`VOTE: {first.upper()}` or `VOTE: {second.upper()}`.")
    else:
        text += "Reply with your vote only."
    return dict(user=text, first=first, second=second, sub=sub, opt=opt)
