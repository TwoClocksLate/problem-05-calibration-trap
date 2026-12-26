"""Problem #5: The Calibration Trap — simulator.

Model: a binary contract pays 1 if an event happens and 0 if it does
not. It costs c per contract. The event's true probability is p.
Each round (independent, same contract offered again) you stake a
fraction x of your current bankroll buying contracts, so your
bankroll is multiplied by

    1 + x*(1-c)/c    if the event happens   (prob. p)
    1 - x            if it does not         (prob. 1-p)

Because the bankroll compounds, the long-run growth rate per round is
the expected log multiplier:

    g(x) = p*log(1 + x*(1-c)/c) + (1-p)*log(1-x)

Numeric case: c = 0.50, p = 0.60. The trap: you may not know p — you
size your stake from a belief p_hat (try 0.55, or 0.70) while growth
is still scored at the true p.

This file is the simulator only. The closed form is the problem: find
the growth-optimal stake as a function of p and c, work the numeric
case, and say what cautious and confident beliefs cost you. Solution
in seven days at twoclockslate.substack.com.

Try your own stakes below: growth(x) scores any stake fraction, and
simulate_log_growth(x) Monte Carlos the mean log multiplier.
"""
import math
import random

C, P = 0.50, 0.60


def multipliers(x, c=C):
    """(win, lose) bankroll multipliers when staking fraction x."""
    return 1.0 + x * (1.0 - c) / c, 1.0 - x


def growth(x, p=P, c=C):
    """Expected log growth per round g(x). -inf if x >= 1 and p < 1."""
    if x <= 0:
        return 0.0
    if x >= 1.0:
        return float("-inf") if p < 1.0 else math.log(1.0 / c)
    win, lose = multipliers(x, c)
    return p * math.log(win) + (1.0 - p) * math.log(lose)


def simulate_log_growth(x, p=P, c=C, rounds=200_000, seed=7):
    """Monte Carlo: mean log multiplier over independent rounds."""
    rng = random.Random(seed)
    win, lose = multipliers(x, c)
    log_win, log_lose = math.log(win), math.log(lose)
    total = 0.0
    for _ in range(rounds):
        total += log_win if rng.random() < p else log_lose
    return total / rounds


if __name__ == "__main__":
    print(f"c={C:.2f}  true p={P:.2f}")
    # A couple of starting stakes to beat, not a recommendation.
    # Try moving x and watch g(x) — and think about what stake a
    # belief of 0.55, or 0.70, would lead you to choose.
    for x in (0.05, 0.10):
        win, lose = multipliers(x)
        print(f"x={x:.2f}: bankroll x{win:.2f} on a win, x{lose:.2f} "
              f"on a loss, growth g={growth(x):+.4f}/round")
    sim = simulate_log_growth(0.10)
    print(f"\nMonte Carlo at x=0.10: mean log growth {sim:+.4f}/round "
          f"(200k rounds) vs exact g={growth(0.10):+.4f}")
